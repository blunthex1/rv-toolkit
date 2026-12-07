"""Master generator script to scaffold the Low-Token RV & Gear Monetization Toolkit."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from datetime import date
from html import escape as html_escape
from html import unescape as html_escape_unescape
from urllib.parse import urlencode
from pathlib import Path
from typing import Dict

import rv_content_gear
import rv_content_guides
import rv_content_tools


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


# ---------------------------------------------------------------------------
# Expansion: shared navigation, additional tool pages, and owner's manual directory
# ---------------------------------------------------------------------------

LINKS_CHECKED_ON = "2026-12-07"

# (label, path relative to site root). Home is the site root.
SITE_URL = "https://blunthex1.github.io/rv-toolkit/"

SITE_PAGES = [
    ("Home", ""),
    ("Tools", "tools/"),
    ("Gear", "gear/"),
    ("Troubleshooting", "troubleshooting/"),
    ("Glossary", "glossary/"),
    ("FAQ", "faq/"),
    ("Owner's Manuals", "manuals/"),
]

# Pages not listed here highlight the "Tools" nav item.
NAV_GROUP = {"gear/": "gear/", "troubleshooting/": "troubleshooting/", "glossary/": "glossary/",
             "faq/": "faq/", "manuals/": "manuals/", "tools/": "tools/"}

# (group, [(slug, name, blurb)]) shown on the Tools hub.
TOOL_GROUPS = [
    ("Weight, towing & tires", [
        ("calculator", "Payload & Tongue Weight", "Check payload, tongue weight, and axle loads."),
        ("towcap", "Tow Vehicle Capacity Check", "Payload, GVWR, GCWR, tow rating, and the heaviest trailer you can tow."),
        ("towing", "Towing & Hitch Guide", "Quick safe-towing check, hitch classes, and tips."),
        ("tires", "Tire Load, Pressure & Age", "Load per tire, DOT date code age, and pressure vs. temperature."),
    ]),
    ("Power, water & propane", [
        ("electrical", "30/50 Amp Electrical Load", "See whether you are within shore-power limits."),
        ("power", "Battery & Solar Sizing", "Size batteries, panels, controller, and inverter."),
        ("generator", "Generator Sizing", "Running and surge watts, adjusted for elevation."),
        ("boondock", "Boondocking Budget", "How many days your water, tanks, and batteries last."),
        ("tanks", "Propane & Water Duration", "How long propane and fresh water last."),
        ("fridge", "Fridge & Propane Runtime", "Daily propane use and days remaining."),
        ("holding", "Holding Tank Planner", "When to dump, based on your habits."),
    ]),
    ("Trip planning", [
        ("trip", "Trip & Fuel Cost", "Fuel, campsite, and total trip cost."),
        ("travelday", "Travel-Day & Campground Planner", "Driving hours, stops, arrival time, and set-up checklists."),
    ]),
    ("Checklists", [
        ("buying", "Buying & Inspection Checklist", "What to check before you buy a new or used RV."),
        ("maintenance", "Maintenance Checklists", "Pre-trip, spring, winterizing, and annual."),
        ("packing", "Packing Checklist", "Kitchen, hookups, tools, documents, pets, and kids."),
        ("safety", "Safety & Emergency", "First-aid, roadside, campsite safety, and emergency plan."),
    ]),
]

NAV_CSS = r"""
.rvnav{background:#10131a;border-bottom:1px solid #282d37;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;position:sticky;top:0;z-index:50}
.rvnav ul{list-style:none;margin:0 auto;padding:.45rem .75rem;display:flex;flex-wrap:wrap;gap:.25rem;max-width:1100px}
.rvnav a{display:block;padding:.35rem .65rem;border-radius:6px;color:#a4adbd;text-decoration:none;font-size:.86rem;font-weight:500}
.rvnav a:hover{background:#1c2029;color:#fff}
.rvnav a[aria-current="page"]{background:#3b82f6;color:#fff}
@media print{.rvnav{display:none}}
@media(max-width:640px){.rvnav ul{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch}.rvnav a{white-space:nowrap}}
"""


# Amazon Associates tracking ID (public, not a secret). Change it here to re-tag every link.
AMAZON_TAG = "campinghelp05-20"
AMAZON_DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
GENERAL_DISCLOSURE = (
    "Some links on this site are affiliate links. If you buy through them we may earn a "
    "commission at no extra cost to you."
)

# key -> (title, note, ASIN or None, Amazon search terms used when ASIN is None).
# ASINs were confirmed on amazon.com on LINKS_CHECKED_ON (page title matched the product).
# Entries without an ASIN deliberately link to a tagged Amazon search instead.
PICKS = {
    "regulator": ("Camco brass water pressure regulator (40055)", "Protects RV plumbing from high city water pressure.", "B003BZD08U", ""),
    "surge30": ("Progressive Industries EMS-HW30C surge protector, 30 amp", "Hardwired surge/EMS protection for 30A rigs.", "B002UC6RSA", ""),
    "surge50": ("50 amp RV surge protector / EMS", "Match the amperage to your rig; compare current models.", None, "50 amp RV surge protector EMS"),
    "blocks": ("Camco heavy-duty leveling blocks (44505)", "Interlocking blocks for single or dual wheels and jacks.", "B00480BWCI", ""),
    "chocks": ("Camco RV wheel chocks, 2-pack (44414)", "Hold the trailer in place when unhitching or parking.", "B00K1C1WC2", ""),
    "gauge": ("RV tire pressure gauge (up to 100 PSI)", "Check cold pressure before every trip.", None, "RV tire pressure gauge 100 psi"),
    "tpms": ("RV tire pressure monitoring system (TPMS)", "Live pressure and temperature alerts while towing.", None, "RV TPMS tire pressure monitoring system"),
    "sewer": ("Camco RhinoFLEX 20-ft sewer hose kit (39742)", "Complete hose kit with clear elbow and adapter.", "B01HPHR30U", ""),
    "scale": ("Sherline LM 2000 trailer tongue weight scale", "Measure tongue weight directly, up to 2,000 lb.", "B007REK28M", ""),
    "mppt": ("12V MPPT solar charge controller", "Size to your array: see the Power page.", None, "12V MPPT solar charge controller 30A"),
    "lifepo4": ("12V LiFePO4 RV battery", "Compare capacities against your daily amp-hours.", None, "12V 100Ah LiFePO4 battery RV"),
    "propane": ("Propane tank level gauge", "Know how much propane is left before the trip.", None, "propane tank gauge 20 lb"),
    "antifreeze": ("RV antifreeze (propylene glycol)", "For winterizing water lines.", None, "RV antifreeze propylene glycol winterizing"),
    "gen": ("Portable inverter generator", "Size it with the Generator Sizing tool.", None, "inverter generator 3000 watt RV ready"),
    "multimeter": ("Digital multimeter", "Voltage, continuity, and DC amps for troubleshooting.", None, "digital multimeter"),
    "firstaid": ("First-aid kit", "A good base kit; build on it with our checklist.", None, "first aid kit 200 piece"),
    "codetector": ("RV propane and carbon monoxide detector (12V)", "Replace by the date printed on the unit.", None, "RV propane carbon monoxide detector 12V"),
    "extinguisher": ("ABC fire extinguisher for RV", "Mount near the exit; check gauge and date.", None, "ABC fire extinguisher RV"),
    "roadside": ("Roadside emergency kit", "Triangles, jumper cables, and basic tools.", None, "roadside emergency kit"),
    "waterbladder": ("Portable RV water tank", "Extends fresh water for boondocking.", None, "RV portable water tank fresh water"),
    "tanktreat": ("RV holding tank treatment", "Enzyme-based odor control.", None, "RV holding tank treatment"),
    "wdh": ("Weight distribution hitch with sway control", "Match to your trailer weight and tongue weight range.", None, "weight distribution hitch with sway control"),
    "brake": ("Trailer brake controller", "Proportional controllers brake more smoothly.", None, "trailer brake controller proportional"),
    "sealant": ("Self-leveling lap sealant for RV roofs", "Check compatibility with your roof material.", None, "RV self leveling lap sealant"),
}

PAGE_PICKS = {
    "buying": ["multimeter", "codetector", "extinguisher", "gauge"],
    "boondock": ["lifepo4", "mppt", "waterbladder", "gen"],
    "generator": ["gen", "surge30", "surge50"],
    "fridge": ["propane", "codetector"],
    "holding": ["sewer", "tanktreat"],
    "towcap": ["scale", "wdh", "brake"],
    "packing": ["regulator", "blocks", "chocks", "firstaid"],
    "safety": ["firstaid", "extinguisher", "codetector", "roadside"],
    "travelday": ["gauge", "tpms", "chocks", "blocks"],
    "troubleshooting": ["multimeter", "sealant"],
    "landing": ["regulator", "surge30", "surge50", "blocks", "chocks", "gauge", "sewer", "scale"],
    "calculator": ["scale", "gauge", "tpms"],
    "tires": ["gauge", "tpms", "chocks"],
    "electrical": ["surge30", "surge50"],
    "power": ["mppt", "lifepo4"],
    "tanks": ["regulator", "propane", "sewer"],
    "maintenance": ["antifreeze", "blocks", "chocks", "sewer"],
    "towing": ["scale", "tpms", "chocks", "blocks"],
}

AMZ_CSS = r"""
.rv-picks{max-width:1000px;margin:1.5rem auto;padding:1rem 1.2rem;background:#171a21;border:1px solid #282d37;border-radius:10px;color:#eef1f6;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
.rv-picks h2{font-size:1.15rem;margin-bottom:.2rem}
.rv-picks .rv-sub{color:#a4adbd;font-size:.82rem;margin-bottom:.8rem}
.rv-picks ul{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:.7rem;margin:0;padding:0}
.rv-picks li{background:#1c2029;border:1px solid #282d37;border-radius:8px;padding:.7rem .8rem;display:flex;flex-direction:column;gap:.35rem}
.rv-picks strong{font-size:.92rem}
.rv-picks span{color:#a4adbd;font-size:.82rem;flex:1}
.rv-picks a{align-self:flex-start;background:#3b82f6;color:#fff;border-radius:6px;padding:.35rem .7rem;font-size:.82rem;font-weight:600;text-decoration:none}
.rv-amz{width:100%;flex-basis:100%;margin-top:.5rem;font-size:.82rem;color:#a4adbd}
"""


def amazon_url(asin, query: str) -> str:
    if asin:
        return f"https://www.amazon.com/dp/{asin}?tag={AMAZON_TAG}"
    return "https://www.amazon.com/s?" + urlencode({"k": query, "tag": AMAZON_TAG})


def picks_html(page_key: str) -> str:
    keys = PAGE_PICKS.get(page_key)
    if not keys:
        return ""
    items = []
    for k in keys:
        title, note, asin, query = PICKS[k]
        label = "View on Amazon" if asin else "Search on Amazon"
        items.append(
            f'<li><strong>{html_escape(title)}</strong><span>{html_escape(note)}</span>'
            f'<a href="{html_escape(amazon_url(asin, query))}" target="_blank" '
            f'rel="sponsored nofollow noopener">{label}</a></li>'
        )
    return (
        '<section class="rv-picks"><h2>Gear picks on Amazon</h2>'
        f'<p class="rv-sub">Affiliate links. {AMAZON_DISCLOSURE} Check current price, reviews, and fitment on Amazon before buying.</p>'
        "<ul>" + "".join(items) + "</ul></section>"
    )


PLACEHOLDER_SEARCHES = {
    "aff-water-regulator": "RV brass water pressure regulator with gauge",
    "aff-surge-protector": "RV surge protector 30 amp 50 amp",
    "aff-roof-sealant": "RV self-leveling lap sealant",
    "aff-wdh-hitch": "weight distribution hitch with sway control",
    "aff-tongue-scale": "trailer tongue weight scale",
    "aff-tpms": "RV TPMS tire pressure monitoring system",
}


def tag_placeholder_links(html: str) -> str:
    """Point the template's placeholder affiliate buttons at tagged Amazon searches."""
    for slug, query in PLACEHOLDER_SEARCHES.items():
        old = f'href="https://example.com/{slug}" rel="nofollow sponsored"'
        new = f'href="{html_escape(amazon_url(None, query))}" target="_blank" rel="sponsored nofollow noopener"'
        html = html.replace(old, new)
    if "example.com/aff-" in html:
        raise ValueError("untagged placeholder affiliate link remains")
    return html


def footer_disclosure_html() -> str:
    return f'<p class="rv-amz">{AMAZON_DISCLOSURE} {GENERAL_DISCLOSURE}</p>'


def nav_html(prefix: str, current: str) -> str:
    group = "" if current == "" else NAV_GROUP.get(current, "tools/")
    items = []
    for label, path in SITE_PAGES:
        href = (prefix + path) if (prefix + path) else "./"
        cur = ' aria-current="page"' if path == group else ""
        items.append(f'<li><a href="{href}"{cur}>{label.replace("&", "&amp;")}</a></li>')
    return '<nav class="rvnav" aria-label="RV toolkit"><ul>' + "".join(items) + "</ul></nav>"


def seo_meta(slug: str, title: str, desc: str, with_description: bool = True) -> str:
    url = html_escape(SITE_URL + slug, quote=True)
    t, d = html_escape(title, quote=True), html_escape(desc, quote=True)
    tags = [f'<link rel="canonical" href="{url}" />', '<meta name="theme-color" content="#0f1115" />',
            '<meta property="og:type" content="website" />', '<meta property="og:site_name" content="RV Toolkit" />',
            f'<meta property="og:title" content="{t}" />', f'<meta property="og:url" content="{url}" />',
            '<meta name="twitter:card" content="summary" />']
    if desc:
        if with_description:
            tags.insert(0, f'<meta name="description" content="{d}" />')
        tags.append(f'<meta property="og:description" content="{d}" />')
    return "\n".join(tags)


def inject_nav(html: str, prefix: str, current: str, page_key: str = "") -> str:
    """Add the shared nav, Amazon picks, SEO tags, and footer disclosure to an existing generated page."""
    if "</head>" not in html or "<body>" not in html or "<footer>" not in html:
        raise ValueError("page is missing <head>, <body>, or <footer>")
    html = tag_placeholder_links(html)
    tm = re.search(r"<title>(.*?)</title>", html, re.S)
    dm = re.search(r'<meta name="description" content="([^"]*)"', html)
    seo = seo_meta(current, html_escape_unescape(tm.group(1)) if tm else "RV Toolkit",
                   html_escape_unescape(dm.group(1)) if dm else "", with_description=False)
    html = html.replace("</head>", seo + "\n<style>" + NAV_CSS + AMZ_CSS + "</style>\n</head>", 1)
    html = html.replace("<footer>", picks_html(page_key) + "\n<footer>", 1)
    html = html.replace("</footer>", footer_disclosure_html() + "</footer>", 1)
    return html.replace("<body>", "<body>\n" + nav_html(prefix, current), 1)


PAGE_CSS = r"""
:root{--bg:#0f1115;--surface:#171a21;--card:#1c2029;--text:#eef1f6;--muted:#a4adbd;--accent:#3b82f6;--border:#282d37;--ok:#22c55e;--warn:#f59e0b;--bad:#ef4444}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.55}
.wrap{max-width:1000px;margin:0 auto;padding:1.75rem 1rem 4rem}
h1{font-size:1.8rem;margin-bottom:.35rem}
h2{font-size:1.25rem;margin:0 0 .75rem}
h3{font-size:1rem;margin:1rem 0 .4rem}
.lead{color:var(--muted);max-width:720px;margin-bottom:1.25rem}
.card{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:1.1rem 1.2rem;margin-bottom:1.25rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:.8rem}
label{display:block;font-size:.82rem;color:var(--muted);margin-bottom:.2rem}
input,select{width:100%;background:#0f1115;color:var(--text);border:1px solid var(--border);border-radius:6px;padding:.45rem .55rem;font-size:.95rem}
input[type=checkbox]{width:auto}
input:focus,select:focus,button:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:1px}
button,.btn{display:inline-block;background:var(--accent);color:#fff;border:0;border-radius:6px;padding:.5rem .9rem;font-size:.9rem;font-weight:600;cursor:pointer;text-decoration:none}
button.secondary,.btn.secondary{background:var(--card);border:1px solid var(--border);color:var(--muted)}
button.secondary:hover,.btn.secondary:hover{color:#fff}
.results{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:.7rem;margin-top:1rem}
.stat{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:.7rem .8rem}
.stat .k{font-size:.76rem;color:var(--muted)}
.stat .v{font-size:1.25rem;font-weight:700}
.ok{color:var(--ok)}.warn{color:var(--warn)}.bad{color:var(--bad)}
.note{font-size:.85rem;color:var(--muted);margin-top:.6rem}
.msg{margin-top:.8rem;padding:.6rem .8rem;border-radius:6px;border:1px solid var(--border);background:var(--card);font-size:.9rem}
table{width:100%;border-collapse:collapse;font-size:.9rem}
th,td{text-align:left;padding:.4rem .5rem;border-bottom:1px solid var(--border)}
th{color:var(--muted);font-weight:600;font-size:.8rem}
td input,td select{padding:.3rem .4rem}
.chips{display:flex;flex-wrap:wrap;gap:.4rem;margin:.6rem 0}
.chip{background:var(--surface);color:var(--muted);border:1px solid var(--border);border-radius:999px;padding:.3rem .75rem;font-size:.82rem;cursor:pointer}
.chip.active,.chip:hover{background:var(--accent);border-color:var(--accent);color:#fff}
.checklist{list-style:none}
.checklist li{padding:.3rem 0;border-bottom:1px solid var(--border)}
.checklist label{display:flex;gap:.55rem;align-items:flex-start;color:var(--text);font-size:.95rem;margin:0;cursor:pointer}
.checklist input:checked+span{color:var(--muted);text-decoration:line-through}
.bar{height:10px;background:#0f1115;border:1px solid var(--border);border-radius:6px;overflow:hidden;margin-top:.4rem}
.bar>div{height:100%;background:var(--ok);width:0}
.dir{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:.9rem}
.dir .card{margin:0;display:flex;flex-direction:column;gap:.5rem}
.tag{font-size:.72rem;color:var(--muted);text-transform:uppercase;letter-spacing:.04em}
.badge{align-self:flex-start;font-size:.72rem;border-radius:4px;padding:.1rem .4rem;border:1px solid var(--border)}
.badge.v{color:var(--ok);border-color:var(--ok)}.badge.u{color:var(--warn);border-color:var(--warn)}
.row{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center}
.disclaimer{border-left:4px solid var(--warn)}
footer{margin-top:2rem;padding-top:1rem;border-top:1px solid var(--border);color:var(--muted);font-size:.82rem}
a{color:#7ab0ff}
@media(max-width:640px){.wrap{padding:1.1rem .75rem 3rem}h1{font-size:1.45rem}.card{padding:.9rem}input,select{font-size:16px}table{display:block;overflow-x:auto}.results{grid-template-columns:1fr 1fr}}
@media print{body{background:#fff;color:#000}.card,.stat{background:#fff;border-color:#999}button,.chips,.row .btn{display:none}}
"""

PAGE_TMPL = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>%%TITLE%%</title>
<meta name="description" content="%%DESC%%" />
%%SEO%%
<style>%%CSS%%</style>
</head>
<body>
%%NAV%%
<main class="wrap">
<h1>%%H1%%</h1>
<p class="lead">%%LEAD%%</p>
%%BODY%%
%%PICKS%%
<footer>
Estimates and guidance only &mdash; always confirm against your rig's manuals, placards, and component ratings.
<p class="rv-amz">%%DISCLOSURE%% %%GENERAL%% See the <a href="%%HOME%%">home page</a> for details.</p>
</footer>
</main>
<script>
%%JS%%
</script>
</body>
</html>
"""

JS_COMMON = r"""
const $ = (id) => document.getElementById(id);
const num = (id) => { const v = parseFloat($(id).value); return Number.isFinite(v) ? v : 0; };
const fmt = (n, d = 0) => Number.isFinite(n) ? n.toLocaleString(undefined, {maximumFractionDigits: d, minimumFractionDigits: d}) : "-";
function setMsg(id, cls, text) { const e = $(id); e.className = "msg " + cls; e.textContent = text; }
"""


def render_page(slug: str, title: str, desc: str, h1: str, lead: str, body: str, js: str, extra_css: str = "") -> str:
    html = PAGE_TMPL
    for key, val in (
        ("%%TITLE%%", title), ("%%DESC%%", html_escape(desc, quote=True)), ("%%H1%%", h1), ("%%LEAD%%", lead),
        ("%%SEO%%", seo_meta(slug, title, desc, with_description=False)),
        ("%%CSS%%", PAGE_CSS + extra_css + NAV_CSS + AMZ_CSS), ("%%NAV%%", nav_html("../", slug)), ("%%HOME%%", "../"),
        ("%%PICKS%%", picks_html(slug.rstrip("/"))), ("%%DISCLOSURE%%", AMAZON_DISCLOSURE), ("%%GENERAL%%", GENERAL_DISCLOSURE),
    ):
        html = html.replace(key, val)
    html = html.replace("%%BODY%%", body).replace("%%JS%%", JS_COMMON + js)
    return html


# ---------------------------- Tires ----------------------------
TIRES_BODY = r"""
<section class="card">
<h2>Tire load check</h2>
<div class="grid">
<div><label for="axle">Loaded axle weight (lb, from a scale)</label><input id="axle" type="number" min="0" value="3500"></div>
<div><label for="count">Tires on this axle</label><select id="count"><option value="2">2 (single)</option><option value="4">4 (duals)</option></select></div>
<div><label for="rating">Tire max load rating (lb each, sidewall)</label><input id="rating" type="number" min="0" value="2150"></div>
<div><label for="imb">Left/right imbalance allowance (%)</label><input id="imb" type="number" min="0" value="5"></div>
<div><label for="maxpsi">Max cold PSI (sidewall)</label><input id="maxpsi" type="number" min="0" value="80"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Load per tire</div><div class="v" id="perTire">-</div></div>
<div class="stat"><div class="k">% of tire rating</div><div class="v" id="pct">-</div></div>
<div class="stat"><div class="k">Capacity margin</div><div class="v" id="margin">-</div></div>
</div>
<div class="bar"><div id="bar"></div></div>
<div class="msg" id="loadMsg"></div>
<p class="note">Rule of thumb: keep load at or below about 90% of the rating. Pressure: ST trailer tires are commonly run at the sidewall max cold PSI; for other tires use the manufacturer's load/inflation table for the measured load.</p>
</section>

<section class="card">
<h2>Tire age (DOT date code)</h2>
<div class="grid">
<div><label for="dot">Last 4 digits of DOT code (WWYY)</label><input id="dot" type="text" inputmode="numeric" maxlength="4" value="2321"></div>
</div>
<div class="msg" id="dotMsg"></div>
<p class="note">Many RV and tire makers advise inspecting tires at 5 years and replacing by about 10 years regardless of tread; follow your tire maker's guidance.</p>
</section>

<section class="card">
<h2>Pressure vs. temperature</h2>
<div class="grid">
<div><label for="psi">Cold pressure you set (PSI)</label><input id="psi" type="number" value="65"></div>
<div><label for="t1">Temperature when set (&deg;F)</label><input id="t1" type="number" value="70"></div>
<div><label for="t2">Expected ambient (&deg;F)</label><input id="t2" type="number" value="40"></div>
</div>
<div class="msg" id="tempMsg"></div>
<p class="note">Approximation: about 1 PSI per 10&deg;F change. Always set pressure cold (not driven for 3+ hours) and never exceed the sidewall max.</p>
</section>
"""

TIRES_JS = r"""
function loadCheck() {
  const axle = num("axle"), n = num("count"), rating = num("rating");
  const per = n ? axle / n * (1 + num("imb") / 100) : 0;
  const pct = rating ? per / rating * 100 : 0;
  $("perTire").textContent = fmt(per) + " lb";
  $("pct").textContent = fmt(pct, 1) + "%";
  $("margin").textContent = fmt(rating - per) + " lb";
  $("bar").style.width = Math.min(pct, 100) + "%";
  $("bar").style.background = pct > 100 ? "var(--bad)" : pct > 90 ? "var(--warn)" : "var(--ok)";
  if (!rating || !axle) return setMsg("loadMsg", "", "Enter axle weight and tire rating.");
  if (pct > 100) setMsg("loadMsg", "bad", "Overloaded: load exceeds the tire rating. Use higher-rated tires or reduce weight.");
  else if (pct > 90) setMsg("loadMsg", "warn", "Marginal: under 10% margin. Consider a higher load range.");
  else setMsg("loadMsg", "ok", "Within the suggested margin. Inflate per the tire maker's table for this load (not above sidewall max " + fmt(num("maxpsi")) + " PSI).");
}
function dotCheck() {
  const s = $("dot").value.trim();
  if (!/^\d{4}$/.test(s)) return setMsg("dotMsg", "", "Enter 4 digits, e.g. 2321 = week 23 of 2021.");
  const wk = parseInt(s.slice(0, 2), 10), yr = 2000 + parseInt(s.slice(2), 10);
  if (wk < 1 || wk > 53) return setMsg("dotMsg", "bad", "Week must be 01-53.");
  const made = new Date(Date.UTC(yr, 0, 1 + (wk - 1) * 7));
  const age = (Date.now() - made.getTime()) / (365.25 * 86400000);
  const cls = age >= 10 ? "bad" : age >= 5 ? "warn" : "ok";
  const tip = age >= 10 ? "Replace." : age >= 5 ? "Inspect closely (sidewall cracking, tread)." : "Age looks fine.";
  setMsg("dotMsg", cls, "Made about week " + wk + " of " + yr + " (" + fmt(Math.max(age, 0), 1) + " years old). " + tip);
}
function tempCheck() {
  const d = (num("t2") - num("t1")) / 10;
  setMsg("tempMsg", "", "Expect roughly " + fmt(num("psi") + d, 1) + " PSI at " + fmt(num("t2")) + "\u00b0F (" + (d >= 0 ? "+" : "") + fmt(d, 1) + " PSI).");
}
["axle", "count", "rating", "imb", "maxpsi"].forEach((i) => $(i).addEventListener("input", loadCheck));
$("dot").addEventListener("input", dotCheck);
["psi", "t1", "t2"].forEach((i) => $(i).addEventListener("input", tempCheck));
loadCheck(); dotCheck(); tempCheck();
"""

# ---------------------------- Electrical ----------------------------
ELEC_BODY = r"""
<section class="card">
<h2>30A / 50A shore power load</h2>
<div class="grid">
<div><label for="svc">Service</label><select id="svc"><option value="30">30 amp (120 V, 3,600 W)</option><option value="50">50 amp (2 &times; 120 V legs, up to 12,000 W)</option></select></div>
</div>
<table style="margin-top:1rem">
<thead><tr><th>Appliance</th><th>Watts</th><th>Qty running</th><th class="legcol">Leg</th></tr></thead>
<tbody id="rows"></tbody>
</table>
<div class="results">
<div class="stat"><div class="k">Total load</div><div class="v" id="totW">-</div></div>
<div class="stat"><div class="k" id="l1k">Amps</div><div class="v" id="l1">-</div></div>
<div class="stat"><div class="k" id="l2k">Limit (80% continuous)</div><div class="v" id="l2">-</div></div>
</div>
<div class="bar"><div id="bar"></div></div>
<div class="msg" id="msg"></div>
<p class="note">Watts are typical placeholders &mdash; edit to match your nameplates. Amps = watts &divide; 120. Staying under ~80% of the breaker rating is the common continuous-load guideline. A 30A service has a single 120 V leg; a 50A service has two, and loads should be balanced between them. Starting surge of A/C compressors is not modeled.</p>
</section>
"""

ELEC_JS = r"""
const APPLIANCES = [
  ["Air conditioner #1 (13.5k BTU)", 1500, 0, 1], ["Air conditioner #2", 1500, 0, 2],
  ["Microwave", 1200, 0, 1], ["Electric water heater element", 1440, 0, 2],
  ["Space heater", 1500, 0, 2], ["Residential refrigerator", 300, 0, 1],
  ["Converter / battery charger", 600, 1, 1], ["Coffee maker", 900, 0, 1],
  ["Electric kettle", 1500, 0, 2], ["Hair dryer", 1500, 0, 1],
  ["Clothes dryer (120 V)", 1800, 0, 2], ["Induction cooktop", 1800, 0, 2],
  ["TV / electronics", 150, 1, 1], ["Lights & misc.", 200, 1, 1],
];
const tbody = $("rows");
APPLIANCES.forEach((a, i) => {
  const tr = document.createElement("tr");
  tr.innerHTML = '<td></td><td><input type="number" min="0" id="w' + i + '" value="' + a[1] + '"></td>' +
    '<td><input type="number" min="0" id="q' + i + '" value="' + a[2] + '"></td>' +
    '<td class="legcol"><select id="g' + i + '"><option value="1">L1</option><option value="2">L2</option></select></td>';
  tr.firstChild.textContent = a[0];
  tbody.appendChild(tr);
  tr.querySelector("#g" + i).value = String(a[3]);
});
function calc() {
  const svc = parseInt($("svc").value, 10);
  const legs = svc === 50 ? 2 : 1;
  document.querySelectorAll(".legcol").forEach((e) => { e.style.display = legs === 2 ? "" : "none"; });
  const leg = [0, 0, 0];
  APPLIANCES.forEach((a, i) => {
    const w = num("w" + i) * num("q" + i);
    leg[legs === 2 ? parseInt($("g" + i).value, 10) : 1] += w;
  });
  const total = leg[1] + leg[2];
  const limitA = svc * 0.8;
  $("totW").textContent = fmt(total) + " W";
  let worst;
  if (legs === 2) {
    $("l1k").textContent = "L1 / L2 amps";
    $("l1").textContent = fmt(leg[1] / 120, 1) + " / " + fmt(leg[2] / 120, 1) + " A";
    worst = Math.max(leg[1], leg[2]) / 120;
  } else {
    $("l1k").textContent = "Amps";
    $("l1").textContent = fmt(leg[1] / 120, 1) + " A";
    worst = leg[1] / 120;
  }
  $("l2").textContent = fmt(limitA, 0) + " A of " + svc + " A";
  const pct = worst / svc * 100;
  $("bar").style.width = Math.min(pct, 100) + "%";
  $("bar").style.background = worst > svc ? "var(--bad)" : worst > limitA ? "var(--warn)" : "var(--ok)";
  if (worst > svc) setMsg("msg", "bad", "Over the breaker rating on at least one leg (" + fmt(worst, 1) + " A). Turn something off.");
  else if (worst > limitA) setMsg("msg", "warn", "Above 80% (" + fmt(worst, 1) + " A of " + svc + " A). Expect nuisance trips; reduce load or balance legs.");
  else setMsg("msg", "ok", "OK: " + fmt(worst, 1) + " A on the busiest leg, " + fmt(limitA - worst, 1) + " A of headroom to 80%.");
}
document.addEventListener("input", calc);
calc();
"""

# ---------------------------- Power & Solar ----------------------------
POWER_BODY = r"""
<section class="card">
<h2>Daily energy use</h2>
<table>
<thead><tr><th>Load</th><th>Watts</th><th>Hours / day</th><th>Qty</th></tr></thead>
<tbody id="rows"></tbody>
</table>
</section>
<section class="card">
<h2>System assumptions</h2>
<div class="grid">
<div><label for="volts">Battery bank voltage</label><select id="volts"><option>12</option><option>24</option><option>48</option></select></div>
<div><label for="chem">Battery type (usable depth of discharge)</label><select id="chem"><option value="0.8">Lithium (LiFePO4) &ndash; 80%</option><option value="0.5">AGM / lead-acid &ndash; 50%</option></select></div>
<div><label for="days">Days of autonomy (no sun)</label><input id="days" type="number" min="1" value="2"></div>
<div><label for="sun">Peak sun hours / day</label><input id="sun" type="number" min="0.5" step="0.5" value="4"></div>
<div><label for="eff">System efficiency (derate)</label><input id="eff" type="number" min="0.3" max="1" step="0.05" value="0.75"></div>
<div><label for="acpk">Largest AC load via inverter (W)</label><input id="acpk" type="number" min="0" value="1000"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Daily use</div><div class="v" id="wh">-</div></div>
<div class="stat"><div class="k">Daily amp-hours</div><div class="v" id="ah">-</div></div>
<div class="stat"><div class="k">Battery bank (usable-adjusted)</div><div class="v" id="bank">-</div></div>
<div class="stat"><div class="k">Solar array to recover daily use</div><div class="v" id="solar">-</div></div>
<div class="stat"><div class="k">MPPT controller (min.)</div><div class="v" id="mppt">-</div></div>
<div class="stat"><div class="k">Inverter (min.)</div><div class="v" id="inv">-</div></div>
</div>
<p class="note">Formulas: battery Ah = daily Wh &divide; volts &divide; DoD &times; days; solar W = daily Wh &divide; (sun hours &times; efficiency); controller amps = array W &divide; battery volts &times; 1.25; inverter = largest AC load &times; 1.25. Use duty-cycle averages for compressor fridges. Size wiring and fusing per component manuals and local code.</p>
</section>
"""

POWER_JS = r"""
const LOADS = [
  ["LED lighting", 30, 5, 1], ["12 V compressor fridge (avg duty)", 60, 8, 1],
  ["Water pump", 60, 0.5, 1], ["Furnace blower", 70, 4, 1], ["Roof vent fan", 30, 8, 1],
  ["Phones / laptop charging", 60, 3, 1], ["TV", 60, 3, 1], ["Microwave (via inverter)", 1000, 0.2, 1],
  ["CPAP", 40, 8, 0],
];
LOADS.forEach((l, i) => {
  const tr = document.createElement("tr");
  tr.innerHTML = '<td></td><td><input type="number" min="0" id="w' + i + '" value="' + l[1] + '"></td>' +
    '<td><input type="number" min="0" step="0.1" id="h' + i + '" value="' + l[2] + '"></td>' +
    '<td><input type="number" min="0" id="q' + i + '" value="' + l[3] + '"></td>';
  tr.firstChild.textContent = l[0];
  $("rows").appendChild(tr);
});
function calc() {
  let wh = 0;
  LOADS.forEach((l, i) => { wh += num("w" + i) * num("h" + i) * num("q" + i); });
  const v = num("volts"), dod = num("chem"), days = num("days"), sun = num("sun"), eff = num("eff");
  const ah = v ? wh / v : 0;
  const arrayW = sun * eff ? wh / (sun * eff) : 0;
  $("wh").textContent = fmt(wh) + " Wh";
  $("ah").textContent = fmt(ah, 1) + " Ah @ " + v + " V";
  $("bank").textContent = fmt(dod ? ah * days / dod : 0) + " Ah";
  $("solar").textContent = fmt(arrayW) + " W";
  $("mppt").textContent = fmt(v ? arrayW / v * 1.25 : 0, 0) + " A";
  $("inv").textContent = fmt(num("acpk") * 1.25) + " W";
}
document.addEventListener("input", calc);
calc();
"""

# ---------------------------- Propane & Water ----------------------------
TANKS_BODY = r"""
<section class="card">
<h2>Propane duration</h2>
<table>
<thead><tr><th>Appliance</th><th>BTU / hr</th><th>Hours / day</th></tr></thead>
<tbody id="rows"></tbody>
</table>
<div class="grid" style="margin-top:1rem">
<div><label for="tsize">Tank size</label><select id="tsize"><option value="20">20 lb (about 4.7 gal)</option><option value="30">30 lb (about 7 gal)</option><option value="40">40 lb (about 9.4 gal)</option></select></div>
<div><label for="tcount">Number of tanks</label><input id="tcount" type="number" min="1" value="2"></div>
<div><label for="tfill">Fill level when starting (%)</label><input id="tfill" type="number" min="0" max="80" value="80"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Propane use</div><div class="v" id="lbsDay">-</div></div>
<div class="stat"><div class="k">Usable propane</div><div class="v" id="lbsTotal">-</div></div>
<div class="stat"><div class="k">Estimated days</div><div class="v" id="pdays">-</div></div>
</div>
<p class="note">Uses ~21,500 BTU per pound of propane. Tanks are filled to a maximum of 80% (the "tank size" is the nominal pounds of propane at that fill). Furnace and heater run-time swings widely with weather; log your own hours for better numbers.</p>
</section>

<section class="card">
<h2>Water</h2>
<div class="grid">
<div><label for="ppl">People</label><input id="ppl" type="number" min="1" value="2"></div>
<div><label for="gpd">Gallons per person per day</label><input id="gpd" type="number" min="0.5" step="0.5" value="6"></div>
<div><label for="fresh">Fresh tank (gal)</label><input id="fresh" type="number" min="0" value="40"></div>
<div><label for="gray">Gray tank (gal)</label><input id="gray" type="number" min="0" value="35"></div>
<div><label for="grayPct">Share of use that goes to gray (%)</label><input id="grayPct" type="number" min="10" max="100" value="85"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Fresh lasts</div><div class="v" id="fdays">-</div></div>
<div class="stat"><div class="k">Gray fills in</div><div class="v" id="gdays">-</div></div>
<div class="stat"><div class="k">Limiting tank</div><div class="v" id="limit">-</div></div>
</div>
<p class="note">Water-saver habits (navy showers, paper plates) can bring use to 3&ndash;5 gal/person/day. Black tank capacity is usually the first limit with more people; plan dump stops accordingly. Water weighs about 8.3 lb/gal &mdash; remember it when checking payload.</p>
</section>
"""

TANKS_JS = r"""
const APPS = [["Furnace", 20000, 4], ["Water heater", 10000, 1.5], ["Stove top (3 burners, avg)", 15000, 1], ["Oven", 9000, 0.5], ["Absorption refrigerator", 1500, 12]];
APPS.forEach((a, i) => {
  const tr = document.createElement("tr");
  tr.innerHTML = '<td></td><td><input type="number" min="0" id="b' + i + '" value="' + a[1] + '"></td>' +
    '<td><input type="number" min="0" step="0.1" id="h' + i + '" value="' + a[2] + '"></td>';
  tr.firstChild.textContent = a[0];
  $("rows").appendChild(tr);
});
function calc() {
  let btu = 0;
  APPS.forEach((a, i) => { btu += num("b" + i) * num("h" + i); });
  const lbsDay = btu / 21500;
  const usable = num("tsize") * num("tcount") * (num("tfill") / 80);
  $("lbsDay").textContent = fmt(lbsDay, 2) + " lb/day";
  $("lbsTotal").textContent = fmt(usable, 1) + " lb";
  $("pdays").textContent = lbsDay ? fmt(usable / lbsDay, 1) + " days" : "-";
  const use = num("ppl") * num("gpd");
  const fd = use ? num("fresh") / use : 0;
  const gd = use * num("grayPct") / 100 ? num("gray") / (use * num("grayPct") / 100) : 0;
  $("fdays").textContent = fmt(fd, 1) + " days";
  $("gdays").textContent = fmt(gd, 1) + " days";
  $("limit").textContent = fd <= gd ? "Fresh water" : "Gray tank";
}
document.addEventListener("input", calc);
calc();
"""

# ---------------------------- Maintenance ----------------------------
MAINT_LISTS = [
    ("pretrip", "Pre-trip (departure day)", [
        "Hitch coupled, latched, pinned; safety chains crossed; breakaway cable attached",
        "Trailer lights and brake lights checked (turn, brake, running, hazards)",
        "Brake controller gain set; test trailer brakes",
        "Tire pressures set cold; lug nuts torqued to spec; check tire condition",
        "Propane off while traveling (unless your fridge instructions say otherwise); tanks secured",
        "Fresh, gray, and black tanks as planned; drain valves closed and capped",
        "Awning in and secured; slides in; steps up; stabilizers/jacks fully retracted",
        "Roof vents/skylights closed; antenna lowered",
        "Cabinets, fridge, and loose items secured; TV and doors latched",
        "Shore power cord, water hose, and sewer hose stowed",
        "Mirrors adjusted; weight distribution/sway control set",
        "Walk-around: check for leaks, low hanging items, and wheel chocks removed",
    ]),
    ("spring", "Spring de-winterize", [
        "Inspect roof, sealants, and seams for cracks or gaps",
        "Check for rodent/pest damage; remove screens or blocks",
        "Reinstall or reconnect batteries; charge fully",
        "Bypass off: restore water heater to normal; reinstall filters",
        "Flush antifreeze from water lines; sanitize fresh tank and lines",
        "Check water heater, pump, and faucets for leaks",
        "Test propane system for leaks; test LP, smoke, and CO detectors",
        "Test furnace, A/C, fridge, stove, and all electrical outlets (GFCI)",
        "Inspect tires, brakes, and wheel bearings",
        "Lubricate slides, jacks, hinges, and locks per manufacturer",
    ]),
    ("winter", "Winterize (fall)", [
        "Drain fresh, gray, and black tanks; flush black tank",
        "Drain water heater (when cool and depressurized) and open low-point drains",
        "Bypass water heater, then blow out lines with a regulated low-pressure air source (stay within your RV's PSI limit)",
        "Add RV (propylene glycol) antifreeze to traps and drains; run through fixtures if using the pump method",
        "Remove or drain inline filters; consult appliance manuals for ice-maker/washer steps",
        "Disconnect batteries or put on a maintainer; store at full charge",
        "Remove food; prop open fridge/freezer; use moisture absorbers",
        "Clean and treat roof/awning; cover only with breathable material",
        "Inflate tires to proper pressure; use blocks/covers to protect from sun",
        "Seal openings against rodents (vents, wiring, plumbing penetrations)",
        "Fill and stabilize fuel (motorhome/generator); change generator oil if due",
        "Close propane valves; remove tanks or store properly",
    ]),
    ("annual", "Annual / periodic", [
        "Repack or service wheel bearings and inspect brakes (per manufacturer interval)",
        "Inspect water heater anode rod (if equipped) and flush tank",
        "Inspect roof and reseal as needed (use sealant compatible with your roof)",
        "Check fire extinguisher charge and expiration; replace detectors per date",
        "Inspect LP hoses/regulator and test for leaks with soapy water or manometer",
        "Check trailer frame, tongue, and hitch hardware for cracks or wear",
        "Grease hitch ball/coupler, jacks, and slide mechanisms per manual",
        "Check tire date codes and replace aged tires",
        "Clean A/C filters and condenser; inspect furnace vent and exhaust",
        "Test generator under load; change oil and filters per hours",
        "Inspect awning fabric and arms; lubricate per manual",
        "Check batteries: terminals, water (flooded), and charge state",
    ]),
]

MAINT_BODY = r"""
<div class="row" style="margin-bottom:1rem">
<button type="button" onclick="window.print()">Print checklists</button>
<span class="note" style="margin:0">Progress is saved in this browser only (localStorage). Nothing is sent anywhere.</span>
</div>
<div id="lists"></div>
"""


def build_maintenance_js() -> str:
    return (
        "const LISTS = " + json.dumps(MAINT_LISTS) + ";\n"
        + r"""
const root = $("lists");
LISTS.forEach(([id, title, items]) => {
  const card = document.createElement("section"); card.className = "card";
  const h = document.createElement("h2"); h.textContent = title; card.appendChild(h);
  const bar = document.createElement("div"); bar.className = "bar"; const fill = document.createElement("div"); bar.appendChild(fill);
  const prog = document.createElement("p"); prog.className = "note";
  const ul = document.createElement("ul"); ul.className = "checklist";
  const boxes = [];
  const key = (i) => "rvtoolkit.maint." + id + "." + i;
  const update = () => {
    const done = boxes.filter((b) => b.checked).length;
    fill.style.width = (done / boxes.length * 100) + "%";
    prog.textContent = done + " of " + boxes.length + " done";
  };
  items.forEach((text, i) => {
    const li = document.createElement("li"); const lab = document.createElement("label");
    const cb = document.createElement("input"); cb.type = "checkbox";
    try { cb.checked = localStorage.getItem(key(i)) === "1"; } catch (e) {}
    cb.addEventListener("change", () => { try { localStorage.setItem(key(i), cb.checked ? "1" : "0"); } catch (e) {} update(); });
    const span = document.createElement("span"); span.textContent = text;
    lab.append(cb, span); li.appendChild(lab); ul.appendChild(li); boxes.push(cb);
  });
  const reset = document.createElement("button"); reset.type = "button"; reset.className = "secondary"; reset.textContent = "Reset this list";
  reset.addEventListener("click", () => { boxes.forEach((b, i) => { b.checked = false; try { localStorage.removeItem(key(i)); } catch (e) {} }); update(); });
  card.append(bar, prog, ul, reset); root.appendChild(card); update();
});
"""
    )


# ---------------------------- Towing ----------------------------
TOWING_BODY = r"""
<section class="card">
<h2>Tow vehicle &amp; trailer check</h2>
<div class="grid">
<div><label for="trate">Tow rating (lb)</label><input id="trate" type="number" min="0" value="7500"></div>
<div><label for="gcwr">GCWR (lb)</label><input id="gcwr" type="number" min="0" value="14000"></div>
<div><label for="veh">Tow vehicle weight, ready to go (lb)</label><input id="veh" type="number" min="0" value="5600"></div>
<div><label for="pay">Payload capacity (lb, door placard)</label><input id="pay" type="number" min="0" value="1600"></div>
<div><label for="cargo">Passengers + cargo in vehicle (lb)</label><input id="cargo" type="number" min="0" value="500"></div>
<div><label for="trl">Loaded trailer weight (lb)</label><input id="trl" type="number" min="0" value="6200"></div>
<div><label for="tw">Tongue / pin weight (lb)</label><input id="tw" type="number" min="0" value="780"></div>
<div><label for="ttype">Trailer type</label><select id="ttype"><option value="conv">Conventional (bumper pull)</option><option value="fifth">Fifth wheel / gooseneck</option></select></div>
</div>
<div id="checks"></div>
<p class="note">Guidelines used: trailer under ~80% of tow rating; vehicle + cargo + trailer under GCWR; tongue weight 10&ndash;15% of trailer (conventional) or 15&ndash;25% pin weight (fifth wheel); tongue weight must fit within remaining payload. Weigh at a CAT scale for real numbers.</p>
</section>

<section class="card">
<h2>Hitch classes (typical ratings)</h2>
<table>
<thead><tr><th>Class</th><th>Max trailer weight</th><th>Max tongue weight</th></tr></thead>
<tbody>
<tr><td>I</td><td>~2,000 lb</td><td>~200 lb</td></tr>
<tr><td>II</td><td>~3,500 lb</td><td>~350 lb</td></tr>
<tr><td>III</td><td>~5,000 lb (up to ~8,000 lb weight-distributing)</td><td>~500 lb (up to ~800 lb WD)</td></tr>
<tr><td>IV</td><td>~10,000 lb (up to ~12,000 lb WD)</td><td>~1,000 lb (up to ~1,200 lb WD)</td></tr>
<tr><td>V</td><td>12,000+ lb</td><td>1,200+ lb</td></tr>
</tbody></table>
<p class="note">Ratings vary by manufacturer and vehicle. The effective limit is the lowest-rated component: receiver, ball, ball mount, coupler, or the vehicle itself.</p>
</section>

<section class="card">
<h2>Towing tips</h2>
<ul style="padding-left:1.2rem">
<li>Use a weight-distributing hitch with sway control when the trailer is heavy relative to the vehicle or the manufacturer requires it.</li>
<li>Level the loaded trailer (nose slightly low is fine, nose high is not) and keep heavy items low and forward of the axle.</li>
<li>Install a brake controller and test it at low speed before every trip.</li>
<li>Leave extra following distance; use tow/haul mode and a lower gear on grades.</li>
<li>Check tire pressures cold and torque lug nuts after the first 50 miles on newly mounted wheels.</li>
</ul>
</section>
"""

TOWING_JS = r"""
function row(label, cls, text) {
  const d = document.createElement("div"); d.className = "msg " + cls;
  d.textContent = label + ": " + text; return d;
}
function calc() {
  const trl = num("trl"), tw = num("tw"), out = $("checks");
  out.replaceChildren();
  const trate = num("trate");
  const pct = trate ? trl / trate * 100 : 0;
  out.append(row("Trailer vs. tow rating", pct > 100 ? "bad" : pct > 80 ? "warn" : "ok", fmt(trl) + " lb is " + fmt(pct) + "% of " + fmt(trate) + " lb"));
  const comb = num("veh") + num("cargo") + trl;
  out.append(row("Combined weight vs. GCWR", comb > num("gcwr") ? "bad" : comb > num("gcwr") * 0.95 ? "warn" : "ok", fmt(comb) + " lb of " + fmt(num("gcwr")) + " lb"));
  const twPct = trl ? tw / trl * 100 : 0;
  const lo = $("ttype").value === "conv" ? 10 : 15, hi = $("ttype").value === "conv" ? 15 : 25;
  out.append(row("Tongue / pin weight", twPct < lo || twPct > hi ? "warn" : "ok", fmt(twPct, 1) + "% of trailer (target " + lo + "-" + hi + "%)"));
  const left = num("pay") - num("cargo") - tw;
  out.append(row("Payload remaining after tongue weight", left < 0 ? "bad" : left < 100 ? "warn" : "ok", fmt(left) + " lb"));
}
document.addEventListener("input", calc);
calc();
"""

# ---------------------------- Trip cost ----------------------------
TRIP_BODY = r"""
<section class="card">
<h2>Trip &amp; fuel cost</h2>
<div class="grid">
<div><label for="dist">One-way distance (miles)</label><input id="dist" type="number" min="0" value="600"></div>
<div><label for="rt">Round trip?</label><select id="rt"><option value="2">Yes</option><option value="1">No (one way)</option></select></div>
<div><label for="mpg">Towing MPG</label><input id="mpg" type="number" min="1" step="0.1" value="10"></div>
<div><label for="price">Fuel price ($/gal)</label><input id="price" type="number" min="0" step="0.01" value="3.60"></div>
<div><label for="mph">Average speed (mph)</label><input id="mph" type="number" min="10" value="55"></div>
<div><label for="stops">Stop time per day (hours)</label><input id="stops" type="number" min="0" step="0.5" value="1.5"></div>
<div><label for="nights">Nights at campsite</label><input id="nights" type="number" min="0" value="5"></div>
<div><label for="rate">Campsite per night ($)</label><input id="rate" type="number" min="0" value="45"></div>
<div><label for="other">Other costs: tolls, propane, food ($)</label><input id="other" type="number" min="0" value="150"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Fuel</div><div class="v" id="fuel">-</div></div>
<div class="stat"><div class="k">Camping</div><div class="v" id="camp">-</div></div>
<div class="stat"><div class="k">Total</div><div class="v" id="total">-</div></div>
<div class="stat"><div class="k">Cost per mile</div><div class="v" id="cpm">-</div></div>
<div class="stat"><div class="k">Driving time</div><div class="v" id="time">-</div></div>
</div>
<p class="note">Towing MPG is typically 30&ndash;50% lower than unloaded; use your own tank-to-tank numbers if available.</p>
</section>
"""

TRIP_JS = r"""
function calc() {
  const miles = num("dist") * num("rt");
  const gallons = num("mpg") ? miles / num("mpg") : 0;
  const fuel = gallons * num("price"), camp = num("nights") * num("rate");
  const total = fuel + camp + num("other");
  $("fuel").textContent = "$" + fmt(fuel, 2) + " (" + fmt(gallons, 1) + " gal)";
  $("camp").textContent = "$" + fmt(camp, 2);
  $("total").textContent = "$" + fmt(total, 2);
  $("cpm").textContent = miles ? "$" + fmt(total / miles, 2) : "-";
  const hrs = num("mph") ? num("dist") / num("mph") : 0;
  $("time").textContent = fmt(hrs, 1) + " h one way (+ stops)";
}
document.addEventListener("input", calc);
calc();
"""

# ---------------------------- Owner's manuals ----------------------------
# (category, name, official page, search domain, verified). "verified" means the URL
# answered HTTP 200 on LINKS_CHECKED_ON; False means the site blocked or did not answer
# an automated check (typically 403/429/401) so the link could not be confirmed.
MANUAL_DIRECTORY = [
    ("RV & Trailers", "Airstream", "https://www.airstream.com/owners/", "airstream.com", True),
    ("RV & Trailers", "Jayco", "https://www.jayco.com/owners/", "jayco.com", True),
    ("RV & Trailers", "Keystone RV", "https://www.keystonerv.com/", "keystonerv.com", True),
    ("RV & Trailers", "Forest River", "https://forestriverinc.com/owners", "forestriverinc.com", False),
    ("RV & Trailers", "Grand Design", "https://www.granddesignrv.com/owners", "granddesignrv.com", True),
    ("RV & Trailers", "Winnebago", "https://www.winnebago.com/owners", "winnebago.com", True),
    ("RV & Trailers", "Thor Motor Coach", "https://www.thormotorcoach.com/owners", "thormotorcoach.com", True),
    ("RV & Trailers", "Heartland", "https://www.heartlandrvs.com/", "heartlandrvs.com", True),
    ("RV & Trailers", "Coachmen", "https://www.coachmenrv.com/owners", "coachmenrv.com", False),
    ("RV & Trailers", "Newmar", "https://www.newmarcorp.com/owners", "newmarcorp.com", True),
    ("RV & Trailers", "Tiffin Motorhomes", "https://www.tiffinmotorhomes.com/", "tiffinmotorhomes.com", True),
    ("RV & Trailers", "Lance Camper", "https://www.lancecamper.com/owners", "lancecamper.com", True),
    ("RV & Trailers", "Alliance RV", "https://www.alliancerv.com/", "alliancerv.com", False),
    ("RV & Trailers", "Cruiser RV", "https://www.cruiserrv.com/owners", "cruiserrv.com", True),
    ("RV & Trailers", "Entegra Coach", "https://www.entegracoach.com/", "entegracoach.com", True),
    ("RV & Trailers", "Fleetwood RV", "https://www.fleetwoodrv.com/owners", "fleetwoodrv.com", True),
    ("RV & Trailers", "Palomino", "https://www.palominorv.com/owners", "palominorv.com", False),
    ("Appliances & HVAC", "Dometic (incl. Atwood water heaters)", "https://www.dometic.com/en-us/us/service-support", "dometic.com", True),
    ("Appliances & HVAC", "Suburban", "https://www.suburbanrv.com/", "suburbanrv.com", True),
    ("Appliances & HVAC", "Furrion", "https://www.furrion.com/", "furrion.com", True),
    ("Appliances & HVAC", "Norcold (Thetford)", "https://www.norcold.com/", "thetford.com", True),
    ("Appliances & HVAC", "Truma", "https://www.truma.com/us/en", "truma.com", False),
    ("Appliances & HVAC", "Airxcel / Coleman-Mach", "https://www.airxcel.com/", "airxcel.com", True),
    ("Appliances & HVAC", "MaxxAir / Fantastic Fan", "https://www.maxxair.com/", "maxxair.com", True),
    ("Water & Plumbing", "Thetford", "https://www.thetford.com/", "thetford.com", True),
    ("Water & Plumbing", "Camco", "https://www.camco.net/", "camco.net", True),
    ("Water & Plumbing", "Shurflo (Pentair)", "https://www.pentair.com/en-us/flow/commercial-products/water-supply-pumps/rv-water-delivery-pumps.html", "pentair.com", True),
    ("Chassis, Slides & Leveling", "Lippert (LCI)", "https://www.lippert.com/", "lippert.com", True),
    ("Chassis, Slides & Leveling", "Freightliner Custom Chassis", "https://www.freightlinerchassis.com/", "freightlinerchassis.com", True),
    ("Chassis, Slides & Leveling", "Spartan RV Chassis", "https://spartaner.com/", "spartaner.com", True),
    ("Chassis, Slides & Leveling", "Ford (owner manuals)", "https://www.ford.com/support/owner-manuals/", "ford.com", False),
    ("Chassis, Slides & Leveling", "Ram / Mopar (owner manuals)", "https://www.mopar.com/en-us/my-vehicle/owners-manual.html", "mopar.com", False),
    ("Chassis, Slides & Leveling", "Chevrolet (manuals & guides)", "https://www.chevrolet.com/support/vehicle/manuals-guides", "chevrolet.com", True),
    ("Electrical, Solar & Generators", "Progressive Industries", "https://www.progressiveindustries.com/", "progressiveindustries.com", False),
    ("Electrical, Solar & Generators", "Victron Energy", "https://www.victronenergy.com/support-and-downloads/manuals", "victronenergy.com", True),
    ("Electrical, Solar & Generators", "Renogy", "https://www.renogy.com/", "renogy.com", True),
    ("Electrical, Solar & Generators", "Go Power!", "https://gpelectric.com/", "gpelectric.com", False),
    ("Electrical, Solar & Generators", "Honda Generators", "https://powerequipment.honda.com/generators", "powerequipment.honda.com", False),
    ("Electrical, Solar & Generators", "Cummins Onan", "https://www.cummins.com/generators", "cummins.com", False),
    ("Electrical, Solar & Generators", "Generac", "https://www.generac.com/service-support", "generac.com", True),
    ("Electrical, Solar & Generators", "Champion Power Equipment", "https://www.championpowerequipment.com/", "championpowerequipment.com", True),
    ("Hitches & Towing", "Equalizer Hitch", "https://www.equalizerhitch.com/", "equalizerhitch.com", True),
    ("Hitches & Towing", "Blue Ox", "https://www.blueox.com/", "blueox.com", True),
    ("Hitches & Towing", "Reese / Draw-Tite", "https://www.reesehitches.com/", "reesehitches.com", False),
    ("Hitches & Towing", "CURT", "https://www.curtmfg.com/", "curtmfg.com", True),
    ("Tires, TPMS & Antennas", "Goodyear", "https://www.goodyear.com/", "goodyear.com", False),
    ("Tires, TPMS & Antennas", "Carlisle Tire", "https://www.carlislects.com/", "carlislects.com", True),
    ("Tires, TPMS & Antennas", "TST TPMS", "https://www.tsttpms.com/", "tsttpms.com", True),
    ("Tires, TPMS & Antennas", "Winegard", "https://www.winegard.com/", "winegard.com", False),
]

MANUALS_BODY = r"""
<section class="card disclaimer">
<strong>Links only &mdash; no manuals are hosted here.</strong>
Owner's manuals are copyrighted by their manufacturers. This page links to each manufacturer's public website and builds search URLs; it does not copy, store, or redistribute any manual.
Pages move and models change: confirm the exact model and model year, and use the manufacturer's current document. This site is not affiliated with any brand listed.
Link status was checked automatically on <span id="checked"></span>. <span class="badge v">Link checked</span> responded normally; <span class="badge u">Unverified</span> could not be confirmed automatically (the site blocked or did not answer a bot request) &mdash; it is likely fine, but verify.
</section>

<section class="card">
<h2>Search for a manual</h2>
<div class="grid">
<div><label for="q-brand">Brand / component</label><input id="q-brand" type="text" placeholder="e.g. Dometic Penguin" autocomplete="off"></div>
<div><label for="q-model">Model / model year</label><input id="q-model" type="text" placeholder="e.g. 2019 Imagine 2400BH" autocomplete="off"></div>
<div><label for="q-site">Limit search to site</label><select id="q-site"><option value="">Any site</option></select></div>
<div><label for="q-doc">Document type</label><select id="q-doc">
<option value="owner's manual">Owner's manual</option><option value="installation manual">Installation manual</option>
<option value="wiring diagram">Wiring diagram</option><option value="parts list">Parts list</option><option value="">Any</option></select></div>
</div>
<div class="row" style="margin:.7rem 0">
<label style="display:flex;gap:.4rem;align-items:center;margin:0"><input id="q-pdf" type="checkbox"> PDFs only (filetype:pdf)</label>
</div>
<div class="msg" id="q-text"></div>
<div class="row" style="margin-top:.7rem">
<a class="btn" id="go-google" target="_blank" rel="noopener noreferrer">Search Google</a>
<a class="btn secondary" id="go-bing" target="_blank" rel="noopener noreferrer">Bing</a>
<a class="btn secondary" id="go-ddg" target="_blank" rel="noopener noreferrer">DuckDuckGo</a>
</div>
<p class="note">Tip: model numbers and year are usually on the data plate/sticker on the unit (RV exterior near the entry door, inside a cabinet, or on the appliance itself).</p>
</section>

<section>
<h2>Manufacturer directory</h2>
<input id="filter" type="search" placeholder="Filter by brand or category..." aria-label="Filter directory" autocomplete="off">
<div class="chips" id="chips" role="group" aria-label="Category"></div>
<div class="dir" id="dir"></div>
<p class="note" id="empty" hidden>No matches. Use the search box above to build a manual search instead.</p>
</section>
"""


def build_manuals_js() -> str:
    data = [
        {"c": c, "n": n, "u": u, "d": d, "v": v} for c, n, u, d, v in MANUAL_DIRECTORY
    ]
    return (
        "const DIR = " + json.dumps(data) + ";\n"
        + 'const CHECKED = "' + LINKS_CHECKED_ON + '";\n'
        + r"""
$("checked").textContent = CHECKED;
const enc = encodeURIComponent;
function siteQuery(d, extra) { return "site:" + d + " " + (extra || "(\"owner's manual\" OR \"owners manual\" OR \"installation manual\")"); }
const engines = {
  google: (q) => "https://www.google.com/search?q=" + enc(q),
  bing: (q) => "https://www.bing.com/search?q=" + enc(q),
  ddg: (q) => "https://duckduckgo.com/?q=" + enc(q),
};

// search builder
const siteSel = $("q-site");
[...new Set(DIR.map((e) => e.d))].sort().forEach((d) => {
  const o = document.createElement("option"); o.value = d; o.textContent = d; siteSel.appendChild(o);
});
function buildQuery() {
  const parts = [];
  if (siteSel.value) parts.push("site:" + siteSel.value);
  const doc = $("q-doc").value; if (doc) parts.push('"' + doc + '"');
  const brand = $("q-brand").value.trim(), model = $("q-model").value.trim();
  if (brand) parts.push(brand);
  if (model) parts.push(model);
  if ($("q-pdf").checked) parts.push("filetype:pdf");
  const q = parts.join(" ");
  $("q-text").textContent = q ? "Query: " + q : "Enter a brand or model to build a search.";
  $("go-google").href = engines.google(q); $("go-bing").href = engines.bing(q); $("go-ddg").href = engines.ddg(q);
}
["q-brand", "q-model", "q-site", "q-doc", "q-pdf"].forEach((i) => { $(i).addEventListener("input", buildQuery); $(i).addEventListener("change", buildQuery); });
buildQuery();

// directory
let cat = "All";
const cats = ["All", ...new Set(DIR.map((e) => e.c))];
cats.forEach((c) => {
  const b = document.createElement("button"); b.type = "button"; b.className = "chip" + (c === cat ? " active" : ""); b.textContent = c;
  b.addEventListener("click", () => { cat = c; [...$("chips").children].forEach((x) => x.classList.toggle("active", x === b)); render(); });
  $("chips").appendChild(b);
});
function link(text, href, cls) {
  const a = document.createElement("a"); a.textContent = text; a.href = href; a.target = "_blank"; a.rel = "noopener noreferrer"; if (cls) a.className = cls; return a;
}
function render() {
  const f = $("filter").value.trim().toLowerCase();
  const root = $("dir"); root.replaceChildren();
  const list = DIR.filter((e) => (cat === "All" || e.c === cat) && (!f || (e.n + " " + e.c + " " + e.d).toLowerCase().includes(f)));
  list.forEach((e) => {
    const card = document.createElement("article"); card.className = "card";
    const tag = document.createElement("div"); tag.className = "tag"; tag.textContent = e.c;
    const h = document.createElement("h3"); h.style.margin = "0"; h.textContent = e.n;
    const badge = document.createElement("span"); badge.className = "badge " + (e.v ? "v" : "u"); badge.textContent = e.v ? "Link checked" : "Unverified";
    const row = document.createElement("div"); row.className = "row";
    row.append(link("Official site / support", e.u, "btn"), link("Search manuals", engines.google(siteQuery(e.d)), "btn secondary"));
    card.append(tag, h, badge, row); root.appendChild(card);
  });
  $("empty").hidden = list.length > 0;
}
$("filter").addEventListener("input", render);
render();
"""
    )


EXTRA_PAGES = {
    "tires": ("Tire Load, Pressure & Age Checker - RV Toolkit",
              "Check RV tire load vs. rating, DOT date code age, and pressure vs. temperature.",
              "Tire Load, Pressure &amp; Age", "Check load per tire against the rating, decode the DOT age code, and estimate pressure changes with temperature.",
              TIRES_BODY, TIRES_JS),
    "electrical": ("30/50 Amp RV Electrical Load Calculator - RV Toolkit",
                   "Estimate RV shore power load on 30A or 50A service and see breaker headroom.",
                   "30A / 50A Electrical Load", "Add up what is running to see whether you are within your campground service and breaker limits.",
                   ELEC_BODY, ELEC_JS),
    "power": ("RV Battery & Solar Sizing Calculator - RV Toolkit",
              "Size an RV battery bank, solar array, charge controller, and inverter from daily energy use.",
              "Battery &amp; Solar Sizing", "Estimate your daily energy use and the battery bank, panels, controller, and inverter to cover it.",
              POWER_BODY, POWER_JS),
    "tanks": ("RV Propane & Water Duration Calculator - RV Toolkit",
              "Estimate how long propane and fresh/gray water will last while camping.",
              "Propane &amp; Water", "Estimate how many days your propane and water tanks will last.",
              TANKS_BODY, TANKS_JS),
    "maintenance": ("RV Maintenance Checklists - Pre-Trip, Seasonal, Winterizing - RV Toolkit",
                    "Printable RV pre-trip, spring, winterizing, and annual maintenance checklists saved in your browser.",
                    "Maintenance Checklists", "Pre-trip, spring de-winterizing, fall winterizing, and annual checklists. Check items off &mdash; progress stays in your browser.",
                    MAINT_BODY, None),
    "towing": ("RV Towing & Hitch Guide - RV Toolkit",
               "Check tow rating, GCWR, tongue weight and payload, plus a hitch class guide and towing tips.",
               "Towing &amp; Hitch Guide", "Check your tow vehicle and trailer against common safe-towing guidelines.",
               TOWING_BODY, TOWING_JS),
    "trip": ("RV Trip & Fuel Cost Calculator - RV Toolkit",
             "Estimate RV trip fuel, campsite, and total cost.",
             "Trip &amp; Fuel Cost", "Estimate fuel, campsite fees, and the total cost of a trip.",
             TRIP_BODY, TRIP_JS),
    "manuals": ("RV Owner's Manuals Directory - Links to Official Manufacturer Pages - RV Toolkit",
                "Searchable directory of links to official RV, appliance, and component manufacturer support pages, with a manual search builder.",
                "Owner's Manuals", "Find official owner's manuals for RVs, trailers, and major components. Links go to the manufacturers' own sites.",
                MANUALS_BODY, None),
}


def build_tools_body() -> str:
    names = dict(TOOL_PAGE_NAMES)
    out = []
    for group, tools in TOOL_GROUPS:
        cards = "".join(
            f'<a class="card toolcard" href="../{slug}/"><strong>{html_escape(name)}</strong><span>{html_escape(blurb)}</span></a>'
            for slug, name, blurb in tools
        )
        out.append(f'<h2 style="margin-top:1.5rem">{html_escape(group)}</h2><div class="dir">{cards}</div>')
    return "\n".join(out)


TOOL_PAGE_NAMES = [(s, n) for _g, ts in TOOL_GROUPS for s, n, _b in ts]

HUB_CSS = r"""
.toolcard{display:flex;flex-direction:column;gap:.3rem;text-decoration:none;color:var(--text)}
.toolcard:hover{border-color:var(--accent)}
.toolcard span{color:var(--muted);font-size:.88rem}
.gearitem{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:.7rem .8rem;display:flex;flex-direction:column;gap:.35rem}
.gearitem span{color:var(--muted);font-size:.84rem;flex:1}
.gearitem a{align-self:flex-start;background:var(--accent);color:#fff;border-radius:6px;padding:.35rem .7rem;font-size:.82rem;font-weight:600;text-decoration:none}
.gearsec h2{margin-top:1.5rem}
"""


def build_gear_body() -> str:
    chips = '<button type="button" class="chip active" data-cat="">All</button>' + "".join(
        f'<button type="button" class="chip" data-cat="{cid}">{html_escape(title)}</button>'
        for cid, title, _i, _items in rv_content_gear.CATEGORIES
    )
    secs = []
    for cid, title, intro, items in rv_content_gear.CATEGORIES:
        cards = []
        for ititle, note, asin, query in items:
            label = "View on Amazon" if asin else "Search on Amazon"
            cards.append(
                f'<div class="gearitem" data-t="{html_escape((ititle + " " + note).lower(), quote=True)}">'
                f"<strong>{html_escape(ititle)}</strong><span>{html_escape(note)}</span>"
                f'<a href="{html_escape(amazon_url(asin, query), quote=True)}" target="_blank" '
                f'rel="sponsored nofollow noopener">{label}</a></div>'
            )
        secs.append(
            f'<section class="gearsec" data-cat="{cid}" id="{cid}"><h2>{html_escape(title)}</h2>'
            f'<p class="note" style="margin-top:0">{html_escape(intro)}</p><div class="dir">{"".join(cards)}</div></section>'
        )
    total = sum(len(c[3]) for c in rv_content_gear.CATEGORIES)
    return (
        f'<section class="card disclaimer"><p><strong>Affiliate links.</strong> {AMAZON_DISCLOSURE} {GENERAL_DISCLOSURE} '
        "Products with a <em>View on Amazon</em> button link to a specific listing we checked; <em>Search on Amazon</em> opens a search "
        "for that type of product so you can compare current options. We show no prices or ratings; check price, reviews, and fitment "
        f"on Amazon before buying. {total} picks across {len(rv_content_gear.CATEGORIES)} categories.</p></section>"
        '<div class="card"><label for="gq">Search products</label><input id="gq" type="search" placeholder="e.g. regulator, solar, chocks">'
        f'<div class="chips" id="gchips">{chips}</div></div>'
        + "".join(secs) + '<p class="note" id="gnone" style="display:none">No matching products.</p>'
    )


GEAR_JS = r"""
let cat = "";
function apply() {
  const s = $("gq").value.trim().toLowerCase(); let shown = 0;
  document.querySelectorAll(".gearsec").forEach((sec) => {
    let n = 0;
    sec.querySelectorAll(".gearitem").forEach((it) => {
      const ok = (!cat || sec.dataset.cat === cat) && it.dataset.t.includes(s);
      it.style.display = ok ? "" : "none"; if (ok) n++;
    });
    sec.style.display = n ? "" : "none"; shown += n;
  });
  $("gnone").style.display = shown ? "none" : "";
}
$("gq").addEventListener("input", apply);
document.querySelectorAll("#gchips .chip").forEach((c) => c.addEventListener("click", () => {
  cat = c.dataset.cat;
  document.querySelectorAll("#gchips .chip").forEach((x) => x.classList.toggle("active", x === c));
  apply();
}));
"""

# slug -> (title, desc, h1, lead, body, js, extra_css)
EXTRA_PAGES.update({
    "tools": ("RV Tools & Calculators: Towing, Power, Propane, Tanks & Checklists - RV Toolkit",
              "All RV Toolkit calculators and checklists in one place: payload, towing, tires, electrical, solar, generators, propane, tanks, trip planning and more.",
              "RV Tools &amp; Calculators", "Free calculators and checklists for towing, power, water, propane, trip planning, and buying. Everything runs in your browser.",
              build_tools_body(), "", HUB_CSS),
    "gear": ("RV Gear Picks by Category: Power, Water, Towing, Leveling & More - RV Toolkit",
             "Browse RV gear by category: power, solar, water, sewer, leveling, towing, tires, kitchen, safety, camp furniture, tech, winterizing, and propane.",
             "RV Gear Picks", "Browse gear by category. Use the tools to size what you need, then compare current options on Amazon.",
             build_gear_body(), GEAR_JS, HUB_CSS),
})
for _slug, _p in {**rv_content_tools.PAGES, **rv_content_guides.PAGES}.items():
    EXTRA_PAGES[_slug] = (_p["title"], _p["desc"], _p["h1"], _p["lead"], _p["body"], _p["js"], _p.get("extra_css", ""))


def build_extra_pages() -> Dict[str, str]:
    pages: Dict[str, str] = {}
    for slug, (title, desc, h1, lead, body, js, *rest) in EXTRA_PAGES.items():
        if slug == "maintenance":
            js = build_maintenance_js()
        elif slug == "manuals":
            js = build_manuals_js()
        pages[f"{slug}/index.html"] = render_page(slug + "/", title, desc, h1, lead, body, js, rest[0] if rest else "")
    return pages


def scaffold_toolkit(target_dir: Path, force: bool = False) -> Dict[str, str]:
    """Write all toolkit files into target_dir."""
    files: Dict[str, str] = {
        "calculator/index.html": inject_nav(CALCULATOR_HTML.lstrip(), "../", "calculator/", "calculator"),
        "landing/index.html": inject_nav(LANDING_HTML.lstrip(), "", "", "landing"),
        "scripts/epn_links.py": EPN_LINKS_PY.lstrip(),
        "scripts/deal_bot.py": DEAL_BOT_PY.lstrip(),
        "watchlist.example.json": WATCHLIST_EXAMPLE_JSON.lstrip(),
    }
    files.update(build_extra_pages())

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


def assemble_site(build_dir: Path, site_dir: Path) -> None:
    """Copy built pages into a Pages-ready tree: landing at the root, tool pages in subfolders."""
    if site_dir.exists():
        shutil.rmtree(site_dir)
    site_dir.mkdir(parents=True)
    shutil.copy2(build_dir / "landing" / "index.html", site_dir / "index.html")
    for slug in ["calculator", *EXTRA_PAGES]:
        (site_dir / slug).mkdir()
        shutil.copy2(build_dir / slug / "index.html", site_dir / slug / "index.html")
    (site_dir / ".nojekyll").write_text("", encoding="utf-8")
    today = date.today().isoformat()
    urls = [SITE_URL] + [f"{SITE_URL}{slug}/" for slug in ["calculator", *EXTRA_PAGES]]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    sitemap.append("</urlset>")
    (site_dir / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (site_dir / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")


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
    parser.add_argument(
        "--site-dir",
        type=Path,
        default=None,
        help="Also assemble a deployable static site here (landing page at the root).",
    )
    args = parser.parse_args()

    results = scaffold_toolkit(args.out_dir, force=args.force)
    for rel_path, status in results.items():
        print(f"{rel_path}: {status}")

    if args.site_dir:
        assemble_site(args.out_dir, args.site_dir)
        print(f"site assembled in {args.site_dir}")


if __name__ == "__main__":
    main()
