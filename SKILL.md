---
name: page-scrape
description: "Scrape web page content using Scrapling CLI — HTTP GET/POST/PUT/DELETE, browser rendering, stealth anti-bot bypass, CSS selection, and AI-targeted extraction"
requires: {}
requires_approval: false
requires_root: never
category: tools
---

Fetch and extract content from web pages using the Scrapling CLI (`scrapling extract`). Supports HTTP request modes (`get`/`post`/`put`/`delete`), full browser rendering (`fetch`), and stealth anti-bot bypass (`stealthy-fetch`). Output format is auto-detected by file extension: `.html`, `.md`, or `.txt`.

## Parameters
- `url` (required, string) — target URL to scrape
- `output` (required, string) — file path for output; extension picks format: `.html`, `.md`, `.txt`
- `method` (optional, string) — HTTP method when not using browser modes: `get` (default), `post`, `put`, `delete`
- `css_selector` (optional, string) — CSS selector to extract only matching elements
- `headers` (optional, array) — list of HTTP header strings in `"Key: Value"` form. Accepts a JSON list, or a newline / pipe (`|`) delimited string. Do NOT use commas — header values may contain commas
- `cookies` (optional, string) — cookies in `"name=value; name2=value2"` form
- `params` (optional, array) — query string params; list of `"key=value"` strings (or newline/pipe-delimited string)
- `data` (optional, string) — request body form data (POST/PUT) in `"key=value&key2=value2"` form
- `json_body` (optional, string) — JSON-encoded request body string (POST/PUT)
- `timeout` (optional, integer, default: 30) — request timeout in seconds
- `proxy` (optional, string) — proxy URL `"http://user:pass@host:port"`
- `impersonate` (optional, string) — browser TLS fingerprint to impersonate (HTTP modes only): `chrome`, `firefox`, etc.
- `follow_redirects` (optional, boolean, default: true) — follow HTTP redirects (HTTP modes only)
- `stealthy_headers` (optional, boolean, default: true) — inject realistic browser headers (HTTP modes only)
- `no_verify` (optional, boolean, default: false) — disable SSL certificate verification (HTTP modes only)
- `browser_fetch` (optional, boolean, default: false) — use full browser rendering via DynamicFetcher (`fetch`)
- `stealthy` (optional, boolean, default: false) — use StealthyFetcher with anti-bot bypass (`stealthy-fetch`); takes precedence over `browser_fetch`
- `ai_targeted` (optional, boolean, default: false) — extract only the main content body, strip hidden elements
- `headless` (optional, boolean, default: true) — run browser headless (browser modes only)
- `disable_resources` (optional, boolean, default: false) — block images/fonts/media for speed (browser modes only)
- `network_idle` (optional, boolean, default: false) — wait for network idle before extracting (browser modes only)
- `wait` (optional, integer) — extra wait in milliseconds after page load (browser modes only)
- `wait_selector` (optional, string) — wait until this CSS selector appears (browser modes only)
- `locale` (optional, string) — browser locale, e.g. `"en-US"` (browser modes only)
- `real_chrome` (optional, boolean, default: false) — use the real installed Chrome rather than Playwright Chromium (browser modes only)
- `dns_over_https` (optional, boolean, default: false) — enable DNS over HTTPS in the browser (browser modes only)
- `block_ads` (optional, boolean, default: false) — block ads via uBlock (browser modes only)
- `solve_cloudflare` (optional, boolean, default: false) — attempt to solve Cloudflare Turnstile (stealthy mode only)
- `block_webrtc` (optional, boolean, default: false) — block WebRTC to prevent IP leaks (stealthy mode only)
- `allow_webgl` (optional, boolean, default: true) — allow WebGL fingerprinting surface (stealthy mode only)
- `hide_canvas` (optional, boolean, default: false) — randomize canvas fingerprint (stealthy mode only)
- `max_chars` (optional, integer, default: 8000) — max characters of file content returned inline; rest stays on disk

## Returns
String containing the (possibly truncated) scraped content. On truncation, the full file path is included in the response so the caller can re-read the file.

## Notes
- Requires Python 3.10+ and Scrapling installed via INSTALL.md (`pip install "scrapling[shell]" && scrapling install`).
- `impersonate`, `no_verify`, `follow_redirects`, `stealthy_headers`, `data`, `json_body`, `params` are HTTP-only. Browser-mode flags (`headless`, `wait`, etc.) are ignored in HTTP modes, and HTTP-only flags are ignored in browser modes.
- `stealthy=true` takes precedence over `browser_fetch=true`.
- For large pages prefer `css_selector` and/or `ai_targeted` to reduce output volume.
- Output file parent directory is created automatically if missing.
