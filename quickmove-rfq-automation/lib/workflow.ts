import { isEmail, rfqBody, tokenFor, type MoveBrief, type Vendor } from "./domain";

export type Rfq = { id: string; moveId: string; vendor: Vendor; token: string; status: "Draft" | "Sent" | "Send failed" | "Reply received" | "Follow-up sent" | "Escalation required"; sentAt?: string; deadline: string; finalDeadline: string; followUpAt?: string; threadId?: string; sheetSynced?: boolean; notes?: string[] };
export type Activity = { at: string; type: string; message: string; rfqId?: string };
export interface MailAdapter { send(input: { to: string; subject: string; body: string; threadId?: string }): Promise<{ threadId: string }>; findReply(input: { token: string; vendorEmail: string; sentAt: string }): Promise<boolean>; }
export interface SheetAdapter { createTracker(name: string): Promise<{ id: string; url: string }>; append(sheetId: string, tab: "Moves" | "RFQs" | "Vendors" | "Activity", row: Record<string, string>): Promise<void>; }

export function makeRfqs(moveId: string, brief: MoveBrief, selected: Vendor[], now: Date) {
  return selected.map((vendor) => ({ id: `${moveId}-${vendor.id}`, moveId, vendor, token: tokenFor(moveId, vendor.id), status: "Draft" as const, deadline: new Date(now.getTime() + vendor.slaHours * 3600000).toISOString(), finalDeadline: new Date(now.getTime() + (vendor.slaHours + 12) * 3600000).toISOString(), notes: [] }));
}

export async function confirmAndSend(input: { brief: MoveBrief; rfqs: Rfq[]; confirmed: boolean; now: Date; mail: MailAdapter; sheets: SheetAdapter; sheetId: string; activity: Activity[] }) {
  if (!input.confirmed) throw new Error("Explicit confirmation is required before RFQs are sent.");
  const result: Rfq[] = [];
  for (const rfq of input.rfqs) {
    if (rfq.status === "Sent" || rfq.status === "Reply received" || rfq.status === "Follow-up sent") { result.push(rfq); continue; }
    if (!isEmail(rfq.vendor.email)) { result.push({ ...rfq, status: "Send failed", notes: [...(rfq.notes || []), "Malformed recipient blocked before send"] }); continue; }
    try {
      const message = rfqBody(input.brief, rfq.vendor, rfq.moveId, rfq.deadline);
      const sent = await input.mail.send({ to: rfq.vendor.email, subject: message.subject, body: message.body });
      const next = { ...rfq, status: "Sent" as const, sentAt: input.now.toISOString(), threadId: sent.threadId, sheetSynced: true };
      await input.sheets.append(input.sheetId, "RFQs", { "Move ID": rfq.moveId, Vendor: rfq.vendor.name, "Vendor email": rfq.vendor.email, Route: `${input.brief.origin} → ${input.brief.destination}`, "Move date": input.brief.moveDate, "Sent time": next.sentAt, "Response deadline": rfq.deadline, "Gmail thread link": `thread/${sent.threadId}`, Status: next.status, "Follow-up status": "Not due", "Next action": "Wait for quote", Owner: input.brief.owner, Notes: "" });
      input.activity.push({ at: input.now.toISOString(), type: "RFQ sent", message: `RFQ sent to ${rfq.vendor.name}`, rfqId: rfq.id }); result.push(next);
    } catch (error) { result.push({ ...rfq, status: "Send failed", notes: [...(rfq.notes || []), error instanceof Error ? error.message : "Send failed"] }); input.activity.push({ at: input.now.toISOString(), type: "Send failed", message: `RFQ to ${rfq.vendor.name} failed`, rfqId: rfq.id }); }
  } return result;
}

export async function sweep(rfqs: Rfq[], now: Date, mail: MailAdapter, activity: Activity[]) {
  const updated: Rfq[] = [];
  for (const rfq of rfqs) {
    if (!["Sent", "Follow-up sent"].includes(rfq.status) || !rfq.sentAt) { updated.push(rfq); continue; }
    const replied = await mail.findReply({ token: rfq.token, vendorEmail: rfq.vendor.email, sentAt: rfq.sentAt });
    if (replied) { updated.push({ ...rfq, status: "Reply received" }); activity.push({ at: now.toISOString(), type: "Reply received", message: `${rfq.vendor.name} replied`, rfqId: rfq.id }); continue; }
    if (now.toISOString() >= rfq.finalDeadline && rfq.status === "Follow-up sent") { updated.push({ ...rfq, status: "Escalation required" }); activity.push({ at: now.toISOString(), type: "Escalation required", message: `${rfq.vendor.name} missed the final deadline`, rfqId: rfq.id }); continue; }
    if (now.toISOString() >= rfq.deadline && rfq.status === "Sent") { const sent = await mail.send({ to: rfq.vendor.email, subject: `Follow-up ${rfq.token}`, body: `Hello ${rfq.vendor.name}, please share your quote today.`, threadId: rfq.threadId }); updated.push({ ...rfq, status: "Follow-up sent", followUpAt: now.toISOString(), threadId: sent.threadId }); activity.push({ at: now.toISOString(), type: "Follow-up sent", message: `One follow-up sent to ${rfq.vendor.name}`, rfqId: rfq.id }); continue; }
    updated.push(rfq);
  } return updated;
}
