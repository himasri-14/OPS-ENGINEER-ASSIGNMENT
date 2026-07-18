export type MoveBrief = { caseId: string; origin: string; destination: string; moveDate: string; pickupWindow: string; householdSize: string; volume: string; packing: boolean; insurance: boolean; specialItems: string[]; originAccess: string; destinationAccess: string; parking: string; owner: string; status?: "Draft" | "Ready" };
export type Vendor = { id: string; name: string; email: string; cities: string[]; intercity: boolean; packing: boolean; insurance: boolean; special: string[]; capacity: string[]; slaHours: number; };

// The addresses below use the RFC 2606 reserved .example TLD and can never
// receive mail. Setting DEMO_VENDOR_EMAIL redirects every vendor to one real
// inbox so a demo can exercise the true Gmail send and reply path without
// emailing strangers; correlation tokens stay distinct per vendor, so replies
// are still matched to the right RFQ. Unset, the directory is used as written.
const demoRecipient = process.env.DEMO_VENDOR_EMAIL;

const directory: Vendor[] = [
  { id: "V01", name: "Atlas Relocations", email: "rfq@atlasrelocations.example", cities: ["Bengaluru", "Pune", "Mumbai", "Hyderabad"], intercity: true, packing: true, insurance: true, special: ["fragile", "piano", "art"], capacity: ["1BHK", "2BHK", "3BHK"], slaHours: 8 },
  { id: "V02", name: "SwiftCrate Logistics", email: "quotes@swiftcrate.example", cities: ["Bengaluru", "Pune", "Chennai"], intercity: true, packing: true, insurance: true, special: ["fragile", "appliances"], capacity: ["1BHK", "2BHK"], slaHours: 12 },
  { id: "V03", name: "MoveMint Premium", email: "ops@movemint.example", cities: ["Bengaluru", "Pune", "Mumbai"], intercity: true, packing: true, insurance: true, special: ["fragile", "art", "appliances"], capacity: ["1BHK", "2BHK", "3BHK"], slaHours: 6 },
  { id: "V04", name: "Neighbourhood Movers", email: "dispatch@neighbourhood.example", cities: ["Bengaluru"], intercity: false, packing: true, insurance: false, special: ["appliances"], capacity: ["1BHK", "2BHK"], slaHours: 4 },
  { id: "V05", name: "SafeStack Transport", email: "bookings@safestack.example", cities: ["Bengaluru", "Pune"], intercity: true, packing: true, insurance: true, special: ["appliances"], capacity: ["1BHK", "2BHK"], slaHours: 16 },
  { id: "V06", name: "Piano Lane", email: "hello@pianolane.example", cities: ["Mumbai", "Pune"], intercity: true, packing: false, insurance: true, special: ["piano"], capacity: ["1BHK"], slaHours: 24 },
];

export const vendors: Vendor[] = demoRecipient ? directory.map((vendor) => ({ ...vendor, email: demoRecipient })) : directory;

export const ist = (iso: string) => new Intl.DateTimeFormat("en-IN", { timeZone: "Asia/Kolkata", day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit", hour12: true }).format(new Date(iso));
export const tokenFor = (moveId: string, vendorId: string) => `[QM-RFQ-${moveId}-${vendorId}]`;
export const isEmail = (value: string) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
export const isIntercity = (brief: MoveBrief) => brief.origin.trim().toLowerCase() !== brief.destination.trim().toLowerCase();

export function validateMove(brief: MoveBrief, now = new Date()): string[] {
  const required: (keyof MoveBrief)[] = ["caseId", "origin", "destination", "moveDate", "pickupWindow", "householdSize", "volume", "owner"];
  const missing = required.filter((key) => !String(brief[key] || "").trim()).map((key) => `${key} is required`);
  if (brief.moveDate && new Date(`${brief.moveDate}T00:00:00Z`) < new Date(now.toISOString().slice(0, 10))) missing.push("move date cannot be in the past");
  return missing;
}

export function matchVendors(brief: MoveBrief, directory = vendors) {
  return directory.map((vendor) => {
    const failures: string[] = [];
    if (!vendor.cities.includes(brief.origin) || !vendor.cities.includes(brief.destination)) failures.push("does not cover the required route");
    if (isIntercity(brief) && !vendor.intercity) failures.push("local-only vendor cannot serve an intercity move");
    if (brief.packing && !vendor.packing) failures.push("does not provide packing");
    if (brief.insurance && !vendor.insurance) failures.push("does not provide transit insurance");
    const absent = brief.specialItems.filter((item) => !vendor.special.includes(item));
    if (absent.length) failures.push(`cannot handle special item: ${absent.join(", ")}`);
    if (!vendor.capacity.includes(brief.householdSize)) failures.push(`capacity does not support ${brief.householdSize}`);
    const why = `Covers ${brief.origin} to ${brief.destination}; ${vendor.slaHours}h quote SLA; ${vendor.packing ? "packing" : "no packing"}; ${vendor.insurance ? "insured" : "not insured"}.`;
    return { vendor, eligible: failures.length === 0, reason: failures.length ? failures.join("; ") : why };
  });
}

export function rfqBody(brief: MoveBrief, vendor: Vendor, moveId: string, deadline: string) {
  const token = tokenFor(moveId, vendor.id);
  return { subject: `${token} Quote request: ${brief.origin} to ${brief.destination} on ${brief.moveDate}`, token, body: `Hello ${vendor.name},\n\nQuickMove requests a quote for ${brief.origin} to ${brief.destination} on ${brief.moveDate} (${brief.pickupWindow}).\n\nHousehold: ${brief.householdSize}; estimated volume: ${brief.volume}.\nPacking: ${brief.packing ? "Required" : "Not required"}. Transit insurance: ${brief.insurance ? "Required" : "Not required"}.\nSpecial items: ${brief.specialItems.length ? brief.specialItems.join(", ") : "None"}.\nOrigin access: ${brief.originAccess}. Destination access: ${brief.destinationAccess}.\nParking/loading: ${brief.parking}.\n\nPlease reply with all-inclusive price, earliest pickup, delivery estimate, insurance terms, exclusions, and any access requirements by ${ist(deadline)}.\n\nRegards,\nQuickMove Operations` };
}
