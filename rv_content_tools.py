"""Calculator and checklist page content for the RV toolkit (consumed by build_toolkit.py).

Every page is a dict: title, desc, h1, lead, body, js. Bodies/JS rely on the helpers
($, num, fmt, setMsg) injected by build_toolkit.JS_COMMON.
"""
import json

# --------------------------------------------------------------------------- checklists


def checklist_js(storage_prefix, lists):
    """JS that renders [(id, title, [items])] as saved-in-browser checklists into #lists."""
    return (
        "(function(){\nconst LISTS = " + json.dumps(lists) + ";\nconst PFX = " + json.dumps(storage_prefix) + ";\n"
        + r"""
const root = $("lists");
LISTS.forEach(([id, title, items]) => {
  const card = document.createElement("section"); card.className = "card";
  const h = document.createElement("h2"); h.textContent = title; card.appendChild(h);
  const bar = document.createElement("div"); bar.className = "bar"; const fill = document.createElement("div"); bar.appendChild(fill);
  const prog = document.createElement("p"); prog.className = "note";
  const ul = document.createElement("ul"); ul.className = "checklist";
  const boxes = [];
  const key = (i) => PFX + id + "." + i;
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
})();
"""
    )


CHECKLIST_BODY_TOP = r"""
<div class="row" style="margin-bottom:1rem">
<button type="button" onclick="window.print()">Print checklists</button>
<span class="note" style="margin:0">Progress is saved in this browser only (localStorage). Nothing is sent anywhere.</span>
</div>
"""

# --------------------------------------------------------------------------- buying checklist

BUYING_LISTS = [
    ("paper", "Before you go: paperwork and research", [
        "Ask for the VIN and run a title/history check; confirm the title is clean (not salvage, rebuilt, or lien-encumbered)",
        "Search the VIN and model for open safety recalls (NHTSA) and read owner-forum complaints for that model year",
        "Ask for maintenance records, original manuals, and any warranty paperwork or extended-warranty transferability",
        "Check the GVWR, cargo carrying capacity (CCC) sticker, and compare to what you plan to carry and tow",
        "Confirm your tow vehicle can legally and safely tow it (see the Tow Vehicle Capacity Check)",
        "Get a quote for insurance and storage before committing",
    ]),
    ("outside", "Exterior, roof, and seals", [
        "Walk the roof (if rated) or use a ladder/drone: look for soft spots, cracks, lifted seams, and dried sealant",
        "Inspect every roof penetration, vent, skylight, A/C shroud, and antenna for failed sealant",
        "Look for delamination: bubbles, waves, or soft panels in fiberglass sidewalls, especially near windows and corners",
        "Check window and door seals, compartment doors, and the slide-out seals for gaps, cracks, or water staining",
        "Look under the unit for frame rust, bent crossmembers, sagging floors, or heavy undercoating hiding repairs",
        "Inspect the awning fabric and arms; extend and retract it fully",
        "Check the sealant lines and trim around the front cap and rear cap; these are common leak points",
    ]),
    ("chassis", "Frame, axles, tires, and brakes", [
        "Check tire DOT date codes: replace if older than about 5-7 years regardless of tread depth",
        "Look for uneven tire wear, which can indicate bent axles or alignment problems",
        "Inspect leaf springs, shackles, and equalizers for cracks, rust, or worn bushings",
        "Check brake pads/shoes, drums, and magnets if possible; ask when bearings were last serviced",
        "Inspect the hitch coupler, tongue jack, safety chain tabs, and breakaway switch",
        "Run the stabilizers/leveling jacks up and down; check for leaks or noise on hydraulic jacks",
        "Motorhome: check engine/transmission records, listen for noises, check fluids, and look for oil or coolant leaks",
    ]),
    ("water", "Water and plumbing", [
        "Smell inside with the doors closed: musty or mildew odors usually mean water intrusion",
        "Press floors near doors, toilets, tubs, and under windows; any softness is a red flag",
        "Look in cabinets and under sinks for water stains, rot, or fresh sealant covering damage",
        "Run the water pump and every faucet; check for steady pressure, leaks, and a pump that cycles when nothing is open",
        "Connect city water through a regulator and check for leaks at fittings and the water heater",
        "Flush the toilet, run the shower, and watch the drains; check for slow drains and tank sensor operation",
        "Operate the water heater on both propane and electric (if equipped)",
    ]),
    ("electrical", "Electrical and propane", [
        "Plug into shore power; check the converter/charger, outlets (use a tester), GFCI, and the breaker panel",
        "Test the batteries: age, terminal corrosion, resting voltage, and whether they hold a load",
        "Check 12V lights, fans, water pump, slide motors, jacks, and awning on battery power",
        "Inspect the propane system: tanks' manufacture/recertification dates, regulator, hoses, and a leak test of the connections",
        "Test the propane detector, smoke detector, and CO detector; check the fire extinguisher date",
        "Test the generator (if equipped) under load and note the hours",
        "Look for amateur wiring, extension-cord repairs, or scorched or melted connectors at the shore-power inlet",
    ]),
    ("appliances", "Appliances and interior", [
        "Run the air conditioner for 15-20 minutes; confirm it cools and the condensate drains",
        "Test the furnace through a full cycle; confirm it lights and shuts off normally",
        "Test the refrigerator on every available power mode (propane/AC/12V) and confirm it actually cools",
        "Test the stove, oven, and microwave",
        "Open and close every slide-out several times; watch for smooth, level movement and tight seals when closed",
        "Open every window, door, drawer, and cabinet; check latches and hinges",
        "Check the mattress, upholstery, and flooring for stains, sagging, or soft spots",
        "Confirm every item in the listing is present: TV, antenna, inverter, solar, hitch, and similar extras",
    ]),
    ("drive", "Test drive or tow", [
        "Hook up to your own tow vehicle if possible and check the trailer lights and brake operation",
        "Tow it on a variety of roads; note any sway, vibration, or pulling to one side",
        "Check the tongue weight and whether the trailer sits level while hitched",
        "Motorhome: check braking, steering, alignment, and temperature gauges on a longer drive",
        "Pay for an independent RV inspection (PDI or NRVIA-certified inspector) before closing, especially on used units",
    ]),
]

BUYING_BODY = CHECKLIST_BODY_TOP + r"""
<section class="card">
<h2>Red flags that are worth walking away over</h2>
<ul style="padding-left:1.2rem">
<li><strong>Soft floors or walls</strong> near seams, windows, or doors: water damage can mean structural repairs that cost more than the RV is worth.</li>
<li><strong>Fresh paint, caulk, or new trim in just one area</strong>: ask what was repaired and why.</li>
<li><strong>A seller who will not allow an inspection</strong> or who cannot produce the title.</li>
<li><strong>Frame cracks or bent axles</strong> on trailers; these are rarely worth fixing.</li>
<li><strong>Heavy mildew smell</strong> that air fresheners are trying to cover.</li>
</ul>
<p class="note">Used-RV prices vary widely. This list is general guidance, not a substitute for a professional inspection.</p>
</section>
<div id="lists"></div>
"""
BUYING_JS = checklist_js("rvtoolkit.buying.", BUYING_LISTS)

# --------------------------------------------------------------------------- packing / safety / travel lists

PACKING_LISTS = [
    ("kitchen", "Kitchen and food", [
        "Pots, pans, knives, cutting board, and a can/bottle opener",
        "Plates, bowls, cups, and utensils (campground or RV-safe unbreakable ware)",
        "Dish soap, sponge, towels, and a dish tub or drying rack",
        "Coffee maker or kettle; propane lighter or matches",
        "Cooler or food storage containers; trash bags",
        "Spices, oil, and a few shelf-stable staples",
        "Paper towels and aluminum foil/zip bags",
    ]),
    ("hookups", "Hookups and outside gear", [
        "Drinking-water-safe hose and a water pressure regulator",
        "Water filter and a short elbow or hose for tight spots",
        "Sewer hose, fittings, and gloves; a clear elbow helps to see flow",
        "Shore-power cord/adapters (30A to 50A, 15A to 30A), and a surge protector or EMS",
        "Leveling blocks, wheel chocks, and a level",
        "Outdoor mat, chairs, and a table",
        "Flashlight or headlamp with spare batteries",
    ]),
    ("tools", "Tools and spares", [
        "Basic toolkit: screwdrivers, pliers, adjustable wrench, and a socket set",
        "Torque wrench and the correct lug nut socket",
        "Multimeter, spare fuses, and electrical tape",
        "Duct tape, zip ties, and a small bungee assortment",
        "Tire pressure gauge, portable air compressor, and a jack suitable for your axle",
        "Spare tire, lug wrench, and a jack/blocks for the trailer",
        "RV-safe sealant and plumbing repair items (clamps, PTFE tape)",
    ]),
    ("bedbath", "Bedroom and bath", [
        "Sheets, pillows, blankets (nights can be cold)",
        "Towels and washcloths",
        "RV-safe toilet paper and holding-tank treatment",
        "Toiletries and any medications",
        "Small broom, dustpan, or hand vacuum",
    ]),
    ("docs", "Documents and money", [
        "Registration, insurance cards, and roadside-assistance membership information",
        "Campground reservations and confirmation numbers",
        "Driver's license, plus any passes you use (parks, Good Sam, and similar)",
        "Cash/coins for laundry, showers, or firewood at campgrounds",
        "Printed or offline maps and campground info (cell service may drop)",
    ]),
    ("family", "Kids, pets, and entertainment", [
        "Pet food, water bowls, leash, waste bags, and vaccination records",
        "Games, books, cards, and offline movies or shows",
        "Kids' bikes, helmets, and outdoor toys",
        "Sunscreen, bug spray, and hats",
        "Camp fire supplies where fires are allowed (check local fire restrictions first)",
    ]),
]

PACKING_BODY = CHECKLIST_BODY_TOP + '<div id="lists"></div>'
PACKING_JS = checklist_js("rvtoolkit.packing.", PACKING_LISTS)

SAFETY_LISTS = [
    ("firstaid", "First-aid kit", [
        "Adhesive bandages in several sizes, plus gauze pads and medical tape",
        "Antiseptic wipes and antibiotic ointment",
        "Elastic wrap, triangular bandage, and a sling",
        "Pain/fever relievers, antihistamines, and any personal prescriptions",
        "Tweezers (for splinters and ticks), scissors, and a thermometer",
        "Burn gel or dressings; instant cold packs",
        "Disposable gloves and a CPR face shield",
        "Insect-bite relief, and an EpiPen if anyone has known severe allergies",
        "A first-aid handbook or the number for poison control (1-800-222-1222 in the U.S.)",
    ]),
    ("roadside", "Roadside emergency kit", [
        "Reflective triangles or flares",
        "Jumper cables or a jump starter",
        "Tire sealant/inflator or portable compressor; tire gauge",
        "Spare tire, lug wrench, and a jack rated for the RV",
        "Flashlight, headlamp, and spare batteries",
        "Hi-vis vest, gloves, and a small tarp or kneeling pad",
        "Basic tools, tow strap, and duct tape",
        "Water, snacks, and a phone power bank",
    ]),
    ("camp", "Campsite safety checks", [
        "Check that the CO, smoke, and LP detectors work (test buttons); replace batteries yearly",
        "Fire extinguisher accessible near the door; know how to use it (PASS method)",
        "Know the exits: every sleeping area should have a way out, and the emergency window is not blocked",
        "Keep propane off while fueling and when parked in enclosed areas",
        "Never use a stove, oven, or grill to heat the RV; never run a generator near windows or vents",
        "Keep the awning and slides in during high winds and storms",
        "Walk the site for hazards: dead branches overhead (\"widow-makers\"), flooding areas, and dry grass near fires",
    ]),
    ("plan", "Emergency plan and documents", [
        "Share your itinerary with someone not on the trip",
        "Know the nearest hospital and urgent care to each campground",
        "Store a list of emergency contacts and medical info in the RV",
        "Have a weather-alert method (NOAA weather radio or an app) and a storm shelter plan",
        "Know your tow/roadside-assistance procedures and your RV's height/weight for any emergency rerouting",
        "Keep copies of insurance and vehicle documents separate from the originals",
        "Write down each member's allergies and medications",
    ]),
]

SAFETY_BODY = CHECKLIST_BODY_TOP + r"""
<section class="card disclaimer">
<h2>Important</h2>
<p>These lists are general guidance, not medical advice. In an emergency call 911 (or your local emergency number). Carbon monoxide and propane hazards are serious: never ignore an alarm; get everyone outside and ventilate.</p>
</section>
<div id="lists"></div>
"""
SAFETY_JS = checklist_js("rvtoolkit.safety.", SAFETY_LISTS)

TRAVEL_LISTS = [
    ("setup", "Arrival and campsite set-up", [
        "Walk the site before backing in: check height clearance, tight turns, and ground firmness",
        "Park and chock the wheels before unhitching; set the parking brake",
        "Level side to side first, then front to back; extend stabilizers last (stabilizers are not for lifting)",
        "Connect shore power with the breaker off, after checking the pedestal with an EMS or tester",
        "Connect fresh water through a regulator; check for leaks before turning on the pump",
        "Attach the sewer hose with a support, and keep the gray/black valves closed until you dump",
        "Extend the slides and awning (check overhead and underneath first)",
        "Turn on the fridge and water heater; confirm propane valves are open",
    ]),
    ("breakdown", "Departure and breakdown", [
        "Drain and flush the tanks if needed; close the valves and cap the sewer outlet",
        "Disconnect and stow the water hose, shore-power cord, and sewer hose",
        "Retract the slides, awning, steps, stabilizers, and leveling jacks",
        "Close the roof vents and skylights, and lock the cabinets and windows",
        "Hitch up: coupler latched, pinned, chains crossed, breakaway cable attached, and lights tested",
        "Check tire pressures and lug nuts; walk around for low-hanging items and wheel chocks",
        "Set the brake controller and check mirrors",
        "Turn off propane at the tank (if your fridge/appliance instructions allow); secure all loose items",
    ]),
]

TRAVEL_BODY = r"""
<section class="card">
<h2>Travel-day planner</h2>
<div class="grid">
<div><label for="miles">Total miles</label><input id="miles" type="number" min="0" value="450"></div>
<div><label for="mph">Average speed incl. traffic (mph)</label><input id="mph" type="number" min="10" value="55"></div>
<div><label for="maxh">Max driving hours per day</label><input id="maxh" type="number" min="1" step="0.5" value="6"></div>
<div><label for="brk">Rest break every (hours)</label><input id="brk" type="number" min="0.5" step="0.5" value="2"></div>
<div><label for="brkm">Break length (min)</label><input id="brkm" type="number" min="0" value="20"></div>
<div><label for="rng">Fuel range, loaded (miles)</label><input id="rng" type="number" min="50" value="250"></div>
<div><label for="fuelm">Fuel stop length (min)</label><input id="fuelm" type="number" min="0" value="25"></div>
<div><label for="dep">Departure time</label><input id="dep" type="time" value="08:00"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Driving time</div><div class="v" id="drive">-</div></div>
<div class="stat"><div class="k">Travel days</div><div class="v" id="days">-</div></div>
<div class="stat"><div class="k">Stops per day</div><div class="v" id="stops">-</div></div>
<div class="stat"><div class="k">Arrival (day 1)</div><div class="v" id="arr">-</div></div>
</div>
<div class="msg" id="tmsg"></div>
<p class="note">Fuel stops assume refueling at 80% of range. Towing speeds are lower than posted limits; plan conservatively and aim to arrive well before dark. Add time for hookup and set-up on arrival.</p>
</section>
""" + CHECKLIST_BODY_TOP + '<div id="lists"></div>'

TRAVEL_JS = r"""
function calc() {
  const miles = num("miles"), mph = Math.max(num("mph"), 1), maxh = Math.max(num("maxh"), 0.5);
  const brk = Math.max(num("brk"), 0.5), rng = Math.max(num("rng"), 1);
  const drive = miles / mph;
  const days = Math.max(1, Math.ceil(drive / maxh - 1e-9));
  const dayDrive = drive / days, dayMiles = miles / days;
  const fuelStops = Math.max(0, Math.ceil(dayMiles / (rng * 0.8)) - 1);
  const restStops = Math.floor(dayDrive / brk);
  const stops = Math.max(fuelStops, restStops);
  const stopMin = Math.max(num("brkm"), fuelStops > 0 ? num("fuelm") : 0);
  const dayTotal = dayDrive + stops * stopMin / 60;
  const parts = ($("dep").value || "08:00").split(":");
  const startMin = (parseInt(parts[0], 10) || 0) * 60 + (parseInt(parts[1], 10) || 0);
  const arrMin = Math.round(startMin + dayTotal * 60);
  const hh = Math.floor(arrMin / 60) % 24, mm = arrMin % 60;
  const h12 = ((hh + 11) % 12) + 1, ap = hh < 12 ? "AM" : "PM";
  $("drive").textContent = fmt(drive, 1) + " h";
  $("days").textContent = fmt(days);
  $("stops").textContent = fmt(stops);
  $("arr").textContent = h12 + ":" + String(mm).padStart(2, "0") + " " + ap + (arrMin >= 1440 ? " (+1 day)" : "");
  setMsg("tmsg", dayTotal > 9 ? "warn" : "ok", days > 1
    ? "Split into " + days + " days of about " + fmt(dayMiles) + " miles and " + fmt(dayDrive, 1) + " h of driving each."
    : "One travel day: about " + fmt(dayTotal, 1) + " h including stops.");
}
document.addEventListener("input", calc);
calc();
""" + checklist_js("rvtoolkit.travel.", TRAVEL_LISTS)

# --------------------------------------------------------------------------- boondocking budget

BOONDOCK_BODY = r"""
<section class="card">
<h2>Your rig and crew</h2>
<div class="grid">
<div><label for="ppl">People</label><input id="ppl" type="number" min="1" value="2"></div>
<div><label for="gpd">Water use per person per day, excluding toilet (gal)</label><input id="gpd" type="number" min="0" step="0.5" value="4"></div>
<div><label for="toil">Toilet water per person per day (gal)</label><input id="toil" type="number" min="0" step="0.25" value="1"></div>
<div><label for="fresh">Fresh tank (gal)</label><input id="fresh" type="number" min="0" value="40"></div>
<div><label for="gray">Gray tank (gal)</label><input id="gray" type="number" min="0" value="35"></div>
<div><label for="black">Black tank (gal)</label><input id="black" type="number" min="0" value="30"></div>
</div>
</section>
<section class="card">
<h2>Power</h2>
<div class="grid">
<div><label for="bat">Battery bank (Ah)</label><input id="bat" type="number" min="0" value="200"></div>
<div><label for="vlt">Battery voltage</label><select id="vlt"><option>12</option><option>24</option><option>48</option></select></div>
<div><label for="dod">Usable depth of discharge</label><select id="dod"><option value="0.8">Lithium &ndash; 80%</option><option value="0.5">AGM / lead-acid &ndash; 50%</option></select></div>
<div><label for="wh">Daily energy use (Wh) &mdash; see the Battery &amp; Solar page</label><input id="wh" type="number" min="0" value="1200"></div>
<div><label for="sol">Solar array (W)</label><input id="sol" type="number" min="0" value="400"></div>
<div><label for="sun">Peak sun hours</label><input id="sun" type="number" min="0" step="0.5" value="4"></div>
</div>
</section>
<section class="card">
<h2>How long can you stay?</h2>
<div class="results">
<div class="stat"><div class="k">Fresh water</div><div class="v" id="rfresh">-</div></div>
<div class="stat"><div class="k">Gray tank</div><div class="v" id="rgray">-</div></div>
<div class="stat"><div class="k">Black tank</div><div class="v" id="rblack">-</div></div>
<div class="stat"><div class="k">Battery</div><div class="v" id="rpower">-</div></div>
<div class="stat"><div class="k">Overall limit</div><div class="v" id="rall">-</div></div>
</div>
<div class="msg" id="bmsg"></div>
<p class="note">Gray water is assumed at about 90% of non-toilet use. Real-world numbers depend on habits: navy showers, paper plates, and a campground dump stop make a big difference. Solar harvest is assumed at 75% system efficiency. Hauling a portable water container or tank can extend the fresh-water limit.</p>
</section>
"""

BOONDOCK_JS = r"""
function days(v) { return Number.isFinite(v) ? v : Infinity; }
function show(id, d) { $(id).textContent = d === Infinity ? "No limit" : fmt(d, 1) + " days"; }
function calc() {
  const p = num("ppl");
  const useFresh = p * (num("gpd") + num("toil"));
  const useGray = p * num("gpd") * 0.9, useBlack = p * num("toil");
  const dF = useFresh > 0 ? num("fresh") / useFresh : Infinity;
  const dG = useGray > 0 ? num("gray") / useGray : Infinity;
  const dB = useBlack > 0 ? num("black") / useBlack : Infinity;
  const usable = num("bat") * num("vlt") * num("dod");
  const net = num("wh") - num("sol") * num("sun") * 0.75;
  const dP = net > 0 ? usable / net : Infinity;
  show("rfresh", dF); show("rgray", dG); show("rblack", dB); show("rpower", dP);
  const lim = [["fresh water", dF], ["the gray tank", dG], ["the black tank", dB], ["the battery", dP]].sort((a, b) => a[1] - b[1])[0];
  $("rall").textContent = lim[1] === Infinity ? "No limit" : fmt(lim[1], 1) + " days";
  setMsg("bmsg", lim[1] === Infinity || lim[1] >= 5 ? "ok" : "warn",
    lim[1] === Infinity ? "Nothing here limits your stay." : "You run out of " + lim[0] + " first, after about " + fmt(lim[1], 1) + " days.");
}
document.addEventListener("input", calc);
calc();
"""

# --------------------------------------------------------------------------- generator sizing

GEN_BODY = r"""
<section class="card">
<h2>What will you run at once?</h2>
<p class="note" style="margin-top:0">Typical values; check the nameplate on your appliances. Starting watts apply only for a moment when a motor or compressor starts.</p>
<table>
<thead><tr><th>Use</th><th>Appliance</th><th>Running W</th><th>Starting W</th></tr></thead>
<tbody id="grows"></tbody>
</table>
</section>
<section class="card">
<h2>Your conditions</h2>
<div class="grid">
<div><label for="alt">Elevation (ft)</label><input id="alt" type="number" min="0" value="0"></div>
<div><label for="svc">RV shore-power service</label><select id="svc"><option value="3600">30 amp (3,600 W)</option><option value="12000">50 amp (12,000 W)</option><option value="0">Not applicable</option></select></div>
</div>
<div class="results">
<div class="stat"><div class="k">Running load</div><div class="v" id="grun">-</div></div>
<div class="stat"><div class="k">Peak starting load</div><div class="v" id="gpeak">-</div></div>
<div class="stat"><div class="k">Generator continuous rating (min.)</div><div class="v" id="gcont">-</div></div>
<div class="stat"><div class="k">Generator surge rating (min.)</div><div class="v" id="gsurge">-</div></div>
</div>
<div class="msg" id="gmsg"></div>
<p class="note">Peak = running load + the largest extra starting power of any appliance (assuming one starts at a time). Minimum continuous = running load &times; 1.1, then adjusted for elevation (about 3.5% power loss per 1,000 ft above 1,000 ft for a typical gasoline engine; check your generator's manual). Inverter generators run quieter; many campgrounds restrict hours and noise.</p>
</section>
"""

GEN_JS = r"""
const APPS = [
  ["A/C 13,500 BTU", 1500, 3000], ["A/C 15,000 BTU", 1800, 3600], ["Microwave", 1000, 1000],
  ["Coffee maker", 900, 900], ["Electric kettle", 1500, 1500], ["Toaster", 900, 900],
  ["Residential fridge", 150, 450], ["Converter / battery charger", 600, 600],
  ["Water heater (electric element)", 1400, 1400], ["Space heater", 1500, 1500],
  ["TV and electronics", 200, 200], ["LED lighting", 50, 50], ["Hair dryer", 1500, 1500],
];
APPS.forEach((a, i) => {
  const tr = document.createElement("tr");
  tr.innerHTML = '<td><input type="checkbox" id="u' + i + '"' + (i === 0 || i === 7 || i === 10 || i === 11 ? " checked" : "") + '></td><td></td>' +
    '<td><input type="number" min="0" id="r' + i + '" value="' + a[1] + '"></td>' +
    '<td><input type="number" min="0" id="s' + i + '" value="' + a[2] + '"></td>';
  tr.children[1].textContent = a[0];
  $("grows").appendChild(tr);
});
function calc() {
  let run = 0, extra = 0;
  APPS.forEach((a, i) => {
    if (!$("u" + i).checked) return;
    const r = num("r" + i), s = num("s" + i);
    run += r; extra = Math.max(extra, Math.max(s - r, 0));
  });
  const derate = Math.min(0.5, 0.035 * Math.max(num("alt") - 1000, 0) / 1000);
  const cont = run * 1.1 / (1 - derate), surge = (run + extra) / (1 - derate);
  $("grun").textContent = fmt(run) + " W";
  $("gpeak").textContent = fmt(run + extra) + " W";
  $("gcont").textContent = fmt(cont) + " W";
  $("gsurge").textContent = fmt(surge) + " W";
  const svc = num("svc");
  if (svc && run > svc) setMsg("gmsg", "bad", "The selected items exceed the RV's shore-power limit of " + fmt(svc) + " W; turn something off or you may trip breakers.");
  else if (derate > 0) setMsg("gmsg", "warn", "At this elevation expect about " + fmt(derate * 100, 1) + "% less output; the ratings above include that adjustment.");
  else setMsg("gmsg", "ok", "Look for a generator whose continuous rating is at least " + fmt(cont) + " W and surge rating at least " + fmt(surge) + " W.");
}
document.addEventListener("input", calc);
document.addEventListener("change", calc);
calc();
"""

# --------------------------------------------------------------------------- fridge and propane runtime

FRIDGE_BODY = r"""
<section class="card">
<h2>Propane loads</h2>
<p class="note" style="margin-top:0">BTU/hr is the appliance's input rating (on its data plate). Hours per day is how long it actually burns, not how long it is switched on.</p>
<table>
<thead><tr><th>Appliance</th><th>BTU/hr</th><th>Burn hours / day</th></tr></thead>
<tbody id="prows"></tbody>
</table>
<div class="grid" style="margin-top:1rem">
<div><label for="ptanks">Number of tanks</label><input id="ptanks" type="number" min="1" value="2"></div>
<div><label for="plb">Propane per tank (lb)</label><input id="plb" type="number" min="1" value="20"></div>
<div><label for="pfull">How full are they? (%)</label><input id="pfull" type="number" min="0" max="100" value="80"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Propane per day</div><div class="v" id="plbd">-</div></div>
<div class="stat"><div class="k">Gallons per day</div><div class="v" id="pgd">-</div></div>
<div class="stat"><div class="k">Fridge alone, per day</div><div class="v" id="pfr">-</div></div>
<div class="stat"><div class="k">Propane on hand</div><div class="v" id="pon">-</div></div>
<div class="stat"><div class="k">Days remaining</div><div class="v" id="pdays">-</div></div>
</div>
<p class="note">Propane holds about 21,600 BTU per pound and weighs about 4.2 lb per gallon. A 20 lb tank holds about 4.7 gallons when filled to the safe 80% level. Absorption refrigerators typically burn for a fraction of the day depending on the ambient temperature; set the duty cycle accordingly. Cold weather multiplies furnace use.</p>
</section>
<section class="card">
<h2>Absorption fridge tips</h2>
<ul style="padding-left:1.2rem">
<li>Park level: an absorption fridge can be damaged by running while significantly out of level.</li>
<li>Pre-chill the fridge with shore power or for 12-24 hours before loading it with food.</li>
<li>Do not overpack. Airflow inside the fridge and at the rear cooling vents matters.</li>
<li>Shade the rear fridge vent area and keep the roof vent clear; consider a small battery fan to improve cooling in hot weather.</li>
<li>If you boondock for long periods, consider a 12V compressor fridge, and size the battery and solar to match (see the Battery &amp; Solar page).</li>
</ul>
</section>
"""

FRIDGE_JS = r"""
const BTU_LB = 21600, LB_GAL = 4.2;
const ROWS = [["Refrigerator (burn hours, not run hours)", 1000, 12], ["Furnace", 20000, 3], ["Water heater", 10000, 1], ["Stove / oven", 9000, 0.75]];
ROWS.forEach((r, i) => {
  const tr = document.createElement("tr");
  tr.innerHTML = '<td></td><td><input type="number" min="0" id="pb' + i + '" value="' + r[1] + '"></td>' +
    '<td><input type="number" min="0" step="0.25" id="ph' + i + '" value="' + r[2] + '"></td>';
  tr.firstChild.textContent = r[0];
  $("prows").appendChild(tr);
});
function calc() {
  const per = ROWS.map((r, i) => num("pb" + i) * num("ph" + i) / BTU_LB);
  const lbDay = per.reduce((a, b) => a + b, 0);
  const on = num("ptanks") * num("plb") * num("pfull") / 100;
  $("plbd").textContent = fmt(lbDay, 2) + " lb";
  $("pgd").textContent = fmt(lbDay / LB_GAL, 2) + " gal";
  $("pfr").textContent = fmt(per[0], 2) + " lb";
  $("pon").textContent = fmt(on, 1) + " lb";
  $("pdays").textContent = lbDay > 0 ? fmt(on / lbDay, 1) + " days" : "No limit";
}
document.addEventListener("input", calc);
calc();
"""

# --------------------------------------------------------------------------- holding tank planner

HOLD_BODY = r"""
<section class="card">
<h2>Daily habits</h2>
<div class="grid">
<div><label for="hp">People</label><input id="hp" type="number" min="1" value="2"></div>
<div><label for="hsh">Showers per person per day</label><input id="hsh" type="number" min="0" step="0.25" value="0.5"></div>
<div><label for="hsg">Gallons per shower</label><input id="hsg" type="number" min="0" step="0.5" value="5"></div>
<div><label for="hdish">Dishes and cooking (gal/day, total)</label><input id="hdish" type="number" min="0" step="0.5" value="3"></div>
<div><label for="hwash">Hand washing and teeth (gal/person/day)</label><input id="hwash" type="number" min="0" step="0.25" value="1"></div>
<div><label for="hflu">Toilet uses per person per day</label><input id="hflu" type="number" min="0" step="0.5" value="5"></div>
<div><label for="hfg">Gallons per flush</label><input id="hfg" type="number" min="0" step="0.25" value="0.5"></div>
</div>
</section>
<section class="card">
<h2>Tank sizes</h2>
<div class="grid">
<div><label for="hfresh">Fresh (gal)</label><input id="hfresh" type="number" min="0" value="40"></div>
<div><label for="hgray">Gray (gal)</label><input id="hgray" type="number" min="0" value="35"></div>
<div><label for="hblack">Black (gal)</label><input id="hblack" type="number" min="0" value="30"></div>
<div><label for="hdump">Dump at this % full</label><input id="hdump" type="number" min="10" max="100" value="80"></div>
</div>
<div class="results">
<div class="stat"><div class="k">Gray per day</div><div class="v" id="gday">-</div></div>
<div class="stat"><div class="k">Black per day</div><div class="v" id="bday">-</div></div>
<div class="stat"><div class="k">Fresh used per day</div><div class="v" id="fday">-</div></div>
<div class="stat"><div class="k">Days until gray dump</div><div class="v" id="gdays">-</div></div>
<div class="stat"><div class="k">Days until black dump</div><div class="v" id="bdays">-</div></div>
<div class="stat"><div class="k">Days of fresh water</div><div class="v" id="fdays">-</div></div>
</div>
<div class="msg" id="hmsg"></div>
<p class="note">Many RVs have separate drains, so which tank fills first varies. Black tanks work best when dumped at around two-thirds to three-quarters full so solids flush out with liquid. Tank level sensors are notoriously inaccurate; treat the numbers here as a better guide than the panel.</p>
</section>
"""

HOLD_JS = r"""
function calc() {
  const p = num("hp");
  const gray = p * num("hsh") * num("hsg") + num("hdish") + p * num("hwash");
  const black = p * num("hflu") * num("hfg");
  const fresh = gray + black;
  const f = Math.max(num("hdump"), 1) / 100;
  const d = (cap, use) => use > 0 ? fmt(cap * f / use, 1) + " days" : "No limit";
  $("gday").textContent = fmt(gray, 1) + " gal";
  $("bday").textContent = fmt(black, 1) + " gal";
  $("fday").textContent = fmt(fresh, 1) + " gal";
  $("gdays").textContent = d(num("hgray"), gray);
  $("bdays").textContent = d(num("hblack"), black);
  $("fdays").textContent = fresh > 0 ? fmt(num("hfresh") / fresh, 1) + " days" : "No limit";
  const days = [num("hgray") * f / (gray || Infinity), num("hblack") * f / (black || Infinity), num("hfresh") / (fresh || Infinity)];
  const m = Math.min(...days);
  setMsg("hmsg", m >= 4 ? "ok" : "warn", Number.isFinite(m) ? "Plan to dump or refill in about " + fmt(m, 1) + " days." : "Nothing limits your stay.");
}
document.addEventListener("input", calc);
calc();
"""

# --------------------------------------------------------------------------- tow vehicle capacity

TOWCAP_BODY = r"""
<section class="card">
<h2>Tow vehicle ratings</h2>
<p class="note" style="margin-top:0">Find these on the driver's door placards, in the owner's manual, and on the manufacturer's towing guide for your exact trim, engine, axle ratio, and options.</p>
<div class="grid">
<div><label for="vgvwr">Vehicle GVWR (lb)</label><input id="vgvwr" type="number" min="0" value="7000"></div>
<div><label for="vcurb">Curb weight (lb)</label><input id="vcurb" type="number" min="0" value="5300"></div>
<div><label for="vpay">Payload on door placard (lb)</label><input id="vpay" type="number" min="0" value="1700"></div>
<div><label for="vgcwr">GCWR (lb)</label><input id="vgcwr" type="number" min="0" value="14000"></div>
<div><label for="vtow">Max tow rating (lb)</label><input id="vtow" type="number" min="0" value="9000"></div>
<div><label for="vhitch">Hitch/receiver max trailer weight (lb)</label><input id="vhitch" type="number" min="0" value="10000"></div>
<div><label for="vhtw">Hitch/receiver max tongue weight (lb)</label><input id="vhtw" type="number" min="0" value="1000"></div>
</div>
</section>
<section class="card">
<h2>Your load and trailer</h2>
<div class="grid">
<div><label for="vcargo">Passengers + cargo in the vehicle (lb)</label><input id="vcargo" type="number" min="0" value="600"></div>
<div><label for="vhard">Hitch hardware: WDH, ball mount (lb)</label><input id="vhard" type="number" min="0" value="80"></div>
<div><label for="tgvwr">Trailer GVWR or loaded weight (lb)</label><input id="tgvwr" type="number" min="0" value="7500"></div>
<div><label for="tpct">Tongue / pin weight (% of trailer)</label><input id="tpct" type="number" min="1" max="30" step="0.5" value="12"></div>
</div>
<div id="tcchecks"></div>
</section>
<section class="card">
<h2>What is the heaviest trailer you can tow?</h2>
<table>
<thead><tr><th>Limit</th><th>Max loaded trailer (lb)</th></tr></thead>
<tbody id="tclimits"></tbody>
</table>
<div class="msg" id="tcmax"></div>
<p class="note">Payload is the limit most people hit first: tongue weight eats into payload alongside people and gear. Some manufacturers publish a combined tongue-and-passenger limit; follow your manual. Weigh the loaded rig at a CAT scale to confirm real numbers. These are planning estimates, not a certification.</p>
</section>
"""

TOWCAP_JS = r"""
function chk(label, used, cap, warnPct) {
  const d = document.createElement("div");
  const pct = cap > 0 ? used / cap * 100 : 0;
  d.className = "msg " + (used > cap ? "bad" : pct > (warnPct || 95) ? "warn" : "ok");
  d.textContent = label + ": " + fmt(used) + " of " + fmt(cap) + " lb (" + fmt(pct) + "%)";
  return d;
}
function calc() {
  const pct = num("tpct") / 100, T = num("tgvwr"), tw = T * pct;
  const loadV = num("vcargo") + num("vhard");
  const out = $("tcchecks"); out.replaceChildren();
  out.append(chk("Payload (people + cargo + hitch + tongue)", loadV + tw, num("vpay")));
  out.append(chk("Vehicle weight vs. GVWR", num("vcurb") + loadV + tw, num("vgvwr")));
  out.append(chk("Combined weight vs. GCWR", num("vcurb") + loadV + T, num("vgcwr")));
  out.append(chk("Trailer vs. tow rating (80% guideline: " + fmt(num("vtow") * 0.8) + " lb)", T, num("vtow"), 80));
  out.append(chk("Trailer vs. hitch rating", T, num("vhitch")));
  out.append(chk("Tongue weight vs. hitch tongue rating", tw, num("vhtw")));
  const p = pct > 0 ? pct : 1;
  const L = [
    ["Tow rating", num("vtow")],
    ["GCWR", num("vgcwr") - num("vcurb") - loadV],
    ["Payload", (num("vpay") - loadV) / p],
    ["Vehicle GVWR", (num("vgvwr") - num("vcurb") - loadV) / p],
    ["Hitch (trailer weight)", num("vhitch")],
    ["Hitch (tongue weight)", num("vhtw") / p],
  ].map((x) => [x[0], Math.max(0, x[1])]);
  const tb = $("tclimits"); tb.replaceChildren();
  L.forEach((x) => {
    const tr = document.createElement("tr");
    const a = document.createElement("td"), b = document.createElement("td");
    a.textContent = x[0]; b.textContent = fmt(x[1]); tr.append(a, b); tb.appendChild(tr);
  });
  const m = L.slice().sort((a, b) => a[1] - b[1])[0];
  setMsg("tcmax", T <= m[1] ? "ok" : "bad", "Limiting factor: " + m[0] + ". Heaviest loaded trailer this setup supports: about " + fmt(m[1]) + " lb.");
}
document.addEventListener("input", calc);
calc();
"""

PAGES = {
    "buying": dict(
        title="RV Buying & Pre-Purchase Inspection Checklist - RV Toolkit",
        desc="A thorough checklist for inspecting a new or used RV before you buy: roof, water damage, tires, electrical, propane, appliances, and red flags.",
        h1="RV Buying &amp; Inspection Checklist",
        lead="Work through each section before you sign. Water damage and frame problems are the expensive ones; this list helps you spot them early.",
        body=BUYING_BODY, js=BUYING_JS),
    "boondock": dict(
        title="Boondocking Power & Water Budget Calculator - RV Toolkit",
        desc="Find out how many days your water, tanks, and batteries will last while boondocking, and which resource runs out first.",
        h1="Boondocking Power &amp; Water Budget",
        lead="Enter your tanks, crew, and battery/solar setup to see how long you can stay off-grid and what runs out first.",
        body=BOONDOCK_BODY, js=BOONDOCK_JS),
    "generator": dict(
        title="RV Generator Size Calculator - RV Toolkit",
        desc="Choose the right generator for your RV: add up running and starting watts, adjust for elevation, and compare to 30A and 50A service limits.",
        h1="RV Generator Sizing",
        lead="Pick the appliances you want to run at once; get a minimum continuous and surge rating.",
        body=GEN_BODY, js=GEN_JS),
    "fridge": dict(
        title="Fridge & Propane Runtime Calculator - RV Toolkit",
        desc="Estimate how long your RV propane lasts running the fridge, furnace, water heater, and stove.",
        h1="Fridge &amp; Propane Runtime",
        lead="Estimate daily propane use for your fridge, furnace, water heater, and stove, and how many days your tanks will last.",
        body=FRIDGE_BODY, js=FRIDGE_JS),
    "holding": dict(
        title="RV Holding Tank Planner - How Long Until Gray and Black Tanks Fill - RV Toolkit",
        desc="Plan how often to dump based on how many people, showers, dishes, and toilet use per day.",
        h1="Holding Tank Planner",
        lead="Estimate how fast your gray and black tanks fill, and when to dump based on your habits.",
        body=HOLD_BODY, js=HOLD_JS),
    "towcap": dict(
        title="Tow Vehicle Capacity Check: Payload, GVWR, GCWR & Max Trailer - RV Toolkit",
        desc="Check a tow vehicle against payload, GVWR, GCWR, tow rating, and hitch limits, and calculate the heaviest trailer it can safely tow.",
        h1="Tow Vehicle Capacity Check",
        lead="Check payload, GVWR, GCWR, tow rating, and hitch limits in one place, and see the heaviest trailer your truck can really handle.",
        body=TOWCAP_BODY, js=TOWCAP_JS),
    "packing": dict(
        title="RV Camping Packing Checklist - RV Toolkit",
        desc="Printable RV packing checklist for kitchen, hookups, tools, bedding, documents, pets, and kids.",
        h1="RV Packing Checklist",
        lead="Kitchen, hookups, tools, bedding, documents and more. Check items off; progress is saved on your device.",
        body=PACKING_BODY, js=PACKING_JS),
    "safety": dict(
        title="RV First-Aid Kit, Roadside & Campsite Safety Checklists - RV Toolkit",
        desc="First-aid kit contents, roadside emergency kit, campsite safety checks, and an emergency plan for RV travelers.",
        h1="Safety &amp; Emergency Checklists",
        lead="First-aid kit, roadside kit, campsite safety, and an emergency plan, all in one place.",
        body=SAFETY_BODY, js=SAFETY_JS),
    "travelday": dict(
        title="RV Travel-Day Planner & Campground Setup Checklist - RV Toolkit",
        desc="Plan driving hours, rest and fuel stops, and arrival time, plus campsite set-up and breakdown checklists.",
        h1="Travel-Day &amp; Campground Planner",
        lead="Plan your driving day, then run the arrival and departure checklists.",
        body=TRAVEL_BODY, js=TRAVEL_JS),
}
