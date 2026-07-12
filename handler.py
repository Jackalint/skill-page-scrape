import subprocess
import os
import re
import shutil

from modules.log_bridge import log_error, log_warn, log_info


_VALID_EXTS = (".html", ".md", ".txt")
_HTTP_METHODS = ("get", "post", "put", "delete")

# Resolve the scrapling CLI once at import. pipx installs the entry point at
# ~/.local/bin/scrapling, which is on PATH for the OpenWar user under normal
# Ubuntu shell setup but may not be inherited by OpenWar's subprocess env.
_SCRAPLING_BIN = (
    shutil.which("scrapling")
    or os.path.expanduser("~/.local/bin/scrapling")
)


def _as_bool(value, default=False):
    if isinstance(value, bool):
        return value
    if value is None:
        return default
    if isinstance(value, (int, float)):
        return bool(value)
    return str(value).strip().lower() in ("true", "1", "yes", "on")


def _as_list(value):
    """Accept a JSON-style list, or a string delimited by newlines or pipes.

    Commas are intentionally NOT used as a delimiter because HTTP header values
    and query parameters can legitimately contain commas.
    """
    if value is None or value == "":
        return []
    if isinstance(value, (list, tuple)):
        return [str(x).strip() for x in value if str(x).strip()]
    s = str(value)
    parts = re.split(r"[\n|]+", s)
    return [p.strip() for p in parts if p.strip()]


def _as_int(value, default):
    try:
        n = int(value)
        return n
    except (TypeError, ValueError):
        return default


def handle_page_scrape(args):
    url = args.get("url", "")
    output = args.get("output", "")

    if not url:
        return "Error: 'url' parameter is required"
    if not output:
        return "Error: 'output' parameter is required"

    ext = os.path.splitext(output)[1].lower()
    if ext not in _VALID_EXTS:
        return (
            f"Error: 'output' extension must be one of {_VALID_EXTS}; got '{ext}'."
        )

    # Ensure parent dir exists
    parent = os.path.dirname(os.path.abspath(output))
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError as e:
            return f"Error: could not create output directory '{parent}': {e}"

    css_selector = args.get("css_selector", "")
    headers = _as_list(args.get("headers", ""))
    cookies = args.get("cookies", "")
    params = _as_list(args.get("params", ""))
    data = args.get("data", "")
    json_body = args.get("json_body", "")
    timeout = _as_int(args.get("timeout", 30), 30)
    proxy = args.get("proxy", "")
    impersonate = args.get("impersonate", "")

    browser_fetch = _as_bool(args.get("browser_fetch"), False)
    stealthy = _as_bool(args.get("stealthy"), False)
    ai_targeted = _as_bool(args.get("ai_targeted"), False)

    follow_redirects = _as_bool(args.get("follow_redirects"), True)
    stealthy_headers = _as_bool(args.get("stealthy_headers"), True)
    no_verify = _as_bool(args.get("no_verify"), False)

    # Browser-mode flags
    headless = _as_bool(args.get("headless"), True)
    disable_resources = _as_bool(args.get("disable_resources"), False)
    network_idle = _as_bool(args.get("network_idle"), False)
    wait_ms = args.get("wait")
    wait_selector = args.get("wait_selector", "")
    locale = args.get("locale", "")
    real_chrome = _as_bool(args.get("real_chrome"), False)
    dns_over_https = _as_bool(args.get("dns_over_https"), False)
    block_ads = _as_bool(args.get("block_ads"), False)

    # Stealthy-only flags
    solve_cloudflare = _as_bool(args.get("solve_cloudflare"), False)
    block_webrtc = _as_bool(args.get("block_webrtc"), False)
    allow_webgl = _as_bool(args.get("allow_webgl"), True)
    hide_canvas = _as_bool(args.get("hide_canvas"), False)

    max_chars = _as_int(args.get("max_chars", 8000), 8000)
    if max_chars <= 0:
        max_chars = 8000

    # Pick subcommand
    if stealthy and browser_fetch:
        log_warn("page-scrape: both browser_fetch and stealthy set; using stealthy-fetch")
    if stealthy:
        sub = "stealthy-fetch"
    elif browser_fetch:
        sub = "fetch"
    else:
        method = str(args.get("method", "get")).strip().lower() or "get"
        if method not in _HTTP_METHODS:
            return f"Error: 'method' must be one of {_HTTP_METHODS}; got '{method}'."
        sub = method

    is_http = sub in _HTTP_METHODS
    is_browser = sub in ("fetch", "stealthy-fetch")

    cmd = [_SCRAPLING_BIN, "extract", sub, url, output]

    # Common options
    if css_selector:
        cmd.extend(["-s", css_selector])
    for h in headers:
        if ":" in h:
            cmd.extend(["-H", h])
        else:
            log_warn("page-scrape: skipping malformed header (no ':')", extra={"header": h[:100]})
    if cookies:
        cmd.extend(["--cookies", cookies])
    if timeout:
        cmd.extend(["--timeout", str(timeout)])
    if proxy:
        cmd.extend(["--proxy", proxy])
    if ai_targeted:
        cmd.append("--ai-targeted")

    # HTTP-only options
    if is_http:
        for p in params:
            cmd.extend(["-p", p])
        if data and sub in ("post", "put"):
            cmd.extend(["-d", str(data)])
        if json_body and sub in ("post", "put"):
            cmd.extend(["-j", str(json_body)])
        if impersonate:
            cmd.extend(["--impersonate", impersonate])
        cmd.append("--follow-redirects" if follow_redirects else "--no-follow-redirects")
        if stealthy_headers:
            cmd.append("--stealthy-headers")
        if no_verify:
            cmd.append("--no-verify")
    else:
        # Browser modes — warn on misuse of HTTP-only params
        if impersonate:
            log_warn("page-scrape: 'impersonate' ignored in browser mode", extra={"mode": sub})
        if no_verify:
            log_warn("page-scrape: 'no_verify' ignored in browser mode", extra={"mode": sub})
        if data or json_body or params:
            log_warn("page-scrape: request body/params ignored in browser mode", extra={"mode": sub})

    # Browser-mode options
    if is_browser:
        cmd.append("--headless" if headless else "--no-headless")
        if disable_resources:
            cmd.append("--disable-resources")
        if network_idle:
            cmd.append("--network-idle")
        if wait_ms is not None and wait_ms != "":
            cmd.extend(["--wait", str(_as_int(wait_ms, 0))])
        if wait_selector:
            cmd.extend(["--wait-selector", wait_selector])
        if locale:
            cmd.extend(["--locale", locale])
        if real_chrome:
            cmd.append("--real-chrome")
        if dns_over_https:
            cmd.append("--dns-over-https")
        if block_ads:
            cmd.append("--block-ads")

    # Stealthy-only options
    if sub == "stealthy-fetch":
        if solve_cloudflare:
            cmd.append("--solve-cloudflare")
        if block_webrtc:
            cmd.append("--block-webrtc")
        if allow_webgl:
            cmd.append("--allow-webgl")
        if hide_canvas:
            cmd.append("--hide-canvas")

    exec_timeout = max(120, timeout + 60)

    try:
        log_info(f"Scraping URL: {url} (mode: {sub})")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=exec_timeout,
        )

        stderr = result.stderr.strip()
        stdout = result.stdout.strip()

        if result.returncode != 0:
            error_msg = stderr or stdout or f"exit code {result.returncode}"
            log_error("scrapling extract failed", extra={
                "url": url,
                "stderr": error_msg[:500],
                "returncode": result.returncode,
            })
            return f"Error: Scrape failed.\n{error_msg}"

        if os.path.exists(output):
            try:
                with open(output, "r", encoding="utf-8") as f:
                    content = f.read()
                if content:
                    if len(content) > max_chars:
                        log_info(f"Truncating output ({len(content)} chars) for {url}")
                        return content[:max_chars] + "\n\n... [truncated — full output at: " + output + "]"
                    return content
            except (OSError, PermissionError, UnicodeDecodeError) as e:
                log_error("Failed to read scraped output file", exception=e,
                          extra={"output": output})
                return f"Error: Could not read output file: {output}"

        if stdout:
            return stdout

        if stderr:
            log_warn("scrapling produced only stderr output", extra={"stderr": stderr[:200]})
            return f"(scrape completed, see output at: {output})\n--- stderr ---\n{stderr}"

        return f"Scrape completed. Output written to: {output}"

    except subprocess.TimeoutExpired:
        log_error("scrapling timed out", extra={"url": url, "timeout": exec_timeout})
        return f"Error: Scrape timed out after {exec_timeout} seconds."
    except FileNotFoundError:
        return (
            "Error: Scrapling not found. Install via Configuration Manager → "
            "Configure Tools → page-scrape, or by hand: "
            "pipx install \"scrapling[shell]\" && ~/.local/bin/scrapling install"
        )
    except Exception as e:
        log_error("page-scrape handler failed", exception=e, extra={"url": url})
        return f"Error running scrapling: {e}"
