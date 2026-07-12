---
tool: scrapling
check: test -x "$HOME/.local/bin/scrapling" && "$HOME/.local/bin/scrapling" extract --help >/dev/null
install: python3 -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)" && pipx install --force "scrapling[shell]" && "$HOME/.local/bin/scrapling" install
uninstall: "$HOME/.local/bin/scrapling" uninstall 2>/dev/null; pipx uninstall scrapling 2>/dev/null; rm -rf ~/.cache/ms-playwright ~/.cache/scrapling 2>/dev/null; true
startup_message: "Installing Scrapling via pipx (isolated venv) + Playwright browser engines + fingerprint deps. Requires Python 3.10+. This can take 5-10 minutes on slow links."
timeout: 900
dependencies:
  - tool: python3.10+
    check: python3 -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)"
    install: echo "Python 3.10 or newer is required. Install via your package manager (e.g. apt install python3.10) before retrying."
---
