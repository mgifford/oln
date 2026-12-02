/**
 * Cloudflare Worker entry point. The app itself (app.ts) uses only web-standard Request and
 * Response, so the same code can run on another platform with a small adapter.
 */
import { createApp } from './app.ts';
import type { Env } from './app.ts';

let app: ReturnType<typeof createApp> | undefined;
let appBase: string | undefined;

export default {
  fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    if (!app || appBase !== env.OLN_BASE_URL) {
      app = createApp({ env });
      appBase = env.OLN_BASE_URL;
    }
    return app.fetch(request, ctx);
  },
} satisfies ExportedHandler<Env>;
