"""Builds the make and service pages. Header and footer are lifted from index.html,
so edit them there, edit page text here, then run: python3 build.py"""
import html, pathlib, re
ROOT = pathlib.Path(__file__).parent
CALL = "tel:+12068421067"

MAKES = {
"bmw": dict(name="BMW", photo=("bmw", 672, 672, "A white BMW X6 raised on a red lift in the shop, with a mechanic working underneath."),
  title="BMW repair on Bainbridge Island",
  lead="Keith has extensive BMW dealership training, and there’s usually no need to take yours off the island to get it looked at.",
  items=[
  ("3 Series, 5 Series and X5 sixes, about 1999 to 2006", "The cooling system is the weak spot. The expansion tank, water pump and thermostat housing are largely plastic, and they turn brittle with age. Oil leaks from the valve cover and oil filter housing gaskets are common too. On E46 3 Series cars, the rear subframe mounts are worth checking for cracks."),
  ("Sixes from about 2006 to 2013", "These use an electric water pump that can quit with little warning. If the temperature warning comes on, stop. The twin-turbo 335i and 535i are also known for high-pressure fuel pump trouble: long cranking, stumbling and sudden loss of power."),
  ("Four-cylinder turbos, 2012 to early 2015", "The 328i, 528i, X1 and X3 of these years can wear their timing chain guides. A whine that rises with engine speed is a reason to have it checked soon."),
  ("Twin-turbo V8s, 2009 on", "The 550i, 750i, X5 and X6 V8s run hot and can use a lot of oil. Check the level more often than the service reminder suggests."),
  ("Batteries", "On most BMWs since the mid-2000s, a new battery has to be registered to the car so it charges correctly. Skip that step and the new one may not last."),
  ], see=["cooling-and-oil-leaks", "check-engine-light", "electrical"]),
"mercedes-benz": dict(name="Mercedes-Benz", photo=("mercedes", 690, 590, "An older Mercedes-Benz sedan on a blue lift in the shop with its hood standing straight up."),
  title="Mercedes-Benz repair on Bainbridge Island",
  lead="Keith is a factory-trained Mercedes-Benz technician. Old diesel or late-model SUV, it’s familiar ground.",
  items=[
  ("Diesels of the 1970s and ’80s", "The engines outlast nearly everything around them. They need regular valve adjustments, sound glow plugs and fresh rubber fuel hoses. Vacuum leaks cause the odd ones: door locks that won’t lock, harsh shifts, an engine that keeps running after you take the key out."),
  ("Mid-1990s cars", "Engine wiring from about 1993 to 1995 used insulation that crumbles with heat and age. It shows up as rough running and faults that don’t seem related."),
  ("V6 and V8 cars, about 1998 to 2006", "Durable engines. Expect oil leaks at the valve covers and breather covers, and crankshaft position sensors that stall a warm engine. Shifting trouble in the five-speed automatic often traces to its electronic control plate."),
  ("V6 and V8 cars, about 2005 to 2008", "Some of these engines have a timing gear that wears early. It sets a check engine light with camshaft position codes. Whether yours is affected depends on the engine number."),
  ("V6 diesels, 2007 on", "The oil cooler seals sit deep between the cylinder banks and leak with age. The oil often shows up at the back of the engine, so it can be mistaken for something else."),
  ("Air suspension", "If one corner is low in the morning, an air strut or line is probably leaking. Fix it early, because the compressor wears itself out trying to keep up."),
  ], see=["check-engine-light", "cooling-and-oil-leaks", "scheduled-maintenance"]),
"audi-volkswagen": dict(name="Audi and Volkswagen",
  title="Audi and Volkswagen repair on Bainbridge Island",
  lead="The two share engines, so they share habits. Which engine you have matters more than which badge.",
  items=[
  ("1.8-liter turbo, about 1998 to 2006", "Ignition coils and cracked vacuum hoses cause most of the misfires and rough idling. The timing belt has a replacement interval, and missing it can wreck the engine. Passats and A4s of this era also need the right oil, changed on time, to avoid sludge."),
  ("2.0-liter turbo, about 2005 to 2008", "A small part called the cam follower drives the high-pressure fuel pump, and it wears. It’s cheap to inspect and expensive to ignore."),
  ("2.0-liter turbo, about 2008 to 2013", "Early timing chain tensioners can fail, sometimes with no warning beyond a rattle at startup. High oil use, leaking water pumps and carbon on the intake valves are also well known."),
  ("Audi S4 with the V8, 2004 to 2008", "The timing chains sit at the back of the engine, against the transmission. Rattling on a cold start needs attention before it becomes an engine-out job on a damaged engine."),
  ("TDI diesels", "Older ones live or die by the timing belt. On 2009 to 2014 cars, the high-pressure fuel pump can fail and send metal through the fuel system."),
  ("DSG automatics", "Many need fluid and a filter about every 40,000 miles. It’s easy to miss on a used car without records."),
  ], see=["check-engine-light", "scheduled-maintenance", "cooling-and-oil-leaks"]),
"porsche": dict(name="Porsche",
  title="Porsche repair on Bainbridge Island",
  lead="From a 944 that’s been in the garage since spring to the Cayenne that does the ferry run.",
  items=[
  ("924, 944 and 968", "Belts first. Most of these engines have a timing belt and a balance shaft belt, and a broken timing belt usually bends valves. If you don’t know when they were done, treat them as due."),
  ("Air-cooled 911, through 1998", "Some oil seepage is normal; drips on the exhaust are not. Cars before the 1995 model year need periodic valve adjustments, and early chain tensioners are worth knowing about if yours predates 1984."),
  ("Boxster, Cayman and 911, 1997 to 2008", "Many of these engines have an intermediate shaft bearing that can fail. The practical time to inspect or replace it is while the transmission is out for a clutch. Coolant tanks crack with age, and a big puff of white smoke at startup often points to the air-oil separator."),
  ("First-generation Cayenne", "On V8 models, plastic coolant pipes under the intake manifold crack and can dump coolant quickly. A thump from under the floor when pulling away is often the driveshaft’s center support."),
  ], see=["scheduled-maintenance", "cooling-and-oil-leaks", "brakes"]),
"jaguar": dict(name="Jaguar",
  title="Jaguar repair on Bainbridge Island",
  lead="They have a reputation. Much of it comes down to a few known parts, and those can be dealt with before they strand you.",
  items=[
  ("XK8 and XJ8, about 1997 to 2003", "The original timing chain tensioners have plastic bodies that crack. Replacing them before they fail can save the engine. Water pumps and plastic thermostat housings are the other usual suspects."),
  ("X-Type", "Listen for whining or grinding from the all-wheel-drive transfer case, which can run low on fluid through a leaking seal."),
  ("XJ with air suspension, 2004 on", "If the car sits low after a night parked, look for a leaking air spring before replacing the compressor."),
  ("Supercharged V6 and V8 cars, 2010 on", "Plastic coolant pipes and water pumps leak with age. Early 5.0-liter V8s can also rattle from the timing chains on a cold start."),
  ], see=["cooling-and-oil-leaks", "electrical", "check-engine-light"]),
"japanese-american": dict(name="Japanese and American",
  title="Japanese and American car repair on Bainbridge Island",
  lead="European cars are the specialty, not the limit. We work on the Subarus, Toyotas, Hondas, Jeeps and pickups too, including diesels and hybrids.",
  items=[
  ("Subaru", "The 2.5-liter engines through about 2011 are known for head gasket leaks. Look for oil or coolant seeping along the lower edges of the engine. Many also have a timing belt that’s due around 105,000 miles."),
  ("Toyota and Lexus", "Long-lived if maintained. The 2.4-liter four-cylinder from about 2007 to 2009 can burn oil, so check it between changes. On older Tacomas, have the frame checked for rust."),
  ("Honda and Acura", "V6 Pilots, Odysseys, Accords and MDXs through the 2010s mostly use a timing belt, due at around 100,000 miles or seven years. The water pump is usually done at the same time."),
  ("Ford trucks", "The 5.4-liter V8 from about 2004 to 2010 is known for noisy cam phasers. Spark plugs on the earlier ones tend to break off during removal, so plug changes take care."),
  ("Chevrolet and GMC trucks", "V8s that shut off cylinders to save fuel, from 2007 on, can suffer lifter failures. A steady tick with a misfire is the usual sign."),
  ("Jeep", "On the 3.6-liter V6, ticking can mean a worn rocker arm, and oil or coolant leaks often come from the oil filter housing."),
  ], see=["scheduled-maintenance", "brakes", "check-engine-light"]),
}

SERVICES = {
"check-engine-light": dict(name="Check engine light",
  title="Check engine light diagnosis",
  lead="The light tells you the car noticed something. It doesn’t tell you what to replace. That’s the part we do.",
  drive=[("Flashing", "The engine is misfiring badly enough to damage the catalytic converter. Ease off, pull over when it’s safe, and call."),
         ("Steady, and it drives normally", "Usually fine for a short trip. Check that the gas cap is tight, then book it in soon."),
         ("Steady, but it’s shaking, stalling or down on power", "Don’t push it. Call and describe what it’s doing."),
         ("Red oil or temperature light", "That’s a different warning. Pull over and shut the engine off right away.")],
  work=["A code points to a system, not a part. A “lean” code could be a vacuum leak, a weak fuel pump or a failing sensor, and each is a different repair. We test to find out which.",
        "Common causes include ignition coils, spark plugs, oxygen sensors, vacuum leaks, fuel pumps and emissions system leaks. Repairs go all the way up to a full engine rebuild."],
  bring="When it came on, what the car was doing at the time, and whether the light ever goes off. If a parts store read the code, bring the number.",
  makes=["bmw", "mercedes-benz", "audi-volkswagen"]),
"brakes": dict(name="Brakes",
  title="Brake inspection and repair",
  lead="Pads, rotors, calipers, lines and fluid. Noise is usually early warning. A change in the pedal isn’t.",
  drive=[("Pedal is soft, sinks or goes to the floor", "Don’t drive it. Call us."),
         ("Red brake light is on", "Check the parking brake is fully off. If the light stays on, don’t drive it."),
         ("Grinding, metal on metal", "The pads are likely gone. Drive as little as possible and get it in now."),
         ("Squealing", "Often the wear indicator telling you the pads are low. Book it soon."),
         ("Steering wheel shakes when you brake", "Usually the rotors. Book it soon.")],
  work=["We measure what’s left on the pads and rotors, check that the calipers slide freely, look for leaks and check the fluid.",
        "Brake fluid absorbs moisture over time, even in a car that’s barely driven. Many European makers call for fresh fluid every two years. Salt air and short island trips are also hard on rotors."],
  bring="Whether it happens every time or only when cold, wet or at speed, and which corner it seems to come from.",
  makes=["porsche", "bmw", "japanese-american"]),
"scheduled-maintenance": dict(name="Scheduled maintenance",
  title="Oil changes and scheduled maintenance",
  lead="We follow your manufacturer’s schedule for the mileage and age of your car, so you do what’s due and skip what isn’t.",
  drive=[("Overdue for oil", "Check the dipstick or the level on the dash. If it’s low, top it up before you drive in."),
         ("Red oil pressure light", "Stop and shut the engine off. This isn’t a reminder."),
         ("Timing belt history unknown", "Call us. On many engines, a broken belt means serious internal damage."),
         ("Service reminder on", "Nothing urgent. Book when it suits you.")],
  work=["Routine visits cover oil and filter, engine air filter, belts and fans, tire rotation, battery test, coolant, and brake and transmission fluid.",
        "The right oil matters on European engines. Most call for a specific approval, not only a thickness, and the wrong one can shorten the engine’s life.",
        "Low mileage doesn’t stop the clock. An island car that covers 4,000 miles a year still needs fluids and belts by age."],
  bring="Your service records if you have them. If you just bought the car and have none, tell us and we’ll work out what’s likely due.",
  makes=["audi-volkswagen", "porsche", "japanese-american"]),
"cooling-and-oil-leaks": dict(name="Overheating and leaks",
  title="Overheating, coolant and oil leaks",
  lead="Overheating is the one that turns a small repair into an engine. Leaks are how it usually starts.",
  drive=[("Temperature gauge in the red, or steam", "Pull over and shut it off. Don’t open the coolant cap while it’s hot; it can spray scalding coolant. Call us."),
         ("Coolant keeps running low", "It’s going somewhere. Don’t keep topping it up and hoping. Bring it in."),
         ("Burning oil smell or smoke from the hood", "Oil may be dripping on the exhaust, which can catch fire. Stop driving it and call."),
         ("Spots on the driveway", "Check the oil and coolant levels. If both are fine, book it soon.")],
  work=["We check the radiator, hoses, thermostat, water pump, belts and fans, and trace the leak to its source. Oil and coolant travel, so the wet spot is often not where the leak is.",
        "On many European cars the plastic cooling parts age together. Once one goes, it can make sense to do its neighbors at the same visit. We’ll show you what’s worn and you decide."],
  bring="The color of the spot, where it lands under the car, and how often you’ve been topping up. Green, orange, pink or blue is usually coolant. Brown or black is usually oil.",
  makes=["bmw", "jaguar", "porsche"]),
"electrical": dict(name="Electrical",
  title="Electrical diagnosis and repair",
  lead="Windows with opinions. Warning lights that come and go. Batteries that die overnight. We trace the fault before replacing anything.",
  drive=[("Battery light on while driving", "The alternator may not be charging. Turn off what you don’t need and head somewhere safe. It could stall."),
         ("Hot plastic smell, or a fuse that keeps blowing", "Shut it off and call. Don’t fit a bigger fuse."),
         ("Dead after sitting", "A jump start may get you here. Call first and we’ll tell you what to bring it in for."),
         ("One light or window not working", "No rush, unless it’s a headlight or brake light.")],
  work=["We test the battery, alternator and starter first, because low voltage makes everything else act strangely. Then we work through wiring, grounds, sensors and control modules.",
        "If something drains the battery overnight, we measure the draw and shut down circuits until we find it. Water in the wrong place is a common cause here, so tell us if it only happens after rain."],
  bring="When it happens: cold, hot, wet, after sitting. A phone video of an intermittent fault is worth ten descriptions.",
  makes=["bmw", "mercedes-benz", "jaguar"]),
}

src = (ROOT / "index.html").read_text()
def grab(tag):
    s = re.search(rf"<{tag}>.*?</{tag}>", src, re.S).group(0)
    s = s.replace('href="#top"', 'href="../"')
    return re.sub(r'(href|src)="(?!https?:|tel:|mailto:|\.\./)(?:\./)?([^"]*)"', r'\1="../\2"', s)
HEADER, FOOTER = grab("header"), grab("footer")
DRAFT = re.search(r'<p class="draft">.*?</p>', src).group(0)
esc = html.escape

def links(slugs, table):
    return "".join(f'<li><a href="../{s}/">{esc(table[s]["name"])}</a></li>' for s in slugs)

def page(slug, p, body, subject):
    photo = ""
    if p.get("photo"):
        n, w, h, alt = p["photo"]
        photo = f'\n    <figure><img src="../images/{n}.jpg" width="{w}" height="{h}" alt="{esc(alt)}"><figcaption>In the shop on Miller Road.</figcaption></figure>'
    mail = f"mailto:BIAR1226@gmail.com?subject={subject}"
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#7d858b">
<title>{esc(p["title"])} | Bainbridge Island Auto Repair</title>
<meta name="description" content="{esc(p["lead"])}">
<link rel="preload" href="../fonts/besley.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../style.css">
</head>
<body>
{DRAFT}

{HEADER}

<main>
  <section class="page-top wrap{" with-photo" if photo else ""}">
    <div>
      <h1>{esc(p["title"]).replace("Mercedes-Benz", '<span class="nowrap">Mercedes-Benz</span>')}</h1>
      <p class="lead">{esc(p["lead"])}</p>
      <div class="actions">
        <a class="button" href="{CALL}">Call 206-842-1067</a>
        <a href="{mail}">Email us about your car</a>
      </div>
    </div>{photo}
  </section>
{body}
</main>

{FOOTER}
</body>
</html>
'''
    d = ROOT / slug; d.mkdir(exist_ok=True); (d / "index.html").write_text(out)

def split(h2, intro, right, cls=""):
    intro = f"<p>{intro}</p>" if intro else ""
    return f'''
  <section class="split {cls}"><div class="wrap grid">
    <div class="intro"><h2>{h2}</h2>{intro}</div>
    <div>{right}</div>
  </div></section>'''
def notes(items):
    return '<div class="notes">' + "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in items) + "</div>"

for slug, p in MAKES.items():
    body = split("Known weak spots", "What these cars are known for, by age and engine. It’s a guide, not a diagnosis. Yours may have none of it.", notes(p["items"]), "doing")
    body += split("Where to start", "", f'<ul class="links">{links(p["see"], SERVICES)}</ul><p>Open recalls are repaired free by a dealer. <a href="https://www.nhtsa.gov/recalls">Check your VIN with NHTSA</a> before paying anyone, us included.</p>')
    page(slug, p, body, f"Question%20about%20my%20{'car' if ' ' in p['name'] else p['name']}")
for slug, p in SERVICES.items():
    body = split("Can I drive it?", "", notes(p["drive"]), "doing")
    body += split("What we do", "", "".join(f"<p>{esc(x)}</p>" for x in p["work"]) + f'<h3>What to tell us</h3><p>{esc(p["bring"])}</p><p>Every service comes with a 12-month warranty.</p>')
    body += split("See your make", "", f'<ul class="links">{links(p["makes"], MAKES)}</ul>', "tail")
    page(slug, p, body, "Question%20about%20my%20car")
print(len(MAKES) + len(SERVICES), "pages")
