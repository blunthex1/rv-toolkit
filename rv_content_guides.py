"""Troubleshooting, glossary, and FAQ content for the RV toolkit (consumed by build_toolkit.py)."""
import json
from html import escape as esc

# --------------------------------------------------------------------------- troubleshooting
# (id, title, safety note, [(symptom, [things to check])])
TROUBLE = [
    ("slideouts", "Slide-outs", "Never reach into or under a moving slide. Keep people and pets clear while operating.", [
        ("Slide will not move at all", [
            "Check the battery or house voltage; low voltage is the most common cause (slide motors need a strong 12V supply).",
            "Check the fuse or breaker feeding the slide and the control switch.",
            "Confirm that the park brake/ignition conditions for the slide are met (motorhomes often interlock the slides).",
            "Listen for the motor: a click with no movement points to a bad solenoid, connection, or motor."]),
        ("Slide moves unevenly, crooked, or binds", [
            "Inspect the tracks and rollers for debris, and lubricate with the manufacturer's recommended lubricant (not generic grease).",
            "Make sure the RV is reasonably level; severe twist can bind a slide.",
            "Look for bent or damaged slide arms and loose bolts.",
            "If the room moves unevenly on its own, stop and consult a technician. Forcing it can damage the room and seals."]),
        ("Slide leaks or has a gap when closed", [
            "Inspect the bulb seals for cracks, flat spots, or debris and clean/condition them with a rubber-safe product.",
            "Check that the slide is fully retracting; many have adjustable stops.",
            "Look for roof-level water entry at the slide topper or awning above the slide."]),
        ("Manual override", [
            "Consult your manual: many slides have a manual crank or a hex-drive on the motor for emergencies.",
            "Use a drill only if the manufacturer allows it, and at low speed."]),
    ]),
    ("leaks", "Leaks and water intrusion", "Water intrusion damages floors and walls silently. Treat any stain or soft spot seriously.", [
        ("Water stain on the ceiling or around a window", [
            "Trace upward: check roof sealant at nearby vents, skylights, and edges; check the window seal and drip rails.",
            "Look for a failed sealant seam, lifted edge, or crack; re-seal with a product compatible with your roof type (EPDM, TPO, fiberglass, aluminum).",
            "Use a moisture meter if you have one; do not just paint over a stain."]),
        ("Water on the floor near the water heater, pump, or under sinks", [
            "Turn off the water pump and city water, then check for drips at fittings, pump connections, and the water heater drain plug/anode.",
            "Look at the pressure/temperature relief valve; discharge means pressure or temperature is too high.",
            "Check PEX fittings and clamps; tighten gently or replace the fitting."]),
        ("Soft floor or spongy spot", [
            "Probe near the toilet, tub, and door thresholds; mark the area and note its size.",
            "Do not ignore it: structural floor rot can spread. A shop can open the area, dry, and repair it."]),
        ("Suspected water in the walls or musty smell", [
            "Check sealant around windows, doors, and exterior lights; check compartment seals.",
            "Look under the unit for water tracks and damp insulation.",
            "Dry the area, fix the source, and monitor with a moisture meter."]),
    ]),
    ("12v", "12-volt and battery", "Disconnect the battery or turn the isolator off before touching wiring, and remove rings and watches.", [
        ("Lights dim or the pump slows", [
            "Measure battery voltage with a multimeter; a healthy 12V battery rests at about 12.6V (flooded/AGM) or 13.2V+ for lithium.",
            "Clean and tighten the terminals; look for white or green corrosion.",
            "Check that the converter/charger or solar controller is actually charging (13.2-14.6V while charging)."]),
        ("Nothing works on 12V", [
            "Check that the battery disconnect switch is on and the main fuse isn't blown.",
            "Check the converter/charger fuses and the fuse panel; replace blown fuses with the same rating only.",
            "Inspect the connection at the battery and the ground strap to the frame."]),
        ("Battery will not hold a charge", [
            "Test the battery under load; old lead-acid batteries often fail after 3-5 years.",
            "Check for parasitic draws: leave things on only when needed and verify there is no draw with the RV off.",
            "Make sure the charger profile matches your chemistry (AGM, flooded, lithium)."]),
        ("Slide, jacks, or awning motors act weak", [
            "Check battery state and connections first; these loads draw a lot of current.",
            "Look for undersized wiring or a failing relay/solenoid."]),
    ]),
    ("waterheater", "Water heater", "Propane appliances should be serviced by someone qualified if you smell gas: turn off the supply, ventilate, and leave the area.", [
        ("No hot water on propane", [
            "Make sure the propane tank valve is open and the tank has fuel; check the water heater switch is on.",
            "Listen for the igniter (clicking) and look for a flame; a DSI heater needs steady 12V.",
            "Check the burner area for spider webs or mud-dauber nests, a classic cause of ignition failure; clear with compressed air."]),
        ("Water heater works on electric but not propane (or vice versa)", [
            "Check the electric element switch and breaker; the element needs 120V AC, so confirm the shore power connection.",
            "Verify that the 12V power is present for propane ignition.",
            "Consult the manual for a fault code or flash pattern on the control board."]),
        ("Water is not hot enough or runs out fast", [
            "Remember that RV tanks are small (6-10 gallons); expect a short supply.",
            "Make sure the bypass valves are in normal (not winterize) position.",
            "Check for mineral buildup; flush the tank and check the anode rod (Suburban) if equipped."]),
        ("Pressure relief valve drips", [
            "Check the water pressure; use a regulator at 40-55 PSI.",
            "If the water is overheating, have the thermostat checked; do not plug the relief valve."]),
    ]),
    ("fridge", "Refrigerator (absorption)", "Do not run an absorption fridge badly out of level; it can damage the cooling unit. Never attempt to repair the cooling unit yourself.", [
        ("Not cooling on propane", [
            "Check that the propane tank valve is open and the regulator is working (does the stove light?).",
            "Check the burner flame and orifice for soot; clean per the manual.",
            "Make sure the fridge is level, and that the rear vents/roof vent are not blocked."]),
        ("Cools on propane but not on electric", [
            "Check the 120V breaker or the heating element and thermal fuse; these often fail.",
            "Test the GFCI outlet on the circuit."]),
        ("Warm in hot weather", [
            "Absorption units lose capacity when ambient temperature is high; shade the vent side and consider vent fans.",
            "Don't overload with warm items; pre-chill before a trip."]),
        ("Ammonia smell or yellow residue", [
            "This may indicate a leaking cooling unit. Turn the fridge off, ventilate, and contact a repair shop or the manufacturer. Ammonia fumes are harmful."]),
    ]),
    ("furnace", "Furnace and heating", "Never use a stove, oven, or outdoor heater as a primary heat source indoors. Keep CO and LP alarms working.", [
        ("Furnace will not start or blows cold air", [
            "Check the thermostat, batteries (if it's battery-powered), and that propane is on.",
            "Check 12V voltage; a weak battery often prevents the blower or igniter from working.",
            "Inspect the intake/exhaust vent for blockage, such as a nest or wasp nest."]),
        ("Cycles on and off quickly", [
            "Check for restricted air flow: closed or blocked return and supply ducts.",
            "Clean the combustion air path and have a technician check the sail switch and limit switch."]),
        ("Smells like burning when first used", [
            "A brief dust smell after the off-season is normal. A persistent or gas smell is not; shut it down and have it checked."]),
    ]),
    ("ac", "Air conditioner", "Never open the unit's electrical box with power connected.", [
        ("A/C will not start", [
            "Check the campground pedestal and RV breakers, and use a voltage meter: an A/C needs enough voltage (ideally above ~108V).",
            "Allow 2-3 minutes between cycles: the compressor needs time to equalize pressure.",
            "On a generator, make sure it supports the A/C starting load (see the Generator Sizing tool)."]),
        ("Runs but does not cool", [
            "Clean or replace the return air filter and clean the evaporator and condenser coils.",
            "Make sure the shroud and roof are shaded; units struggle above about 95&deg;F outside.",
            "A significant temperature drop of ~15-20&deg;F across the unit is normal; much less suggests an issue."]),
        ("Water drips inside", [
            "Check the condensate drain and the gasket between the unit and roof.",
            "Make sure the RV is level so that water exits through the drain."]),
    ]),
    ("plumbing", "Water pump and plumbing", "Always confirm water is turned off and the system is depressurized before opening plumbing.", [
        ("Pump runs constantly or cycles", [
            "Check for a leak anywhere in the system (even a small one will cycle the pump).",
            "Make sure the fresh tank isn't empty and that the pump inlet strainer is clean.",
            "Check the accumulator tank or the pump's pressure switch."]),
        ("Low water pressure", [
            "Clean faucet aerators and shower heads; check inline filters.",
            "Check the hose and regulator; some regulators restrict flow.",
            "Make sure the water heater bypass is not partially closed."]),
        ("Water smells or tastes bad", [
            "Sanitize the fresh tank and lines (typically with diluted household bleach, per your manual) and flush thoroughly.",
            "Replace filters and check the water heater anode rod, which can cause a sulfur smell."]),
        ("Slow drains or odors", [
            "Make sure the P-traps contain water and that the vent stack on the roof isn't blocked.",
            "Use plenty of water to flush the black tank and avoid regular household toilet paper."]),
    ]),
    ("towing", "Trailer brakes and lights", "Brake problems are a safety issue. If you are unsure, do not tow until it is fixed.", [
        ("Trailer lights not working", [
            "Check the vehicle's 7-pin connector for corrosion and test with a trailer light tester.",
            "Check the ground connection first; a bad ground is the most common cause.",
            "Check the vehicle's tow package fuse and bulbs."]),
        ("Trailer brakes weak or not working", [
            "Check the brake controller gain and test it manually at low speed.",
            "Check the breakaway battery and wiring; check the magnet or hydraulic parts for wear.",
            "Inspect brakes and bearings; have a mechanic service them annually or per mileage."]),
        ("Trailer sways", [
            "Check tongue weight (aim for 10-15%) and tire pressures; reduce the speed.",
            "Use a weight-distribution hitch with sway control; see the Towing page."]),
    ]),
]


def trouble_body() -> str:
    toc = "".join(f'<a class="chip" href="#{i}">{esc(t)}</a>' for i, t, _s, _x in TROUBLE)
    out = [
        '<section class="card disclaimer"><h2>Read first</h2><p>This is general troubleshooting guidance, not a substitute for your '
        'manufacturer\'s manuals or a qualified technician. If you smell propane, see smoke, or suspect an electrical fault, stop and '
        'get help. <a href="../manuals/">Find your manuals</a>.</p></section>',
        f'<div class="chips">{toc}</div>',
    ]
    for sid, title, safety, items in TROUBLE:
        out.append(f'<section class="card" id="{sid}"><h2>{esc(title)}</h2>')
        out.append(f'<p class="note" style="margin-top:0"><strong>Safety:</strong> {esc(safety)}</p>')
        for symptom, checks in items:
            lis = "".join(f"<li>{c if '&deg;' in c else esc(c)}</li>" for c in checks)
            out.append(f"<details><summary>{esc(symptom)}</summary><ul>{lis}</ul></details>")
        out.append("</section>")
    return "\n".join(out)


TROUBLE_CSS_EXTRA = r"""
details{border:1px solid var(--border);border-radius:8px;margin:.5rem 0;background:var(--card)}
summary{cursor:pointer;padding:.6rem .8rem;font-weight:600}
details ul{padding:.2rem 1.2rem .8rem 2rem;color:var(--muted)}
details li{margin:.25rem 0}
"""

# --------------------------------------------------------------------------- glossary
GLOSSARY = [
    ("GVWR", "Gross Vehicle Weight Rating: the maximum loaded weight a vehicle or trailer is designed to carry, including its own weight, as set by the manufacturer."),
    ("GAWR", "Gross Axle Weight Rating: the maximum weight an individual axle is rated to carry."),
    ("GCWR", "Gross Combined Weight Rating: the maximum allowed weight of a tow vehicle plus the loaded trailer together."),
    ("GCW", "Gross Combined Weight: the actual weight of the tow vehicle and trailer together (compare to GCWR)."),
    ("UVW / Dry weight", "Unloaded Vehicle Weight: the weight of an RV as built, without fluids, cargo, or passengers. Real-world weight is higher."),
    ("CCC", "Cargo Carrying Capacity: the weight of cargo, water, propane, and people the RV can carry (GVWR minus the weight as shipped with fluids)."),
    ("Payload", "The maximum weight your tow vehicle can carry, including passengers, cargo, hitch hardware, and the trailer's tongue weight."),
    ("Tongue weight", "The downward force a conventional trailer's coupler puts on the hitch, typically 10-15% of trailer weight."),
    ("Pin weight", "The weight a fifth-wheel or gooseneck puts on the truck bed, typically 15-25% of trailer weight."),
    ("Weight-distribution hitch (WDH)", "A hitch with spring bars that shift some tongue weight onto the trailer axles and the tow vehicle's front axle."),
    ("Sway control", "A friction or cam device (sometimes built into a WDH) that dampens side-to-side trailer sway."),
    ("Brake controller", "A device in the tow vehicle that applies the trailer's electric brakes in proportion to the vehicle braking."),
    ("Breakaway switch", "A pull-pin on the trailer that applies the trailer's brakes if it separates from the tow vehicle."),
    ("7-pin connector", "The standard electrical connector between truck and trailer for lights, electric brakes, and charge line."),
    ("Class A / B / C", "Motorhome types: A is bus-style, B is a camper van, and C is built on a cutaway van or truck chassis with an over-cab bed."),
    ("Travel trailer", "A towable RV that attaches with a bumper-mounted ball hitch."),
    ("Fifth wheel", "A towable RV with a front overhang that connects to a hitch in the bed of a pickup."),
    ("Toy hauler", "An RV with a rear garage area for motorcycles, ATVs, or gear."),
    ("Shore power", "Power supplied by the campground pedestal (typically 30A/120V or 50A/120-240V)."),
    ("30 amp / 50 amp", "Common RV service types: 30A offers up to about 3,600 W; 50A offers up to about 12,000 W (two 120V legs)."),
    ("EMS / Surge protector", "An Electrical Management System or surge protector that guards against surges, low/high voltage, and wiring faults at the pedestal."),
    ("GFCI", "Ground-fault circuit interrupter: a safety outlet/breaker that trips when it detects current leaking to ground."),
    ("Converter / charger", "A device that converts shore 120V AC to 12V DC to run DC loads and charge the batteries."),
    ("Inverter", "A device that converts battery DC into 120V AC power."),
    ("MPPT / PWM", "Two kinds of solar charge controller: MPPT is more efficient and handles higher-voltage arrays; PWM is simpler and cheaper."),
    ("LiFePO4", "Lithium iron phosphate battery chemistry: lightweight, long-lasting, and usually usable down to ~80% depth of discharge."),
    ("AGM", "Absorbent glass mat: a sealed lead-acid battery that tolerates vibration and needs no watering."),
    ("BMS", "Battery management system: electronics in a lithium battery protecting against over-/under-voltage, over-current, and temperature extremes."),
    ("DoD", "Depth of discharge: how much of a battery's capacity you use."),
    ("Amp-hour (Ah) / Watt-hour (Wh)", "Units of battery capacity. Wh = Ah x volts."),
    ("LP / LPG", "Liquid petroleum gas, commonly called propane."),
    ("POL / Type 1 valve", "The standard propane tank valve, with an OPD (overfill prevention device) safety feature on modern tanks."),
    ("Black water", "Wastewater from the toilet."),
    ("Gray water", "Wastewater from sinks and showers."),
    ("Fresh water tank", "The onboard tank that stores potable water for the RV."),
    ("City water", "Water supplied through a hose connection at the campsite, typically used with a regulator."),
    ("Water pressure regulator", "A fitting that limits incoming campground water pressure (aim for about 40-55 PSI) to protect RV plumbing."),
    ("Dump station", "A place to empty black and gray tanks."),
    ("Full hookups", "A campsite with electric, water, and sewer connections."),
    ("Boondocking / dry camping", "Camping without hookups, typically on public land or in parking areas."),
    ("Pull-through site", "A campsite you can enter and leave without backing up."),
    ("Anode rod", "A sacrificial metal rod (in some tanks) that corrodes to protect the tank. Replace it when mostly consumed."),
    ("Bypass kit", "Valves that bypass the water heater when winterizing so antifreeze isn't wasted filling the tank."),
    ("Winterizing", "Preparing an RV for freezing weather by draining water and adding RV antifreeze."),
    ("DSI", "Direct spark ignition: an electronic ignition used on many water heaters and furnaces."),
    ("Absorption fridge", "A refrigerator that uses heat (propane or electric element) to drive cooling, with no compressor."),
    ("Slide-out", "A room that extends outward to increase interior space when parked."),
    ("ST tire", "Special Trailer tire: a tire designed for trailer use only; must not be used on a tow vehicle."),
    ("Load range", "A letter rating (C, D, E, etc.) indicating a tire's strength and maximum pressure."),
    ("DOT date code", "A four-digit code on the tire sidewall giving the week and year of manufacture (for example 2321 = week 23 of 2021)."),
    ("TPMS", "Tire pressure monitoring system that alerts you to pressure changes."),
    ("CAT scale", "Certified Automated Truck scale at truck stops; used by RVers to weigh axles and combinations."),
    ("Tow/haul mode", "A transmission setting that adjusts shift points and engine braking for towing."),
    ("EPDM / TPO", "Common rubber-like roof membranes; each needs sealants and cleaners compatible with that membrane."),
    ("Lap sealant", "A self-leveling sealant used on horizontal roof seams, vents, and screw heads."),
    ("Chocks", "Wedges placed at the wheels to prevent an RV from rolling."),
    ("Leveling blocks", "Blocks placed under tires or jacks to level the RV."),
    ("Stabilizer jacks", "Jacks used to steady the RV once leveled; not meant to lift it."),
]


def glossary_body() -> str:
    items = "".join(
        f'<div class="card gl" data-t="{esc((t + " " + d).lower())}"><h3 style="margin-top:0">{esc(t)}</h3><p>{esc(d)}</p></div>'
        for t, d in sorted(GLOSSARY, key=lambda x: x[0].lower())
    )
    return (
        '<div class="card"><label for="q">Search terms</label><input id="q" type="search" placeholder="e.g. GVWR, tongue, inverter"></div>'
        f'<div id="gl">{items}</div><p class="note" id="none" style="display:none">No matching terms.</p>'
    )


GLOSSARY_JS = r"""
const q = $("q");
function f() {
  const s = q.value.trim().toLowerCase(); let n = 0;
  document.querySelectorAll(".gl").forEach((e) => { const ok = e.dataset.t.includes(s); e.style.display = ok ? "" : "none"; if (ok) n++; });
  $("none").style.display = n ? "none" : "";
}
q.addEventListener("input", f);
"""

# --------------------------------------------------------------------------- FAQ
FAQ = [
    ("How do I know how much my RV can safely tow or carry?",
     "Use the stickers on the vehicle and trailer, which list GVWR, GAWR, and cargo capacity, and the tow vehicle's door placard for payload. Tow rating alone is not enough: payload and GCWR often limit you first. Our Tow Vehicle Capacity Check pulls these together. For real numbers, weigh the loaded rig at a CAT scale."),
    ("How much tongue weight should my trailer have?",
     "For conventional trailers, aim for 10-15% of the loaded trailer weight on the hitch. Too little causes sway; too much overloads the rear axle of the tow vehicle. Fifth wheels and goosenecks typically carry 15-25% as pin weight."),
    ("What is the difference between 30 amp and 50 amp RV service?",
     "A 30A service gives you one 120V line (about 3,600 W). A 50A service gives two 120V lines (about 12,000 W total), enough for multiple air conditioners. Adapters let you plug a 30A RV into a 50A pedestal, but you remain limited to 30A."),
    ("How long does a 20 lb propane tank last in an RV?",
     "It depends on what you run. A 20 lb tank holds about 430,000 BTU (about 20 lb at 21,600 BTU/lb). A fridge alone may use roughly half a pound a day, a furnace in cold weather can use several pounds a day. Try our Fridge & Propane Runtime calculator."),
    ("How old can RV tires be before they should be replaced?",
     "Most tire and RV manufacturers recommend replacement after about 5-7 years regardless of tread, because rubber ages. Check the DOT date code on the sidewall and inspect for cracks, bulges, and uneven wear."),
    ("What tire pressure should I use?",
     "Use the pressure that matches your actual load, usually the number on the tire sidewall or RV placard for your load. Always check pressure cold, and never inflate below the rating needed for your load. Our Tire Load checker can help."),
    ("Can I run my RV air conditioner on a generator?",
     "Yes, if the generator is large enough. A 13,500 BTU A/C typically needs roughly 1,500 W running and 2,500-3,500 W to start; soft-start devices reduce the starting surge. See the Generator Sizing tool."),
    ("What is boondocking?",
     "Camping without hookups, usually on public land. You depend on your own water, power, and tank capacity. Use our Boondocking Budget tool to see how long you can stay."),
    ("Can I plug my RV into a household outlet?",
     "You can with an adapter, but a 15A household outlet supports far less than an RV pedestal. Use it for light loads only and do not run the A/C and other high-draw appliances at once. Use heavy-duty, properly rated cords."),
    ("Is it safe to use a regular garden hose for fresh water?",
     "Use a drinking-water-safe hose (usually white or labeled as such), and a water pressure regulator on the campground spigot."),
    ("What should I do to winterize an RV?",
     "Drain tanks and the water heater, bypass the water heater, blow out lines with low-pressure air and/or add RV antifreeze, and protect the batteries. See our Maintenance Checklists for a step-by-step list."),
    ("How often should I service wheel bearings and brakes?",
     "Follow your trailer axle manufacturer's guidance, commonly annually or every 12,000 miles for bearings and brakes. Do it earlier after submerging the hubs."),
    ("Do I need a surge protector?",
     "A surge protector or EMS is cheap insurance: campground power may be miswired, low voltage, or spiky. A full EMS also disconnects when the voltage or wiring is unsafe."),
    ("How do I find an owner's manual for my RV?",
     "Start with the manufacturer's support page, listed in our Owner's Manuals directory. You can also search for the model name, year, and 'owner's manual'. We link out only; we do not host manuals."),
]


def faq_body() -> str:
    items = "".join(f"<details><summary>{esc(q)}</summary><p style=\"padding:0 .8rem .8rem;color:var(--muted)\">{esc(a)}</p></details>" for q, a in FAQ)
    ld = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
    }
    # </ is escaped so the JSON can never close the script element early
    ld_json = json.dumps(ld).replace("</", "<\\/")
    return f'<section class="card">{items}</section>\n<script type="application/ld+json">{ld_json}</script>'


PAGES = {
    "troubleshooting": dict(
        title="RV Troubleshooting Guide: Slide-Outs, Leaks, 12V, Water Heater & More - RV Toolkit",
        desc="Practical RV troubleshooting by system: slide-outs, leaks, 12V power, water heater, fridge, furnace, A/C, plumbing, and trailer brakes and lights.",
        h1="RV Troubleshooting Guide",
        lead="Common problems by system, with the likely causes and what to check first.",
        body=trouble_body(), js="", extra_css=TROUBLE_CSS_EXTRA),
    "glossary": dict(
        title="RV Glossary: Weights, Hitches, Electrical, Propane & Water Terms - RV Toolkit",
        desc="Plain-English definitions of RV terms: GVWR, GCWR, tongue weight, EMS, MPPT, black water, and more.",
        h1="RV Glossary",
        lead="Plain-English definitions for the terms you will see on stickers, specs, and forums.",
        body=glossary_body(), js=GLOSSARY_JS, extra_css=""),
    "faq": dict(
        title="RV FAQ: Towing, Power, Propane, Tires & Winterizing - RV Toolkit",
        desc="Answers to common RV questions about towing capacity, 30 vs 50 amp, propane runtime, tire age, generators, boondocking, and winterizing.",
        h1="RV FAQ",
        lead="Quick answers to the questions new (and not so new) RVers ask most.",
        body=faq_body(), js="", extra_css=TROUBLE_CSS_EXTRA),
}
