import { consumeOAuthState, runtime } from "./live-store";
// Safari refuses Secure cookies over http://localhost, which would break the
// local Google connection, so the flag is set only where the app is served over TLS.
export const cookie=(id:string)=>`qm_connection=${id}; Path=/; HttpOnly;${process.env.NODE_ENV==="production"?" Secure;":""} SameSite=Lax; Max-Age=2592000`;
export const session=(request:Request)=>request.headers.get("cookie")?.match(/(?:^|; )qm_connection=([^;]+)/)?.[1]||null;
export const requireSession=(request:Request)=>{const id=session(request);if(!id)throw new Error("Connect Google to begin");return id};
export { consumeOAuthState, runtime };
