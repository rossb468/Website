// Makes come from the shop's AAA Approved Auto Repair listing.
const MAKES = "Acura|Alfa Romeo|Aston Martin|Audi|Bentley|Bertone|BMW|Buick|Cadillac|Chevrolet|Chrysler|Daewoo|Daihatsu|DeLorean|Dodge|Eagle|Ferrari|Fiat|Ford|Geo|GMC|Honda|Hummer|Hyundai|Infiniti|International|Isuzu|Jaguar|Jeep|Kia|Lamborghini|Land Rover|Lexus|Lincoln|Lotus|Maserati|Mazda|Mercedes-Benz|Mercury|Merkur|MG|Mitsubishi|Nissan|Oldsmobile|Panoz|Plymouth|Pontiac|Porsche|Rambler|Renault|Rolls-Royce|Saab|Saturn|Shelby|Subaru|Suzuki|Toyota|Triumph|Volkswagen|Volvo|Yugo".split("|");
const SPECIALTY = new Set(["Audi", "BMW", "Jaguar", "Mercedes-Benz", "Porsche", "Volkswagen"]);
const ALIASES = { chevy: "Chevrolet", vw: "Volkswagen", benz: "Mercedes-Benz", merc: "Mercedes-Benz", bimmer: "BMW", beemer: "BMW", beamer: "BMW", datsun: "Nissan", "range rover": "Land Rover", landrover: "Land Rover", amc: "Rambler", olds: "Oldsmobile", caddy: "Cadillac", jag: "Jaguar", alfa: "Alfa Romeo", rolls: "Rolls-Royce" };
const NOTES = {
  "Mercedes-Benz": "Yes. Keith is a factory-trained Mercedes-Benz technician.",
  "BMW": "Yes. Keith has extensive BMW dealership training.",
};
const EMAIL = "BIAR1226@gmail.com";

const input = document.querySelector("#make");
const says = document.querySelector("#says");
const mail = document.querySelector("#mail");
const list = document.querySelector("#makes");
const norm = s => s.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();

list.replaceChildren(...MAKES.map(make => {
  const li = document.createElement("li");
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = make;
  b.setAttribute("aria-pressed", "false");
  if (SPECIALTY.has(make)) b.className = "specialty";
  b.addEventListener("click", () => { input.value = make; update(); input.scrollIntoView({ block: "center" }); });
  li.append(b);
  return li;
}));
const buttons = [...list.querySelectorAll("button")];

// "2004 Volvo wagon" and "chevy truck" should both work, so look for a make inside what was typed.
function find(q) {
  const padded = ` ${q} `;
  const alias = Object.keys(ALIASES).find(a => padded.includes(` ${a} `));
  if (alias) return [ALIASES[alias]];
  const whole = MAKES.filter(m => padded.includes(` ${norm(m)} `));
  if (whole.length) return whole;
  return MAKES.filter(m => norm(m).startsWith(q) || norm(m).split(" ").some(w => w.length > 2 && padded.includes(` ${w} `)));
}

function update() {
  const typed = input.value.trim();
  const q = norm(typed);
  const hits = q ? find(q) : [];
  const one = hits.length === 1 ? hits[0] : null;
  buttons.forEach(b => {
    b.classList.toggle("off", hits.length > 0 && !hits.includes(b.textContent));
    b.setAttribute("aria-pressed", String(b.textContent === one));
  });
  if (!q) says.textContent = "Tell us, and we’ll tell you if we work on it.";
  else if (one) says.textContent = NOTES[one] || (SPECIALTY.has(one) ? `Yes. ${one} is one of our specialties.` : `Yes, we work on ${one}.`);
  else if (hits.length) says.textContent = `${hits.slice(0, 4).join(", ")}? Yes to ${hits.length === 2 ? "both" : "all of them"}.`;
  else says.textContent = "That one isn’t on our list. Call and ask.";
  mail.textContent = one ? `Email us about your ${one}` : "Email us about your car";
  mail.href = `mailto:${EMAIL}?subject=${encodeURIComponent(one ? `Question about my ${typed.length > one.length ? typed : one}` : "Question about my car")}`;
}
input.addEventListener("input", update);
update();
