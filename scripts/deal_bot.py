"""SQLite price-drop deal alert bot with EPN link support (no paid APIs)."""

from __future__ import annotations

import argparse
import json
import os
import sqlite3
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse
from urllib.request import Request, urlopen

try:
    from scripts.epn_links import build_epn_link
except ImportError:
    try:
        from epn_links import build_epn_link
    except ImportError:
        def build_epn_link(
            target_url: str,
            campid: str,
            customid: Optional[str] = None,
            toolid: str = "10001",
        ) -> str:
            if not campid:
                return target_url
            parsed = urlparse(target_url)
            params = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True) if k.lower() != "campid"]
            params.extend([("campid", str(campid)), ("toolid", str(toolid))])
            if customid:
                params.append(("customid", str(customid)))
            return urlunparse(parsed._replace(query=urlencode(params, doseq=True)))


DEFAULT_DB_PATH = Path("prices.db")
DEFAULT_WATCHLIST_PATH = Path("watchlist.json")


@dataclass
class WatchItem:
    item_id: str
    title: str
    url: str
    current_price: float
    min_drop_pct: float = 12.0
    caveat: str = "Check listing condition, shipping, and part fitment."
    customid: Optional[str] = None


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def init_db(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    """Create SQLite database and required tables if they do not exist."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id TEXT NOT NULL,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            price REAL NOT NULL,
            recorded_at TEXT NOT NULL
        );
        """
    )
    conn.execute(
        """
        CREATE INDEX IF NOT EXISTS idx_price_history_item_time
        ON price_history (item_id, recorded_at);
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS alerts_sent (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id TEXT NOT NULL,
            alerted_price REAL NOT NULL,
            drop_pct REAL NOT NULL,
            affiliate_url TEXT NOT NULL,
            sent_at TEXT NOT NULL
        );
        """
    )
    conn.execute(
        """
        CREATE INDEX IF NOT EXISTS idx_alerts_sent_item
        ON alerts_sent (item_id, id DESC);
        """
    )
    conn.commit()
    return conn


def _extract_price_from_entry(entry: Any) -> Optional[float]:
    """Extract a positive float price from a number or price-feed object."""
    if isinstance(entry, (int, float)) and not isinstance(entry, bool):
        val = float(entry)
        return val if val > 0 else None
    if isinstance(entry, dict):
        for key in ("current_price", "price", "amount", "value"):
            if key in entry and entry[key] is not None:
                try:
                    val = float(entry[key])
                    if val > 0:
                        return val
                except (TypeError, ValueError):
                    return None
    return None


def _normalize_price_map(raw_data: Any) -> Dict[str, Dict[str, Any]]:
    """Normalize feed JSON into {item_id: {"price": float, ...}}."""
    price_map: Dict[str, Dict[str, Any]] = {}
    if isinstance(raw_data, list):
        for row in raw_data:
            if not isinstance(row, dict) or not row.get("item_id"):
                continue
            price = _extract_price_from_entry(row)
            if price is not None:
                price_map[str(row["item_id"])] = {
                    "price": price,
                    "url": row.get("url"),
                    "caveat": row.get("caveat"),
                }
    elif isinstance(raw_data, dict):
        if isinstance(raw_data.get("items"), list):
            return _normalize_price_map(raw_data["items"])
        for item_id, payload in raw_data.items():
            price = _extract_price_from_entry(payload)
            if price is not None:
                extra = payload if isinstance(payload, dict) else {}
                price_map[str(item_id)] = {
                    "price": price,
                    "url": extra.get("url"),
                    "caveat": extra.get("caveat"),
                }
    return price_map


def fetch_prices(
    feed_source: str,
    items: List[WatchItem],
    headers: Optional[Dict[str, str]] = None,
    timeout: int = 15,
) -> Dict[str, Any]:
    """Fetch updated prices from an HTTP(S) JSON endpoint or local JSON file."""
    summary: Dict[str, Any] = {
        "source": feed_source,
        "updated_count": 0,
        "updated_ids": [],
        "error": None,
    }
    if not feed_source or not feed_source.strip():
        return summary

    source = feed_source.strip()
    try:
        parsed = urlparse(source)
        if parsed.scheme in {"http", "https"}:
            req_headers = {"Accept": "application/json", "User-Agent": "DealBot/1.0"}
            if headers:
                req_headers.update(headers)
            req = Request(source, headers=req_headers, method="GET")
            with urlopen(req, timeout=timeout) as resp:
                raw_text = resp.read().decode("utf-8")
        else:
            raw_text = Path(source).read_text(encoding="utf-8")

        raw_data = json.loads(raw_text)
        price_map = _normalize_price_map(raw_data)

        for item in items:
            update = price_map.get(item.item_id)
            if not update:
                continue
            item.current_price = float(update["price"])
            if update.get("url"):
                item.url = str(update["url"])
            if update.get("caveat"):
                item.caveat = str(update["caveat"])
            summary["updated_count"] += 1
            summary["updated_ids"].append(item.item_id)
    except (HTTPError, URLError, OSError, json.JSONDecodeError, ValueError) as exc:
        summary["error"] = str(exc)

    return summary


def record_price(conn: sqlite3.Connection, item: WatchItem, recorded_at: Optional[str] = None) -> None:
    """Insert a price observation into price_history."""
    ts = recorded_at or utc_now_iso()
    conn.execute(
        """
        INSERT INTO price_history (item_id, title, url, price, recorded_at)
        VALUES (?, ?, ?, ?, ?);
        """,
        (item.item_id, item.title, item.url, float(item.current_price), ts),
    )
    conn.commit()


def get_historical_avg_price(conn: sqlite3.Connection, item_id: str, limit: int = 30) -> Optional[float]:
    """Compute historical average price across recent observations for item_id."""
    rows = conn.execute(
        """
        SELECT price FROM price_history
        WHERE item_id = ?
        ORDER BY id DESC
        LIMIT ?;
        """,
        (item_id, limit),
    ).fetchall()
    if not rows:
        return None
    prices = [float(r[0]) for r in rows]
    return sum(prices) / len(prices)


def get_last_alerted_price(conn: sqlite3.Connection, item_id: str) -> Optional[float]:
    """Return the most recent price that triggered an alert for item_id."""
    row = conn.execute(
        """
        SELECT alerted_price FROM alerts_sent
        WHERE item_id = ?
        ORDER BY id DESC
        LIMIT 1;
        """,
        (item_id,),
    ).fetchone()
    return float(row[0]) if row else None


def record_alert_sent(
    conn: sqlite3.Connection,
    item_id: str,
    alerted_price: float,
    drop_pct: float,
    affiliate_url: str,
    sent_at: Optional[str] = None,
) -> None:
    """Persist a sent alert record."""
    ts = sent_at or utc_now_iso()
    conn.execute(
        """
        INSERT INTO alerts_sent (item_id, alerted_price, drop_pct, affiliate_url, sent_at)
        VALUES (?, ?, ?, ?, ?);
        """,
        (item_id, float(alerted_price), float(drop_pct), affiliate_url, ts),
    )
    conn.commit()


def compute_drop_pct(current_price: float, reference_price: Optional[float]) -> float:
    """Percentage drop below reference_price."""
    if reference_price is None or reference_price <= 0:
        return 0.0
    return ((reference_price - current_price) / reference_price) * 100.0


def should_send_alert(
    current_price: float,
    avg_price: Optional[float],
    last_alerted_price: Optional[float],
    min_drop_pct: float,
    min_extra_drop_pct: float = 3.0,
) -> tuple[bool, float, str]:
    """Deterministic gate before any outbound notification."""
    if avg_price is None or avg_price <= 0:
        return False, 0.0, "no_history"

    drop_pct = compute_drop_pct(current_price, avg_price)
    if drop_pct < min_drop_pct:
        return False, drop_pct, f"below_threshold_{drop_pct:.1f}pct"

    if last_alerted_price is not None:
        required_new_price = last_alerted_price * (1.0 - (min_extra_drop_pct / 100.0))
        if current_price >= required_new_price:
            return False, drop_pct, f"already_alerted_at_{last_alerted_price:.2f}"

    return True, drop_pct, "qualified"


def default_summary_formatter(item: WatchItem, avg_price: float, drop_pct: float) -> str:
    """Deterministic 2-sentence summary + caveat."""
    sentence_1 = (
        f"{item.title} is now ${item.current_price:,.2f} "
        f"({drop_pct:.1f}% below its ${avg_price:,.2f} recent average)."
    )
    sentence_2 = f"Watch out: {item.caveat}"
    return f"{sentence_1} {sentence_2}"


def post_discord_webhook(
    webhook_url: str,
    item: WatchItem,
    avg_price: float,
    drop_pct: float,
    summary_text: str,
    affiliate_url: str,
) -> None:
    """Post a rich embed alert to a Discord webhook URL."""
    payload = {
        "embeds": [
            {
                "title": f"Deal Alert ({drop_pct:.1f}% Off): {item.title}",
                "url": affiliate_url,
                "description": summary_text,
                "color": 3899126,
                "fields": [
                    {"name": "Current Price", "value": f"${item.current_price:,.2f}", "inline": True},
                    {"name": "Recent Avg", "value": f"${avg_price:,.2f}", "inline": True},
                    {"name": "Drop", "value": f"{drop_pct:.1f}%", "inline": True},
                ],
                "footer": {"text": "Affiliate link included • Verify fitment & listing details"},
            }
        ]
    }
    req = Request(
        webhook_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "DealBot/1.0"},
        method="POST",
    )
    with urlopen(req, timeout=15) as resp:
        resp.read()


def make_affiliate_url(url: str, epn_campid: Optional[str], customid: Optional[str]) -> str:
    """Convert eBay URLs with EPN tracking when epn_campid is configured."""
    host = (urlparse(url).netloc or "").lower()
    if epn_campid and "ebay." in host:
        return build_epn_link(target_url=url, campid=epn_campid, customid=customid)
    return url


def run_check(
    conn: sqlite3.Connection,
    items: List[WatchItem],
    price_feed: Optional[str] = None,
    epn_campid: Optional[str] = None,
    discord_webhook: Optional[str] = None,
    dry_run: bool = False,
) -> List[Dict[str, Any]]:
    """Optionally refresh prices from a JSON feed, record history, evaluate deals, and notify."""
    if price_feed:
        fetch_prices(price_feed, items)

    results: List[Dict[str, Any]] = []

    for item in items:
        # Average must be computed before recording, or the new price skews its own baseline.
        avg_price = get_historical_avg_price(conn, item.item_id)
        last_alerted = get_last_alerted_price(conn, item.item_id)
        record_price(conn, item)

        qualified, drop_pct, reason = should_send_alert(
            current_price=item.current_price,
            avg_price=avg_price,
            last_alerted_price=last_alerted,
            min_drop_pct=item.min_drop_pct,
        )

        entry: Dict[str, Any] = {
            "item_id": item.item_id,
            "title": item.title,
            "price": item.current_price,
            "avg_price": round(avg_price, 2) if avg_price is not None else None,
            "drop_pct": round(drop_pct, 2),
            "qualified": qualified,
            "reason": reason,
            "alerted": False,
        }

        if not qualified or avg_price is None:
            results.append(entry)
            continue

        affiliate_url = make_affiliate_url(item.url, epn_campid, item.customid)
        summary_text = default_summary_formatter(item, avg_price, drop_pct)
        entry["summary"] = summary_text
        entry["affiliate_url"] = affiliate_url

        if dry_run:
            entry["reason"] = "dry_run_qualified"
            results.append(entry)
            continue

        dispatched = False
        try:
            if discord_webhook:
                post_discord_webhook(
                    discord_webhook, item, avg_price, drop_pct, summary_text, affiliate_url
                )
                dispatched = True
        except (HTTPError, URLError, OSError) as exc:
            entry["error"] = str(exc)

        if dispatched:
            record_alert_sent(conn, item.item_id, item.current_price, drop_pct, affiliate_url)
            entry["alerted"] = True

        results.append(entry)

    return results


def load_watchlist(path: Path) -> List[WatchItem]:
    """Load watch items from a JSON file."""
    raw_items = json.loads(path.read_text(encoding="utf-8"))
    items: List[WatchItem] = []
    for row in raw_items:
        items.append(
            WatchItem(
                item_id=str(row["item_id"]),
                title=str(row["title"]),
                url=str(row["url"]),
                current_price=float(row["current_price"]),
                min_drop_pct=float(row.get("min_drop_pct", 12.0)),
                caveat=str(row.get("caveat", "Check listing condition, shipping, and part fitment.")),
                customid=row.get("customid"),
            )
        )
    return items


def seed_demo_history(conn: sqlite3.Connection, items: List[WatchItem]) -> None:
    """Optional helper to seed baseline price_history rows for testing."""
    for item in items:
        existing = conn.execute(
            "SELECT COUNT(*) FROM price_history WHERE item_id = ?;", (item.item_id,)
        ).fetchone()[0]
        if existing == 0:
            baseline = round(item.current_price * 1.25, 2)
            record_price(
                conn,
                WatchItem(
                    item_id=item.item_id,
                    title=item.title,
                    url=item.url,
                    current_price=baseline,
                    min_drop_pct=item.min_drop_pct,
                    caveat=item.caveat,
                    customid=item.customid,
                ),
            )


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="SQLite price-drop deal alert bot.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="SQLite DB path (default: prices.db).")
    parser.add_argument("--watchlist", type=Path, default=DEFAULT_WATCHLIST_PATH, help="JSON watchlist path.")
    parser.add_argument(
        "--price-feed",
        default=os.getenv("PRICE_FEED_URL"),
        help="Optional HTTP(S) JSON API URL or local JSON file path to refresh prices before checking.",
    )
    parser.add_argument("--epn-campid", default=os.getenv("EPN_CAMPID"), help="eBay Partner Network campid.")
    parser.add_argument("--discord-webhook", default=os.getenv("DISCORD_WEBHOOK_URL"), help="Discord webhook URL.")
    parser.add_argument("--seed-baseline", action="store_true", help="Seed initial baseline prices if empty.")
    parser.add_argument("--dry-run", action="store_true", help="Evaluate and print alerts without posting.")
    parser.add_argument("--interval", type=int, default=0, help="Loop interval in seconds (0 = single run).")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    conn = init_db(args.db)

    try:
        while True:
            items = load_watchlist(args.watchlist)
            if args.seed_baseline:
                seed_demo_history(conn, items)

            outcomes = run_check(
                conn=conn,
                items=items,
                price_feed=args.price_feed,
                epn_campid=args.epn_campid,
                discord_webhook=args.discord_webhook,
                dry_run=args.dry_run,
            )
            print(json.dumps(outcomes, indent=2))

            if args.interval <= 0:
                break
            time.sleep(args.interval)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
