// Kabir One Bot checklist API (Cloudflare Pages advanced mode).
// Same-origin Bot endpoint; storage/notification stays on the existing
// company form backend, with a separate Bot form_type/source record.
const UPSTREAM = "https://hub.kabirgrowthformula.com/api/form-submit";
const ALLOWED_INTERESTS = new Set([
  "Broker verification",
  "Risk discipline",
  "Partner waitlist",
]);
const rateBuckets = new Map();

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    },
  });
}

function clean(value, max) {
  return String(value ?? "").trim().slice(0, max);
}

function originAllowed(request) {
  const origin = request.headers.get("Origin");
  if (!origin) return true; // Non-browser health/test clients; validation still applies.
  try {
    const originUrl = new URL(origin);
    const requestUrl = new URL(request.url);
    return (
      originUrl.host === requestUrl.host ||
      originUrl.hostname === "kabir-one-bot.pages.dev" ||
      originUrl.hostname.endsWith(".kabir-one-bot.pages.dev")
    );
  } catch {
    return false;
  }
}

async function rateLimited(request) {
  const ip = request.headers.get("CF-Connecting-IP") || "local-test";
  const digest = await crypto.subtle.digest(
    "SHA-256",
    new TextEncoder().encode(ip),
  );
  const key = [...new Uint8Array(digest)]
    .slice(0, 12)
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
  const now = Date.now();
  const hourAgo = now - 60 * 60 * 1000;
  const hits = (rateBuckets.get(key) || []).filter((t) => t > hourAgo);
  if (hits.length >= 5) return true;
  hits.push(now);
  rateBuckets.set(key, hits);
  return false;
}

async function handleChecklist(request) {
  if (request.method !== "POST") {
    return json({ ok: false, error: "method_not_allowed" }, 405);
  }
  if (!originAllowed(request)) {
    return json({ ok: false, error: "origin_not_allowed" }, 403);
  }
  const length = Number(request.headers.get("Content-Length") || 0);
  if (length > 8192) {
    return json({ ok: false, error: "payload_too_large" }, 413);
  }

  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false, error: "invalid_json" }, 400);
  }

  // Honeypot: bots get a generic success-shaped response, but nothing is saved.
  if (clean(data.company, 100)) {
    return json({ ok: true, reference: "BOT-CHECK-RECEIVED" });
  }

  const startedAt = Number(data.started_at || 0);
  if (!startedAt || Date.now() - startedAt < 3000) {
    return json({ ok: false, error: "please_wait_and_try_again" }, 429);
  }
  if (await rateLimited(request)) {
    return json({ ok: false, error: "rate_limit" }, 429);
  }

  const name = clean(data.name, 100);
  const contact = clean(data.contact, 160);
  const country = clean(data.country, 40);
  const interest = clean(data.interest, 60);
  const isTest = data.test === true;

  if (country === "India") {
    return json(
      {
        ok: false,
        error: "india_closed",
        message:
          "India registration, onboarding, payment, trading and ads are closed.",
      },
      403,
    );
  }
  if (!name || !contact || !["Kenya", "Other"].includes(country)) {
    return json({ ok: false, error: "missing_or_invalid_fields" }, 400);
  }
  if (!ALLOWED_INTERESTS.has(interest) || data.consent !== true) {
    return json({ ok: false, error: "consent_or_interest_required" }, 400);
  }
  const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contact);
  const phoneOk = /^\+?[0-9][0-9\s()-]{6,24}$/.test(contact);
  if (!emailOk && !phoneOk) {
    return json({ ok: false, error: "invalid_contact" }, 400);
  }

  const upstreamPayload = {
    form_type: "kabir-one-bot-kenya-checklist",
    page: "/kenya-checklist",
    fields: {
      source: "kabir-one-bot-kenya-checklist",
      venture: "Kabir One Bot",
      record_status: isTest
        ? "TEST — internal verification, not a customer lead"
        : "Customer enquiry",
      name,
      contact,
      country,
      interest,
      consent:
        "Education only — no live trading, payment, account opening, tip, or profit promise.",
      checklist_request: "Kenya Broker Verification Checklist — Free Education Copy",
      support_mail: "support@kabirgrowthformula.com",
      info_mail: "info@kabirgrowthformula.com",
    },
  };

  let upstream;
  try {
    upstream = await fetch(UPSTREAM, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(upstreamPayload),
      signal: AbortSignal.timeout(30000),
    });
  } catch {
    return json({ ok: false, error: "backend_unavailable" }, 502);
  }

  const result = await upstream.json().catch(() => ({}));
  const reference = result.id || result.reference || result.reference_id;
  if (!upstream.ok || result.ok !== true || !reference) {
    return json({ ok: false, error: "backend_save_failed" }, 502);
  }

  return json({
    ok: true,
    reference: String(reference),
    notification_status:
      result.mail_status || result.notification_status || "backend_record_saved",
    checklist_url: "/#free-checklist",
    delivery:
      "Checklist steps are available on this page; support team will send a copy to the contact provided.",
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/checklist") {
      return handleChecklist(request);
    }
    if (url.pathname.startsWith("/api/")) {
      return json({ ok: false, error: "not_found" }, 404);
    }
    return env.ASSETS.fetch(request);
  },
};
