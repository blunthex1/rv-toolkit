"""Master generator script to scaffold the Low-Token RV & Gear Monetization Toolkit."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict


CALCULATOR_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>RV Payload &amp; Tongue Weight Calculator</title>
  <style>
    :root {
      --bg: #0f1115;
      --surface: #171a21;
      --input-bg: #1f242e;
      --text: #eef1f6;
      --muted: #a4adbd;
      --accent: #3b82f6;
      --ok: #22c55e;
      --warn: #f59e0b;
      --danger: #ef4444;
      --border: #282d37;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      padding: 2rem 1rem 4rem;
    }
    .container { max-width: 900px; margin: 0 auto; }
    header {
      display: flex;
      flex-wrap: wrap;
      align-items: flex-start;
      justify-content: space-between;
      gap: 1rem;
      margin-bottom: 1.5rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 1rem;
    }
    h1 { font-size: 1.75rem; margin-bottom: 0.35rem; }
    .subtitle { color: var(--muted); font-size: 0.95rem; }
    .btn {
      display: inline-block;
      background: var(--accent);
      color: #fff;
      text-decoration: none;
      font-weight: 600;
      font-size: 0.88rem;
      padding: 0.52rem 0.9rem;
      border-radius: 6px;
      border: none;
      cursor: pointer;
    }
    .btn:hover { opacity: 0.92; }
    .btn-sm { font-size: 0.8rem; padding: 0.38rem 0.65rem; }
    .btn-secondary {
      background: var(--input-bg);
      color: var(--text);
      border: 1px solid var(--border);
    }
    .btn-secondary:hover { border-color: var(--accent); }
    .disclosure {
      background: var(--surface);
      border: 1px solid var(--border);
      border-left: 4px solid var(--accent);
      padding: 0.75rem 1rem;
      border-radius: 6px;
      font-size: 0.88rem;
      color: var(--muted);
      margin-bottom: 1.75rem;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
      gap: 1.25rem;
      margin-bottom: 1.5rem;
    }
    .panel {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
    }
    .panel h2 {
      font-size: 1.1rem;
      margin-bottom: 1rem;
      padding-bottom: 0.5rem;
      border-bottom: 1px solid var(--border);
    }
    .field { margin-bottom: 0.95rem; }
    .field:last-child { margin-bottom: 0; }
    label {
      display: flex;
      justify-content: space-between;
      font-size: 0.9rem;
      font-weight: 500;
      margin-bottom: 0.3rem;
    }
    label span.hint { color: var(--muted); font-weight: 400; font-size: 0.82rem; }
    input[type="number"], select {
      width: 100%;
      background: var(--input-bg);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 0.55rem 0.75rem;
      border-radius: 6px;
      font-size: 0.95rem;
    }
    input[type="number"]:focus, select:focus {
      outline: none;
      border-color: var(--accent);
    }
    .helper-box {
      background: rgba(59, 130, 246, 0.08);
      border: 1px solid rgba(59, 130, 246, 0.35);
      border-radius: 6px;
      padding: 0.85rem;
      margin-bottom: 0.95rem;
    }
    .helper-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.5rem;
      margin-bottom: 0.5rem;
    }
    .helper-title { font-size: 0.86rem; font-weight: 600; color: #93c5fd; }
    .helper-readout { font-size: 0.84rem; font-weight: 600; color: var(--text); }
    .helper-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.6rem;
      margin-bottom: 0.6rem;
    }
    .helper-presets {
      display: flex;
      flex-wrap: wrap;
      gap: 0.35rem;
      margin-bottom: 0.65rem;
    }
    .preset-btn {
      background: var(--input-bg);
      color: var(--muted);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 0.25rem 0.55rem;
      font-size: 0.78rem;
      cursor: pointer;
    }
    .preset-btn.active, .preset-btn:hover {
      background: var(--accent);
      color: #fff;
      border-color: var(--accent);
    }
    .helper-actions {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem;
    }
    .helper-note { font-size: 0.79rem; color: var(--muted); line-height: 1.4; }
    .results {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.4rem;
      margin-bottom: 1.5rem;
    }
    .results-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 1rem;
      margin-bottom: 1.15rem;
    }
    .stat {
      background: var(--input-bg);
      padding: 0.9rem;
      border-radius: 6px;
      border: 1px solid var(--border);
    }
    .stat-label { font-size: 0.82rem; color: var(--muted); margin-bottom: 0.25rem; }
    .stat-val { font-size: 1.3rem; font-weight: 700; }
    .stat-sub { font-size: 0.76rem; color: var(--muted); margin-top: 0.2rem; }
    .status-banner {
      padding: 0.85rem 1rem;
      border-radius: 6px;
      font-size: 0.93rem;
      font-weight: 500;
    }
    .status-ok { background: rgba(34, 197, 94, 0.14); border: 1px solid var(--ok); color: #86efac; }
    .status-warn { background: rgba(245, 158, 11, 0.14); border: 1px solid var(--warn); color: #fcd34d; }
    .status-danger { background: rgba(239, 68, 68, 0.14); border: 1px solid var(--danger); color: #fca5a5; }
    .section-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      margin-bottom: 1.5rem;
    }
    .section-card h2 { font-size: 1.1rem; margin-bottom: 0.4rem; }
    .section-card > p { font-size: 0.9rem; color: var(--muted); margin-bottom: 1rem; }
    .two-col {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
      gap: 1.25rem;
      align-items: start;
    }
    .checklist-card {
      background: var(--input-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 1rem;
    }
    .checklist-card h3 { font-size: 0.95rem; margin-bottom: 0.25rem; }
    .checklist-sub { font-size: 0.8rem; color: var(--muted); margin-bottom: 0.75rem; }
    .checklist { list-style: none; display: grid; gap: 0.55rem; }
    .checklist li label {
      display: flex;
      align-items: flex-start;
      justify-content: flex-start;
      gap: 0.55rem;
      margin: 0;
      font-size: 0.88rem;
      font-weight: 400;
      cursor: pointer;
    }
    .checklist input[type="checkbox"] {
      margin-top: 0.2rem;
      accent-color: var(--accent);
      flex-shrink: 0;
    }
    .checklist li.checked span.check-text {
      text-decoration: line-through;
      color: var(--muted);
    }
    .links-card { display: flex; flex-direction: column; gap: 0.65rem; }
    .links-card h3 { font-size: 0.95rem; margin-bottom: 0.1rem; }
    .links-note { font-size: 0.82rem; color: var(--muted); margin-bottom: 0.2rem; }
    .gear-links { display: flex; flex-direction: column; gap: 0.55rem; }
    .scale-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 0.85rem;
    }
    .scale-item {
      background: var(--input-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 0.85rem;
    }
    .scale-item h3 { font-size: 0.92rem; margin-bottom: 0.25rem; }
    .scale-item p { font-size: 0.83rem; color: var(--muted); }
    footer {
      margin-top: 2.5rem;
      padding-top: 1rem;
      border-top: 1px solid var(--border);
      font-size: 0.83rem;
      color: var(--muted);
    }
    .print-sheet { display: none; }
    @media print {
      @page { margin: 0.5in; }
      body {
        background: #ffffff !important;
        color: #111827 !important;
        padding: 0 !important;
        font-size: 10.5pt;
        line-height: 1.4;
      }
      .container { max-width: 100% !important; }
      .no-print, .disclosure, .grid, .results, .section-card, footer {
        display: none !important;
      }
      .print-sheet { display: block !important; }
      .print-header {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        border-bottom: 2px solid #111827;
        padding-bottom: 0.45rem;
        margin-bottom: 0.85rem;
      }
      .print-header h1 { font-size: 15pt; color: #111827; margin: 0; }
      .print-date { font-size: 9pt; color: #4b5563; }
      .print-status {
        border: 1.5px solid #111827;
        background: #f3f4f6 !important;
        color: #111827 !important;
        padding: 0.55rem 0.8rem;
        border-radius: 4px;
        font-weight: 600;
        margin-bottom: 0.85rem;
      }
      .print-table {
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 0.85rem;
      }
      .print-table th, .print-table td {
        border: 1px solid #d1d5db;
        padding: 0.38rem 0.6rem;
        text-align: left;
        font-size: 9.5pt;
      }
      .print-table th { background: #f9fafb !important; font-weight: 600; width: 65%; }
      .print-table td { text-align: right; font-variant-numeric: tabular-nums; }
      .print-section-title {
        font-size: 10.5pt;
        font-weight: 700;
        margin: 0.7rem 0 0.3rem;
        color: #111827;
      }
      .print-checklist { margin-left: 1.2rem; font-size: 9.2pt; }
      .print-checklist li { margin-bottom: 0.2rem; }
      .print-notes {
        font-size: 9pt;
        color: #374151;
        border-top: 1px solid #d1d5db;
        padding-top: 0.55rem;
        margin-top: 0.85rem;
      }
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div>
        <h1>RV Payload &amp; Tongue Weight Calculator</h1>
        <p class="subtitle">
          Check real-world loaded tongue weight, tow rating margin, and tow-vehicle payload before hitting the road.
        </p>
      </div>
      <button type="button" id="printBtn" class="btn btn-secondary no-print">
        Print / Save PDF Summary
      </button>
    </header>

    <div class="disclosure">
      <strong>Disclosure:</strong> Gear links below are affiliate links. If you buy through them,
      I may earn a small commission at no extra cost to you.
    </div>

    <div class="grid">
      <section class="panel">
        <h2>1. Tow Vehicle &amp; Ratings</h2>
        <div class="field">
          <label for="maxPayload">Door-Jamb Max Payload (lbs) <span class="hint">Yellow sticker</span></label>
          <input type="number" id="maxPayload" value="1850" min="0" step="10" />
        </div>
        <div class="field">
          <label for="maxTowRating">Max Tow Rating (lbs) <span class="hint">Optional check</span></label>
          <input type="number" id="maxTowRating" value="9500" min="0" step="100" />
        </div>
        <div class="field">
          <label for="passengers">Passengers &amp; Pets (lbs) <span class="hint">Total in cab</span></label>
          <input type="number" id="passengers" value="380" min="0" step="10" />
        </div>
        <div class="field">
          <label for="bedCargo">Truck Bed / Trunk Cargo (lbs) <span class="hint">Tools, cooler, generator</span></label>
          <input type="number" id="bedCargo" value="150" min="0" step="10" />
        </div>
        <div class="field">
          <label for="hitchWeight">WDH / Fifth-Wheel Hitch Weight (lbs) <span class="hint">Typically 75-150 lbs</span></label>
          <input type="number" id="hitchWeight" value="95" min="0" step="5" />
        </div>
      </section>

      <section class="panel">
        <h2>2. Trailer / RV Loaded Weight</h2>
        <div class="field">
          <label for="hitchType">Trailer Type</label>
          <select id="hitchType">
            <option value="travel" selected>Travel Trailer (10%-15% Tongue Rule)</option>
            <option value="fifth">Fifth-Wheel / Gooseneck (18%-22% Pin Rule)</option>
          </select>
        </div>
        <div class="field">
          <label for="dryWeight">Trailer Unloaded / Dry Weight (lbs)</label>
          <input type="number" id="dryWeight" value="6200" min="0" step="50" />
        </div>

        <div class="helper-box no-print">
          <div class="helper-header">
            <span class="helper-title">Fresh Water Tank Quick Helper (8.34 lbs/gal)</span>
            <span class="helper-readout" id="waterWeightReadout">0.0 gal = 0 lbs</span>
          </div>
          <div class="helper-row">
            <div>
              <label for="waterCapGal">Tank Size (gal)</label>
              <input type="number" id="waterCapGal" value="40" min="0" step="1" />
            </div>
            <div>
              <label for="waterFillPct">Fill Level (%)</label>
              <input type="number" id="waterFillPct" value="0" min="0" max="100" step="5" />
            </div>
          </div>
          <div class="helper-presets" role="group" aria-label="Water fill presets">
            <button type="button" class="preset-btn water-preset active" data-fill="0">Empty (0%)</button>
            <button type="button" class="preset-btn water-preset" data-fill="33">1/3 (33%)</button>
            <button type="button" class="preset-btn water-preset" data-fill="50">1/2 (50%)</button>
            <button type="button" class="preset-btn water-preset" data-fill="100">Full (100%)</button>
          </div>
          <div class="helper-actions">
            <span class="helper-note">Sets trailer cargo to this water weight (or add to existing).</span>
            <div style="display:flex; gap:0.4rem;">
              <button type="button" id="setWaterBtn" class="btn btn-sm btn-secondary">Use Water Weight</button>
              <button type="button" id="addWaterBtn" class="btn btn-sm">+ Add to Cargo</button>
            </div>
          </div>
        </div>

        <div class="field">
          <label for="trailerCargo">Water, Propane, Batteries &amp; Gear (lbs) <span class="hint">Total added trailer weight</span></label>
          <input type="number" id="trailerCargo" value="1100" min="0" step="25" />
        </div>

        <div class="field">
          <label for="tonguePct">Estimated Tongue / Pin Percentage (%)</label>
          <input type="number" id="tonguePct" value="13" min="5" max="30" step="0.5" />
        </div>

        <div class="helper-box no-print">
          <div class="helper-header">
            <span class="helper-title" id="pctGuideTitle">Tongue Weight % Guide (10%-15% Rule)</span>
            <span class="helper-readout" id="pctGuideTarget">Rule: 10%-15%</span>
          </div>
          <div class="helper-presets" id="pctPresets" role="group" aria-label="Tongue percentage presets"></div>
          <p class="helper-note" id="pctGuideTip"></p>
        </div>
      </section>
    </div>

    <section class="results">
      <div class="results-grid">
        <div class="stat">
          <div class="stat-label">Loaded Trailer Weight</div>
          <div class="stat-val" id="outLoadedTrailer">7,300 lbs</div>
          <div class="stat-sub" id="outTowMargin">Tow rating check</div>
        </div>
        <div class="stat">
          <div class="stat-label">Est. Tongue / Pin Weight</div>
          <div class="stat-val" id="outTongueWeight">949 lbs</div>
          <div class="stat-sub" id="outPctSub">13% of loaded trailer</div>
        </div>
        <div class="stat">
          <div class="stat-label">Total Payload Used</div>
          <div class="stat-val" id="outUsedPayload">1,574 lbs</div>
          <div class="stat-sub">Cab + bed + hitch + tongue</div>
        </div>
        <div class="stat">
          <div class="stat-label">Remaining Payload Margin</div>
          <div class="stat-val" id="outRemaining">276 lbs</div>
          <div class="stat-sub">Against door-jamb payload</div>
        </div>
      </div>
      <div id="statusBanner" class="status-banner status-ok">
        Within payload limit with 276 lbs margin. Verify actual axle weights on a CAT scale.
      </div>
    </section>

    <section class="section-card">
      <h2>Recommended Setup, Fitment &amp; Departure Checks</h2>
      <p id="gearRecommendation"></p>

      <div class="two-col">
        <div class="checklist-card">
          <h3>Check Before Buying Gear</h3>
          <p class="checklist-sub" id="checklistContext">Verify fitment specs before ordering:</p>
          <ul class="checklist" id="buyChecklist"></ul>
        </div>

        <div class="checklist-card">
          <h3>Pre-Departure &amp; Scale Checklist</h3>
          <p class="checklist-sub">Run through before towing or weighing at a scale:</p>
          <ul class="checklist" id="departureChecklist"></ul>
        </div>
      </div>

      <div class="links-card" style="margin-top: 1.15rem;">
        <h3>Gear Categories to Compare</h3>
        <p class="links-note">
          Only order once the fitment checks above match your receiver, hitch, and tire ratings.
        </p>
        <div class="gear-links">
          <a class="btn" href="https://example.com/aff-wdh-hitch" rel="nofollow sponsored">
            Compare Weight-Distribution Hitches
          </a>
          <a class="btn" href="https://example.com/aff-tongue-scale" rel="nofollow sponsored">
            Compare Tongue &amp; Pin Weight Scales
          </a>
          <a class="btn" href="https://example.com/aff-tpms" rel="nofollow sponsored">
            Compare Trailer TPMS Kits
          </a>
        </div>
      </div>
    </section>

    <section class="section-card">
      <h2>How to Read a Commercial / CAT Scale Ticket</h2>
      <p>
        Estimators get you close-a three-pad scale weigh tells you what your axles actually carry when hitched and loaded.
      </p>
      <div class="scale-grid">
        <div class="scale-item">
          <h3>Pad 1: Front / Steer Axle</h3>
          <p>Check against Front GAWR. Tongue weight can lever weight off the front axle; a weight-distribution hitch helps restore steering/braking bite.</p>
        </div>
        <div class="scale-item">
          <h3>Pad 2: Rear / Drive Axle</h3>
          <p>Check against Rear GAWR. Rear payload often hits its ceiling before overall tow rating-watch cab passengers, bed gear, and tongue/pin weight.</p>
        </div>
        <div class="scale-item">
          <h3>Pad 3: Trailer Axle(s)</h3>
          <p>Check against Trailer GAWR and tire load ratings. Note that trailer axle weight plus tongue/pin weight equals approximate loaded trailer weight.</p>
        </div>
      </div>
    </section>

    <section id="printSummary" class="print-sheet" aria-hidden="true">
      <div class="print-header">
        <h1>RV Payload &amp; Tongue Weight Breakdown</h1>
        <span class="print-date" id="printTimestamp"></span>
      </div>
      <div id="printStatusBanner" class="print-status"></div>
      <div class="print-section-title">Tow Vehicle &amp; Load Inputs</div>
      <table class="print-table">
        <tbody>
          <tr><th>Trailer Setup Type</th><td id="pType"></td></tr>
          <tr><th>Door-Jamb Max Payload</th><td id="pMaxPayload"></td></tr>
          <tr><th>Max Tow Rating</th><td id="pMaxTow"></td></tr>
          <tr><th>Passengers &amp; Pets in Cab</th><td id="pPassengers"></td></tr>
          <tr><th>Tow Vehicle Bed / Cargo</th><td id="pBedCargo"></td></tr>
          <tr><th>Hitch / Weight-Distribution Hardware Weight</th><td id="pHitchWeight"></td></tr>
          <tr><th>Trailer Unloaded / Dry Weight</th><td id="pDryWeight"></td></tr>
          <tr><th>Fresh Water Tank Estimate</th><td id="pWaterEstimate"></td></tr>
          <tr><th>Total Trailer Cargo (Water, Propane, Gear)</th><td id="pTrailerCargo"></td></tr>
          <tr><th>Estimated Tongue / Pin Weight (%)</th><td id="pTonguePct"></td></tr>
        </tbody>
      </table>
      <div class="print-section-title">Calculated Totals</div>
      <table class="print-table">
        <tbody>
          <tr><th>Estimated Loaded Trailer Weight</th><td id="pLoadedTrailer"></td></tr>
          <tr><th>Tow Rating Margin</th><td id="pTowMargin"></td></tr>
          <tr><th>Estimated Tongue / Pin Weight</th><td id="pTongueWeight"></td></tr>
          <tr><th>Total Payload Used on Tow Vehicle</th><td id="pUsedPayload"></td></tr>
          <tr><th>Remaining Payload Margin</th><td id="pRemaining"></td></tr>
        </tbody>
      </table>
      <div class="print-section-title">Check Before Buying Gear</div>
      <ul class="print-checklist" id="pBuyChecklist"></ul>
      <div class="print-section-title">Pre-Departure &amp; Scale Checklist</div>
      <ul class="print-checklist" id="pDepartureChecklist"></ul>
      <div class="print-notes">
        <p id="pGearNote"></p>
        <p style="margin-top: 0.35rem;">
          Planning estimate only-confirm actual front/rear axle weights (GAWR), GVWR, and GCWR on a certified scale before towing.
        </p>
      </div>
    </section>

    <footer>
      <p>
        For planning estimates only. Always verify front/rear axle ratings (GAWR) and GVWR on a certified commercial scale before towing.
      </p>
    </footer>
  </div>

  <script>
    const LBS_PER_GALLON = 8.34;
    const PCT_PRESETS = {
      travel: [
        { pct: 10, label: "10% Min TT" },
        { pct: 12.5, label: "12.5% Avg TT" },
        { pct: 15, label: "15% Max TT" }
      ],
      fifth: [
        { pct: 18, label: "18% Light 5th" },
        { pct: 20, label: "20% Avg 5th" },
        { pct: 22, label: "22% Heavy 5th" }
      ]
    };
    const DEPARTURE_ITEMS = [
      { key: "tires_cold", text: "Check cold tire PSI on tow vehicle and trailer tires (plus spare)." },
      { key: "coupler_chains", text: "Confirm coupler latch/lock, safety chains crossed, and breakaway cable attached." },
      { key: "brake_lights", text: "Test trailer running lights, brake lights, turn signals, and brake controller gain." },
      { key: "cat_scale", text: "Weigh hitched on a 3-pad scale to verify Steer, Rear, and Trailer axle ratings." }
    ];
    const ids = [
      "maxPayload", "maxTowRating", "passengers", "bedCargo", "hitchWeight",
      "hitchType", "dryWeight", "waterCapGal", "waterFillPct",
      "trailerCargo", "tonguePct"
    ];
    const els = Object.fromEntries(ids.map(id => [id, document.getElementById(id)]));
    const printBtn = document.getElementById("printBtn");
    const buyChecklistEl = document.getElementById("buyChecklist");
    const departureChecklistEl = document.getElementById("departureChecklist");
    const printBuyChecklistEl = document.getElementById("pBuyChecklist");
    const printDepartureChecklistEl = document.getElementById("pDepartureChecklist");
    const waterPresetBtns = Array.from(document.querySelectorAll(".water-preset"));
    const pctPresetsContainer = document.getElementById("pctPresets");
    const checkedState = {};

    function renderPctPresets(typeKey, activePct) {
      pctPresetsContainer.innerHTML = "";
      const list = PCT_PRESETS[typeKey] || PCT_PRESETS.travel;
      list.forEach(item => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "preset-btn" + (Math.abs(item.pct - activePct) < 0.05 ? " active" : "");
        btn.textContent = item.label;
        btn.addEventListener("click", () => {
          els.tonguePct.value = item.pct;
          syncPctPresetHighlight();
          calculate();
        });
        pctPresetsContainer.appendChild(btn);
      });
    }

    function syncPctPresetHighlight() {
      const currentPct = parseFloat(els.tonguePct.value) || 0;
      pctPresetsContainer.querySelectorAll("button").forEach(btn => {
        const match = btn.textContent.match(/^([\\d.]+)%/);
        const btnPct = match ? parseFloat(match[1]) : NaN;
        btn.classList.toggle("active", !Number.isNaN(btnPct) && Math.abs(btnPct - currentPct) < 0.05);
      });
    }

    function updatePctGuideCopy(isFifthWheel, tonguePct) {
      const titleEl = document.getElementById("pctGuideTitle");
      const targetEl = document.getElementById("pctGuideTarget");
      const tipEl = document.getElementById("pctGuideTip");
      if (isFifthWheel) {
        titleEl.textContent = "Pin Weight % Guide (18%-22% Rule)";
        targetEl.textContent = "Target: 18%-22%";
        tipEl.textContent =
          "Most fifth-wheels land near 18%-22% of loaded weight on the kingpin. Slide-outs, front storage, and generator weight shift pin percentage up or down.";
        return;
      }
      titleEl.textContent = "Tongue Weight % Guide (10%-15% Rule)";
      let bandNote = "12%-15% is the sweet spot for most travel trailers.";
      if (tonguePct < 10) {
        bandNote = "Under 10% can increase trailer sway-check rear cargo or rear tank weight.";
      } else if (tonguePct > 15) {
        bandNote = "Above 15% puts extra load on your hitch and rear axle-check front propane, batteries, and WDH setup.";
      }
      targetEl.textContent = "Rule: 10%-15%";
      tipEl.textContent = `${bandNote} Front tongue propane/batteries raise %; gear behind the axle lowers %.`;
    }

    els.hitchType.addEventListener("change", () => {
      const isFifth = els.hitchType.value === "fifth";
      const defaultPct = isFifth ? 20 : 13;
      els.tonguePct.value = defaultPct;
      renderPctPresets(els.hitchType.value, defaultPct);
      calculate();
    });

    ids.forEach(id => {
      if (id !== "hitchType") {
        els[id].addEventListener("input", () => {
          if (id === "waterFillPct") syncWaterPresetHighlight(parseFloat(els.waterFillPct.value) || 0);
          if (id === "tonguePct") syncPctPresetHighlight();
          calculate();
        });
      }
    });

    waterPresetBtns.forEach(btn => {
      btn.addEventListener("click", () => {
        const fill = parseFloat(btn.dataset.fill);
        els.waterFillPct.value = fill;
        syncWaterPresetHighlight(fill);
        calculate();
      });
    });

    function syncWaterPresetHighlight(fill) {
      waterPresetBtns.forEach(btn => {
        btn.classList.toggle("active", parseFloat(btn.dataset.fill) === fill);
      });
    }

    function getWaterStats() {
      const cap = Math.max(0, parseFloat(els.waterCapGal.value) || 0);
      const fillPct = Math.min(100, Math.max(0, parseFloat(els.waterFillPct.value) || 0));
      const gallons = cap * (fillPct / 100);
      const weightLbs = gallons * LBS_PER_GALLON;
      return { cap, fillPct, gallons, weightLbs };
    }

    document.getElementById("setWaterBtn").addEventListener("click", () => {
      const { weightLbs } = getWaterStats();
      els.trailerCargo.value = Math.round(weightLbs);
      calculate();
    });

    document.getElementById("addWaterBtn").addEventListener("click", () => {
      const { weightLbs } = getWaterStats();
      const currentCargo = Math.max(0, parseFloat(els.trailerCargo.value) || 0);
      els.trailerCargo.value = Math.round(currentCargo + weightLbs);
      calculate();
    });

    printBtn.addEventListener("click", () => {
      calculate();
      document.getElementById("printTimestamp").textContent =
        "Generated: " + new Date().toLocaleString();
      window.print();
    });

    function fmt(num) {
      return Math.round(num).toLocaleString("en-US") + " lbs";
    }

    function getBuyChecklistItems(isFifthWheel, tongueWeight, loadedTrailer) {
      const targetTongueRange = `${fmt(tongueWeight * 0.85)} - ${fmt(tongueWeight * 1.15)}`;
      if (isFifthWheel) {
        return [
          { key: "kingpin", text: `Confirm fifth-wheel hitch pin rating is at least ${fmt(tongueWeight)} and trailer GVWR exceeds ${fmt(loadedTrailer)}.` },
          { key: "bed_clearance", text: "Check truck bed length and cab-to-pin clearance so tight turns do not contact the cab." },
          { key: "scale_rating", text: `Verify scale/gauge capacity covers around ${targetTongueRange} pin weight and check rear axle GAWR.` },
          { key: "tpms_sensors", text: "Check trailer tire load range, max cold PSI, and whether you need external or internal TPMS sensors." }
        ];
      }
      return [
        { key: "wdh_rating", text: `Match weight-distribution hitch tongue rating around ${targetTongueRange} (not just trailer gross weight).` },
        { key: "shank_drop", text: "Measure receiver shank size (2 in. vs. 2.5 in.) and drop/rise needed to keep the trailer level." },
        { key: "scale_cap", text: `Confirm tongue weight scale or gauge max rating covers ${fmt(tongueWeight * 1.1)} with headroom.` },
        { key: "tpms_check", text: "Verify trailer tire max PSI and valve stem clearance before choosing TPMS sensors." }
      ];
    }

    function renderListInto(targetUl, items, onToggle) {
      targetUl.innerHTML = "";
      items.forEach(item => {
        const isChecked = Boolean(checkedState[item.key]);
        const li = document.createElement("li");
        if (isChecked) li.classList.add("checked");
        const label = document.createElement("label");
        const cb = document.createElement("input");
        cb.type = "checkbox";
        cb.checked = isChecked;
        cb.addEventListener("change", () => {
          checkedState[item.key] = cb.checked;
          li.classList.toggle("checked", cb.checked);
          onToggle();
        });
        const span = document.createElement("span");
        span.className = "check-text";
        span.textContent = item.text;
        label.appendChild(cb);
        label.appendChild(span);
        li.appendChild(label);
        targetUl.appendChild(li);
      });
    }

    function syncPrintList(targetUl, items) {
      targetUl.innerHTML = "";
      items.forEach(item => {
        const li = document.createElement("li");
        const mark = checkedState[item.key] ? "[x]" : "[ ]";
        li.textContent = `${mark} ${item.text}`;
        targetUl.appendChild(li);
      });
    }

    function calculate() {
      const maxPayload = Math.max(0, parseFloat(els.maxPayload.value) || 0);
      const maxTowRating = Math.max(0, parseFloat(els.maxTowRating.value) || 0);
      const passengers = Math.max(0, parseFloat(els.passengers.value) || 0);
      const bedCargo = Math.max(0, parseFloat(els.bedCargo.value) || 0);
      const hitchWeight = Math.max(0, parseFloat(els.hitchWeight.value) || 0);
      const dryWeight = Math.max(0, parseFloat(els.dryWeight.value) || 0);
      const trailerCargo = Math.max(0, parseFloat(els.trailerCargo.value) || 0);
      const tonguePct = Math.max(0, parseFloat(els.tonguePct.value) || 0);
      const isFifthWheel = els.hitchType.value === "fifth";

      updatePctGuideCopy(isFifthWheel, tonguePct);
      syncPctPresetHighlight();

      const water = getWaterStats();
      document.getElementById("waterWeightReadout").textContent =
        `${water.gallons.toFixed(1)} gal = ${fmt(water.weightLbs)}`;

      const loadedTrailer = dryWeight + trailerCargo;
      const tongueWeight = loadedTrailer * (tonguePct / 100);
      const usedPayload = passengers + bedCargo + hitchWeight + tongueWeight;
      const remaining = maxPayload - usedPayload;

      const towMarginText = maxTowRating > 0
        ? (loadedTrailer <= maxTowRating
            ? `${fmt(maxTowRating - loadedTrailer)} under tow rating`
            : `${fmt(loadedTrailer - maxTowRating)} OVER tow rating`)
        : "Set tow rating above";

      document.getElementById("outLoadedTrailer").textContent = fmt(loadedTrailer);
      document.getElementById("outTowMargin").textContent = towMarginText;
      document.getElementById("outTongueWeight").textContent = fmt(tongueWeight);
      document.getElementById("outPctSub").textContent = `${tonguePct}% of loaded trailer`;
      document.getElementById("outUsedPayload").textContent = fmt(usedPayload);
      document.getElementById("outRemaining").textContent = fmt(remaining);

      const banner = document.getElementById("statusBanner");
      const gearText = document.getElementById("gearRecommendation");
      const overTow = maxTowRating > 0 && loadedTrailer > maxTowRating;
      let statusMessage = "";
      if (remaining < 0 || overTow) {
        banner.className = "status-banner status-danger";
        if (remaining < 0 && overTow) {
          statusMessage = `Over payload by ${fmt(Math.abs(remaining))} AND over tow rating by ${fmt(loadedTrailer - maxTowRating)}. Reduce vehicle/tongue load and trailer cargo.`;
        } else if (remaining < 0) {
          statusMessage = `Over payload capacity by ${fmt(Math.abs(remaining))}. Shift cargo out of the tow vehicle or reduce trailer tongue weight.`;
        } else {
          statusMessage = `Loaded trailer exceeds tow rating by ${fmt(loadedTrailer - maxTowRating)}. Check trailer dry/cargo weight and GCWR.`;
        }
      } else if (remaining < 200) {
        banner.className = "status-banner status-warn";
        statusMessage = `Tight margin: only ${fmt(remaining)} payload remaining. Double-check fresh water weight and scale your axles.`;
      } else {
        banner.className = "status-banner status-ok";
        statusMessage = `Within payload limit with ${fmt(remaining)} margin remaining. Verify actual weights on a certified scale.`;
      }
      banner.textContent = statusMessage;

      let gearMessage = "";
      if (isFifthWheel) {
        gearMessage = `Estimated pin weight is ${fmt(tongueWeight)}. Confirm your truck's rear axle rating (RAWR) and fifth-wheel hitch rating match your loaded trailer.`;
      } else if (tongueWeight >= 500) {
        gearMessage = `Estimated tongue weight is ${fmt(tongueWeight)}-most receivers require a weight-distribution hitch above 500 lbs tongue weight.`;
      } else {
        gearMessage = `Estimated tongue weight is ${fmt(tongueWeight)}. Confirm your receiver's dead-weight vs. weight-distributing rating before towing.`;
      }
      gearText.textContent = gearMessage;

      document.getElementById("checklistContext").textContent = isFifthWheel
        ? `For a ~${fmt(tongueWeight)} pin weight setup:`
        : `For a ~${fmt(tongueWeight)} tongue weight setup:`;

      const buyItems = getBuyChecklistItems(isFifthWheel, tongueWeight, loadedTrailer);
      renderListInto(buyChecklistEl, buyItems, () => syncPrintList(printBuyChecklistEl, buyItems));
      renderListInto(departureChecklistEl, DEPARTURE_ITEMS, () =>
        syncPrintList(printDepartureChecklistEl, DEPARTURE_ITEMS)
      );
      syncPrintList(printBuyChecklistEl, buyItems);
      syncPrintList(printDepartureChecklistEl, DEPARTURE_ITEMS);

      document.getElementById("printStatusBanner").textContent = statusMessage;
      document.getElementById("pType").textContent =
        isFifthWheel ? "Fifth-Wheel / Gooseneck" : "Travel Trailer";
      document.getElementById("pMaxPayload").textContent = fmt(maxPayload);
      document.getElementById("pMaxTow").textContent = maxTowRating > 0 ? fmt(maxTowRating) : "Not entered";
      document.getElementById("pPassengers").textContent = fmt(passengers);
      document.getElementById("pBedCargo").textContent = fmt(bedCargo);
      document.getElementById("pHitchWeight").textContent = fmt(hitchWeight);
      document.getElementById("pDryWeight").textContent = fmt(dryWeight);
      document.getElementById("pWaterEstimate").textContent =
        `${water.gallons.toFixed(1)} of ${water.cap} gal (${water.fillPct}%) = ${fmt(water.weightLbs)}`;
      document.getElementById("pTrailerCargo").textContent = fmt(trailerCargo);
      document.getElementById("pTonguePct").textContent = `${tonguePct}%`;
      document.getElementById("pLoadedTrailer").textContent = fmt(loadedTrailer);
      document.getElementById("pTowMargin").textContent = towMarginText;
      document.getElementById("pTongueWeight").textContent = fmt(tongueWeight);
      document.getElementById("pUsedPayload").textContent = fmt(usedPayload);
      document.getElementById("pRemaining").textContent = fmt(remaining);
      document.getElementById("pGearNote").textContent = gearMessage;
    }

    renderPctPresets(els.hitchType.value, parseFloat(els.tonguePct.value) || 13);
    calculate();
  </script>
</body>
</html>
"""

LANDING_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Essential RV Parts &amp; Maintenance Gear - Practical Picks &amp; Fitment Checks</title>
  <style>
    :root {
      --bg: #0f1115;
      --surface: #171a21;
      --card-bg: #1c2029;
      --text: #eef1f6;
      --muted: #a4adbd;
      --accent: #3b82f6;
      --border: #282d37;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      padding: 2rem 1rem 4rem;
    }
    .container { max-width: 960px; margin: 0 auto; }
    header {
      border-bottom: 1px solid var(--border);
      padding-bottom: 1.25rem;
      margin-bottom: 1.25rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-end;
      gap: 1rem;
    }
    h1 { font-size: 1.85rem; margin-bottom: 0.35rem; }
    .subtitle { color: var(--muted); font-size: 0.96rem; max-width: 660px; }
    .filter-bar { display: flex; flex-wrap: wrap; gap: 0.45rem; }
    .filter-btn {
      background: var(--surface);
      color: var(--muted);
      border: 1px solid var(--border);
      padding: 0.42rem 0.78rem;
      border-radius: 6px;
      font-size: 0.85rem;
      font-weight: 500;
      cursor: pointer;
    }
    .filter-btn.active, .filter-btn:hover {
      background: var(--accent);
      color: #fff;
      border-color: var(--accent);
    }
    .disclosure {
      background: var(--surface);
      border: 1px solid var(--border);
      border-left: 4px solid var(--accent);
      padding: 0.8rem 1rem;
      border-radius: 6px;
      font-size: 0.88rem;
      color: var(--muted);
      margin-bottom: 1.75rem;
    }
    .disclosure strong { color: var(--text); }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
      gap: 1.25rem;
      margin-bottom: 2rem;
    }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 1rem;
    }
    .card.hidden { display: none; }
    .cat-tag {
      display: inline-block;
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: #93c5fd;
      background: rgba(59, 130, 246, 0.12);
      border: 1px solid rgba(59, 130, 246, 0.3);
      padding: 0.18rem 0.5rem;
      border-radius: 4px;
      margin-bottom: 0.55rem;
    }
    .card h2 { font-size: 1.15rem; margin-bottom: 0.35rem; }
    .card-desc { font-size: 0.89rem; color: var(--muted); margin-bottom: 0.85rem; }
    .detail-block {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 0.7rem 0.8rem;
      margin-bottom: 0.65rem;
      font-size: 0.84rem;
    }
    .detail-label { font-weight: 700; display: block; margin-bottom: 0.2rem; }
    .label-fit { color: #86efac; }
    .label-mistake { color: #fcd34d; }
    .label-skip { color: var(--muted); }
    .checks {
      list-style: none;
      display: grid;
      gap: 0.35rem;
      font-size: 0.83rem;
      color: var(--muted);
      margin-top: 0.35rem;
    }
    .checks li::before { content: "• "; color: var(--accent); font-weight: bold; }
    .cta-btn {
      display: block;
      text-align: center;
      background: var(--accent);
      color: #fff;
      text-decoration: none;
      font-weight: 600;
      font-size: 0.9rem;
      padding: 0.62rem 0.9rem;
      border-radius: 6px;
    }
    .cta-btn:hover { opacity: 0.92; }
    .cta-sub {
      text-align: center;
      font-size: 0.76rem;
      color: var(--muted);
      margin-top: 0.35rem;
    }
    .guide-box {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      margin-bottom: 1.5rem;
    }
    .guide-box h2 { font-size: 1.15rem; margin-bottom: 0.75rem; }
    .guide-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; }
    .guide-table th, .guide-table td {
      border: 1px solid var(--border);
      padding: 0.6rem 0.75rem;
      text-align: left;
      vertical-align: top;
    }
    .guide-table th { background: var(--card-bg); color: var(--text); font-weight: 600; }
    .guide-table td { color: var(--muted); }
    footer {
      border-top: 1px solid var(--border);
      padding-top: 1rem;
      font-size: 0.82rem;
      color: var(--muted);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 0.75rem;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div>
        <h1>RV Parts &amp; Maintenance Gear</h1>
        <p class="subtitle">
          Practical hardware picks focused on fitment, real-world failure points, and avoiding expensive mistakes at the campground or shop.
        </p>
        <p><a href="calculator/">Open the RV towing &amp; payload calculator &rarr;</a></p>
      </div>
      <div class="filter-bar" role="group" aria-label="Filter by category">
        <button type="button" class="filter-btn active" data-filter="all">All Gear</button>
        <button type="button" class="filter-btn" data-filter="water">Water</button>
        <button type="button" class="filter-btn" data-filter="electrical">Electrical</button>
        <button type="button" class="filter-btn" data-filter="roof">Roof &amp; Seals</button>
      </div>
    </header>

    <div class="disclosure">
      <strong>Affiliate Disclosure:</strong> Outbound product buttons are affiliate links (<code>rel="nofollow sponsored"</code>).
      If you purchase through them, a small commission may be earned at no extra cost to you. Always confirm part specs against your rig's manual before ordering.
    </div>

    <main class="grid" id="gearGrid">
      <article class="card" data-category="water">
        <div>
          <span class="cat-tag">Water System</span>
          <h2>Brass Water Pressure Regulator (With Gauge)</h2>
          <p class="card-desc">
            Steps down campground city-water spikes to a safe range so RV PEX lines, fittings, and valves don't get hammered.
          </p>
          <div class="detail-block">
            <span class="detail-label label-fit">Who It Fits Best</span>
            RVs hooking up to park city-water spigots where line pressure varies or exceeds 50-60 PSI.
          </div>
          <div class="detail-block">
            <span class="detail-label label-mistake">Common Mistake to Avoid</span>
            Buying an unverified regulator without a gauge-you can't tell if it's creeping high or restricting flow too much while showering.
          </div>
          <div class="detail-block">
            <span class="detail-label label-skip">What to Skip</span>
            Skip cheap pot-metal/zinc fittings if you tow often or park in rough conditions; lead-free brass with a readable gauge lasts much longer.
          </div>
          <ul class="checks">
            <li>Confirm 3/4-inch garden hose (GHT) threads for city hookups</li>
            <li>Check target output (typically 40-50 PSI) and flow rate</li>
            <li>Watch for thread corrosion and inspect screen washers</li>
          </ul>
        </div>
        <div>
          <a class="cta-btn" href="https://example.com/aff-water-regulator" rel="nofollow sponsored">
            Compare Brass Pressure Regulators
          </a>
          <div class="cta-sub">Affiliate link • Check thread &amp; PSI specs</div>
        </div>
      </article>

      <article class="card" data-category="electrical">
        <div>
          <span class="cat-tag">Electrical</span>
          <h2>30A / 50A RV Surge &amp; Voltage Protector</h2>
          <p class="card-desc">
            Guards converters, AC units, and appliances against open ground, reverse polarity, low voltage, and surges at pedestal hookups.
          </p>
          <div class="detail-block">
            <span class="detail-label label-fit">Who It Fits Best</span>
            Anyone plugging into older campground pedestals, fairgrounds, or unknown outlets.
          </div>
          <div class="detail-block">
            <span class="detail-label label-mistake">Common Mistake to Avoid</span>
            Ordering a 30A unit for a 50A rig (or vice versa) without matching your shore-power cord amp rating and plug configuration.
          </div>
          <div class="detail-block">
            <span class="detail-label label-skip">What to Skip</span>
            Skip basic multi-outlet strips that only block minor spikes-look for clear fault indicators or voltage protection suited to your setup.
          </div>
          <ul class="checks">
            <li>Match 30A (TT-30) vs. 50A (14-50) shore power amperage</li>
            <li>Decide between portable pedestal unit vs. hardwired/inline</li>
            <li>Verify weather resistance if exposed to rain</li>
          </ul>
        </div>
        <div>
          <a class="cta-btn" href="https://example.com/aff-surge-protector" rel="nofollow sponsored">
            Compare 30A &amp; 50A Surge Protectors
          </a>
          <div class="cta-sub">Affiliate link • Match shore amperage first</div>
        </div>
      </article>

      <article class="card" data-category="roof">
        <div>
          <span class="cat-tag">Roof &amp; Seals</span>
          <h2>Self-Leveling Lap Sealant (Horizontal Seams)</h2>
          <p class="card-desc">
            Flows smooth over flat roof screws, vents, and seam edges-paired with non-sag sealant for vertical walls and trim.
          </p>
          <div class="detail-block">
            <span class="detail-label label-fit">Who It Fits Best</span>
            Routine roof seam touch-ups around vents, antenna bases, and screw heads on flat/low-slope roofs.
          </div>
          <div class="detail-block">
            <span class="detail-label label-mistake">Common Mistake to Avoid</span>
            Putting self-leveling sealant on vertical side walls (it runs/drips) or mixing incompatible sealant chemistries over old caulk.
          </div>
          <div class="detail-block">
            <span class="detail-label label-skip">What to Skip</span>
            Don't skip cleaning and drying the surface first-sealing over dirt, chalk, or dampness leads to early peeling and leaks.
          </div>
          <ul class="checks">
            <li>Identify roof membrane (EPDM, TPO, fiberglass/aluminum)</li>
            <li>Use self-leveling on flat seams; non-sag on vertical edges</li>
            <li>Check cure time and application temperature window</li>
          </ul>
        </div>
        <div>
          <a class="cta-btn" href="https://example.com/aff-roof-sealant" rel="nofollow sponsored">
            Compare Self-Leveling Sealants
          </a>
          <div class="cta-sub">Affiliate link • Check membrane &amp; slope</div>
        </div>
      </article>
    </main>

    <section class="guide-box">
      <h2>Quick Decision Matrix Before You Click</h2>
      <table class="guide-table">
        <thead>
          <tr>
            <th>Part</th>
            <th>Primary Job</th>
            <th>Biggest Pitfall</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Pressure Regulator</strong></td>
            <td>Protects plumbing from high/spiking city water PSI</td>
            <td>No gauge to verify actual PSI or flow drop</td>
          </tr>
          <tr>
            <td><strong>Surge Protector</strong></td>
            <td>Warns/protects against pedestal wiring faults &amp; surges</td>
            <td>Wrong amperage (30A vs. 50A) or indoor-only box in rain</td>
          </tr>
          <tr>
            <td><strong>Lap Sealant</strong></td>
            <td>Seals flat roof seams, vents, and fasteners</td>
            <td>Using self-leveling on vertical walls or over dirty seams</td>
          </tr>
        </tbody>
      </table>
    </section>

    <footer>
      <span>Single-file static page • Zero AI runtime token cost</span>
      <span>Always verify manufacturer ratings and local safety guidelines</span>
    </footer>
  </div>

  <script>
    const filterBtns = Array.from(document.querySelectorAll(".filter-btn"));
    const cards = Array.from(document.querySelectorAll(".card"));

    filterBtns.forEach(btn => {
      btn.addEventListener("click", () => {
        const filter = btn.dataset.filter;
        filterBtns.forEach(b => b.classList.toggle("active", b === btn));
        cards.forEach(card => {
          const matches = filter === "all" || card.dataset.category === filter;
          card.classList.toggle("hidden", !matches);
        });
      });
    });
  </script>
</body>
</html>
"""

EPN_LINKS_PY = '''"""eBay Partner Network (EPN) affiliate link builder utility."""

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
    output_path.write_text("\\n".join(converted) + ("\\n" if converted else ""), encoding="utf-8")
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
'''

DEAL_BOT_PY = '''"""SQLite price-drop deal alert bot with EPN link support (no paid APIs)."""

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
'''

WATCHLIST_EXAMPLE_JSON = """[
  {
    "item_id": "ebay-rv-regulator-1",
    "title": "Lead-Free Brass RV Water Pressure Regulator w/ Gauge",
    "url": "https://www.ebay.com/itm/123456789?var=111",
    "current_price": 24.99,
    "min_drop_pct": 15.0,
    "caveat": "Confirm 3/4-inch GHT threads and check for open-box or missing washer notes.",
    "customid": "rv_deal_bot"
  },
  {
    "item_id": "ebay-rv-surge-30a-1",
    "title": "30A RV Circuit Analyzer & Surge Protector",
    "url": "https://www.ebay.com/itm/987654321?var=222",
    "current_price": 79.00,
    "min_drop_pct": 12.0,
    "caveat": "Verify TT-30 shore plug fitment and outdoor weather protection before buying.",
    "customid": "rv_deal_bot"
  }
]
"""


def scaffold_toolkit(target_dir: Path, force: bool = False) -> Dict[str, str]:
    """Write all toolkit files into target_dir."""
    files: Dict[str, str] = {
        "calculator/index.html": CALCULATOR_HTML.lstrip(),
        "landing/index.html": LANDING_HTML.lstrip(),
        "scripts/epn_links.py": EPN_LINKS_PY.lstrip(),
        "scripts/deal_bot.py": DEAL_BOT_PY.lstrip(),
        "watchlist.example.json": WATCHLIST_EXAMPLE_JSON.lstrip(),
    }

    statuses: Dict[str, str] = {}
    for rel_path, content in files.items():
        out_path = target_dir / rel_path
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if out_path.exists() and not force:
            statuses[rel_path] = "skipped (exists; use --force to overwrite)"
            continue
        out_path.write_text(content, encoding="utf-8")
        statuses[rel_path] = "written"

    return statuses


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build all RV & Gear Monetization Toolkit files in a target directory."
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("."),
        help="Target output directory (default: current directory).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files if they already exist.",
    )
    args = parser.parse_args()

    results = scaffold_toolkit(args.out_dir, force=args.force)
    for rel_path, status in results.items():
        print(f"{rel_path}: {status}")


if __name__ == "__main__":
    main()
