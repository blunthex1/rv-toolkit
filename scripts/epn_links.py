"""eBay Partner Network (EPN) affiliate link builder utility."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Iterable, List, Optional
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

DOMAIN_TO_MKRID = {
    "ebay.com": "711-53200-19255-0",
    "ebay.ca": "706-53473-19255-0",
    "ebay.co.uk": "710-53481-19255-0",
    "ebay.com.au": "705-53470-19255-0",
    "ebay.de": "707-53477-19255-0",
    "ebay.fr": "709-53476-19255-0",
    "ebay.it": "724-53478-19255-0",
    "ebay.es": "1185-53479-19255-0",
}

STALE_EPN_PARAMS = {
    "mkevt",
    "mkcid",
    "mkrid",
    "campid",
    "toolid",
    "customid",
    "siteid",
    "icep_id",
    "ipn",
    "ps",
    "procid",
    "sat",
}

MAX_CUSTOMID_LEN = 256


def resolve_mkrid(host: str, default_mkrid: str = "711-53200-19255-0") -> str:
    """Resolve the EPN marketplace ID (mkrid) from an eBay hostname."""
    clean_host = (host or "").lower().strip()
    if clean_host.startswith("www."):
        clean_host = clean_host[4:]

    for domain, mkrid in DOMAIN_TO_MKRID.items():
        if clean_host == domain or clean_host.endswith(f".{domain}"):
            return mkrid
    return default_mkrid


def build_epn_link(
    target_url: str,
    campid: str,
    customid: Optional[str] = None,
    toolid: str = "10001",
    mkevt: str = "1",
    mkcid: str = "1",
    default_mkrid: str = "711-53200-19255-0",
) -> str:
    """Convert an eBay URL into a tracked EPN affiliate URL."""
    if not target_url or not target_url.strip():
        raise ValueError("target_url must be a non-empty URL.")

    campid_str = str(campid).strip()
    if not campid_str:
        raise ValueError("campid is required to generate an EPN link.")

    parsed = urlparse(target_url.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Invalid URL provided: {target_url!r}")

    clean_customid: Optional[str] = None
    if customid is not None and str(customid).strip() != "":
        clean_customid = str(customid).strip()
        if len(clean_customid) > MAX_CUSTOMID_LEN:
            raise ValueError(
                f"customid exceeds {MAX_CUSTOMID_LEN} characters ({len(clean_customid)})."
            )

    mkrid = resolve_mkrid(parsed.netloc, default_mkrid=default_mkrid)

    preserved_params = [
        (k, v)
        for k, v in parse_qsl(parsed.query, keep_blank_values=True)
        if k.lower() not in STALE_EPN_PARAMS
    ]

    epn_params = [
        ("mkevt", str(mkevt)),
        ("mkcid", str(mkcid)),
        ("mkrid", mkrid),
        ("campid", campid_str),
        ("toolid", str(toolid)),
    ]
    if clean_customid is not None:
        epn_params.append(("customid", clean_customid))

    new_query = urlencode(preserved_params + epn_params, doseq=True)
    return urlunparse(
        (
            parsed.scheme,
            parsed.netloc,
            parsed.path,
            parsed.params,
            new_query,
            parsed.fragment,
        )
    )


def batch_convert_urls(
    urls: Iterable[str],
    campid: str,
    customid: Optional[str] = None,
    toolid: str = "10001",
    skip_invalid: bool = False,
) -> List[str]:
    """Convert an iterable of eBay URLs into EPN affiliate URLs."""
    results: List[str] = []
    for raw_url in urls:
        cleaned = (raw_url or "").strip()
        if not cleaned or cleaned.startswith("#"):
            continue
        try:
            results.append(
                build_epn_link(
                    target_url=cleaned,
                    campid=campid,
                    customid=customid,
                    toolid=toolid,
                )
            )
        except ValueError:
            if not skip_invalid:
                raise
    return results


def convert_text_file(
    input_path: Path,
    output_path: Path,
    campid: str,
    customid: Optional[str] = None,
    toolid: str = "10001",
) -> int:
    """Read one URL per line from a text file and write EPN links to output_path."""
    lines = input_path.read_text(encoding="utf-8").splitlines()
    converted = batch_convert_urls(lines, campid=campid, customid=customid, toolid=toolid)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(converted) + ("\n" if converted else ""), encoding="utf-8")
    return len(converted)


def convert_csv_file(
    input_path: Path,
    output_path: Path,
    campid: str,
    url_column: str = "url",
    out_column: str = "epn_url",
    customid: Optional[str] = None,
    toolid: str = "10001",
) -> int:
    """Read a CSV with `url_column` and write an updated CSV including `out_column`."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0

    with input_path.open("r", encoding="utf-8", newline="") as infile:
        reader = csv.DictReader(infile)
        if not reader.fieldnames or url_column not in reader.fieldnames:
            raise KeyError(f"Column {url_column!r} not found in {input_path}")

        fieldnames = list(reader.fieldnames)
        if out_column not in fieldnames:
            fieldnames.append(out_column)

        with output_path.open("w", encoding="utf-8", newline="") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()
            for row in reader:
                raw_url = (row.get(url_column) or "").strip()
                if raw_url:
                    row[out_column] = build_epn_link(
                        target_url=raw_url,
                        campid=campid,
                        customid=customid,
                        toolid=toolid,
                    )
                    count += 1
                else:
                    row[out_column] = ""
                writer.writerow(row)

    return count


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build EPN affiliate links from URLs, TXT, or CSV.")
    parser.add_argument("--campid", required=True, help="Your EPN Campaign ID.")
    parser.add_argument("--customid", default=None, help="Optional custom tracking ID (max 256 chars).")
    parser.add_argument("--toolid", default="10001", help="EPN toolid (default: 10001).")
    parser.add_argument("--url", help="Single eBay URL to convert.")
    parser.add_argument("--input", type=Path, help="Input .txt (one URL/line) or .csv file.")
    parser.add_argument("--output", type=Path, help="Output file path when using --input.")
    parser.add_argument("--url-col", default="url", help="CSV input URL column name (default: url).")
    parser.add_argument("--out-col", default="epn_url", help="CSV output link column name (default: epn_url).")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()

    if args.url:
        print(
            build_epn_link(
                target_url=args.url,
                campid=args.campid,
                customid=args.customid,
                toolid=args.toolid,
            )
        )
        return

    if args.input and args.output:
        if args.input.suffix.lower() == ".csv":
            total = convert_csv_file(
                input_path=args.input,
                output_path=args.output,
                campid=args.campid,
                url_column=args.url_col,
                out_column=args.out_col,
                customid=args.customid,
                toolid=args.toolid,
            )
        else:
            total = convert_text_file(
                input_path=args.input,
                output_path=args.output,
                campid=args.campid,
                customid=args.customid,
                toolid=args.toolid,
            )
        print(f"Converted {total} URL(s) -> {args.output}")
        return

    raise SystemExit("Provide either --url or both --input and --output.")


if __name__ == "__main__":
    main()
