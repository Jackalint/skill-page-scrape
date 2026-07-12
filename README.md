<div align="center">

# `page-scrape`

### Page-Scrape

_Scrape web page content using Scrapling CLI — HTTP GET/POST/PUT/DELETE, browser rendering, stealth anti-bot bypass, CSS selection, and AI-targeted extraction_

[![MITRE ATT&CK](https://img.shields.io/static/v1?label=MITRE+ATT%26CK&message=Reconnaissance&color=e63946&style=for-the-badge)](https://attack.mitre.org/tactics/TA0043/) ![approval](https://img.shields.io/static/v1?label=approval&message=not+required&color=success&style=for-the-badge) ![root](https://img.shields.io/static/v1?label=root&message=never&color=success&style=for-the-badge)

</div>

---

## Overview

Fetch and extract content from web pages using the Scrapling CLI (`scrapling extract`). Supports HTTP request modes (`get`/`post`/`put`/`delete`), full browser rendering (`fetch`), and stealth anti-bot bypass (`stealthy-fetch`). Output format is auto-detected by file extension: `.html`, `.md`, or `.txt`.

## At a Glance

| Property | Value |
| :--- | :--- |
| **MITRE ATT&CK Tactic** | [Reconnaissance](https://attack.mitre.org/tactics/TA0043/) (`TA0043`) |
| **Requires Approval** | No |
| **Requires Root** | Never |
| **Install Timeout** | `900s` |

## Installation

<details open>
<summary><b>&nbsp;Install</b></summary>

```bash
python3 -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)" && pipx install --force "scrapling[shell]" && "$HOME/.local/bin/scrapling" install
```

</details>

<details>
<summary><b>&nbsp;Verify installation</b></summary>

```bash
test -x "$HOME/.local/bin/scrapling" && "$HOME/.local/bin/scrapling" extract --help >/dev/null
```

</details>

<details>
<summary><b>&nbsp;Uninstall</b></summary>

```bash
"$HOME/.local/bin/scrapling" uninstall 2>/dev/null; pipx uninstall scrapling 2>/dev/null; rm -rf ~/.cache/ms-playwright ~/.cache/scrapling 2>/dev/null; true
```

</details>

<details>
<summary><b>&nbsp;Optional dependencies</b></summary>

**python3.10+**

```bash
echo "Python 3.10 or newer is required. Install via your package manager (e.g. apt install python3.10) before retrying."
```

</details>

> [!NOTE]
> Installing Scrapling via pipx (isolated venv) + Playwright browser engines + fingerprint deps. Requires Python 3.10+. This can take 5-10 minutes on slow links.

## Documentation

| File | Contents |
| :--- | :--- |
| [`SKILL.md`](SKILL.md) | Parameter reference, returns, examples, edge cases |
| [`INSTALL.md`](INSTALL.md) | Install / uninstall pipeline |
| [`handler.py`](handler.py) | Python implementation |

---

<div align="center">

<sub>Part of the <b>OpenWar</b> <code>skills/tools</code> collection</sub>

</div>
