import { runFollowUpSweep } from "../../../../lib/live-runner";
// Vercel Cron issues a GET carrying `Authorization: Bearer $CRON_SECRET`, so the
// sweep answers both verbs; SCHEDULER_SECRET stays valid for external schedulers.
const authorised=(request:Request)=>{const provided=request.headers.get("authorization")?.replace("Bearer ","");const accepted=[process.env.CRON_SECRET,process.env.SCHEDULER_SECRET].filter(Boolean);return Boolean(provided)&&accepted.includes(provided);};
async function sweep(request: Request) { if(!authorised(request))return Response.json({error:"Unauthorised scheduler request"},{status:401}); try{return Response.json({ok:true,...await runFollowUpSweep()});}catch{return Response.json({error:"The scheduled check could not complete safely. It will retry on the next run."},{status:503});} }
export const GET = sweep;
export const POST = sweep;
