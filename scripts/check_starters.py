"""Pass/fail check of this repo: copy each starter to a temp folder and run it the way a new project would.

  pip install -r requirements.txt
  python scripts/check_starters.py

Exit 0 when everything passes; exit 1 with one line `FAILED: <named failure>` otherwise. The npm and PyPI
registries must be reachable. Takes a few minutes.
"""
from __future__ import annotations

import http.client
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
ADDONS = WEB / "addons"
PYTHON = ROOT / "python"

QUICK_TIMEOUT_S = 60
STEP_TIMEOUT_S = 900
SERVER_START_TIMEOUT_S = 60
REQUEST_TIMEOUT_S = 15

SECRET = re.compile(
    r"sk-[\w-]{16,}|[srp]k_(?:live|test)_\w{8,}|whsec_\w{8,}|gh[pousr]_\w{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}"
    r"|eyJ[\w-]{15,}\.|-----BEGIN [A-Z ]*PRIVATE KEY|://[^\s:/@]+:[^\s@/]{8,}@"
    r"|(?:secret|token|password|api_?key)\w*[\"']?\s*[:=]\s*[\"'][\w+/=-]{16,}[\"']",
    re.IGNORECASE,
)
PRODUCT = re.compile(r"certify|tarive|cashcow|augur|telefi", re.IGNORECASE)
ENV_NAME_ONLY = re.compile(r"[A-Z][A-Z0-9_]*=")


class CheckFailed(Exception):
    pass


def kill_tree(proc: subprocess.Popen) -> None:
    """pnpm starts node through cmd.exe, so killing only the direct child leaves the server running."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True, check=False,
                       timeout=QUICK_TIMEOUT_S)
    proc.kill()
    proc.wait(timeout=QUICK_TIMEOUT_S)


def run(name: str, args: list[str], cwd: Path, timeout: int = STEP_TIMEOUT_S) -> None:
    print(f"--- {name}: {' '.join(args)}", flush=True)
    exe = shutil.which(args[0])
    if not exe:
        raise CheckFailed(f"{name}: {args[0]} is not on PATH")
    proc = subprocess.Popen([exe, *args[1:]], cwd=cwd, env={**os.environ, "CI": "true"}, stdin=subprocess.DEVNULL)
    try:
        code = proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        kill_tree(proc)
        raise CheckFailed(f"{name}: no result within {timeout} s") from None
    if code != 0:
        raise CheckFailed(f"{name}: exit code {code}")


def starter_files(folder: Path) -> list[Path]:
    """Files of a starter as they are on disk, committed or not, without anything git ignores."""
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", str(folder)],
                         cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=QUICK_TIMEOUT_S, check=True)
    files = [ROOT / name for name in out.stdout.split("\0") if name]
    if not files:
        raise CheckFailed(f"{folder.name}: no files found")
    return files


def copy_starter(folder: Path, dest: Path) -> Path:
    for source in starter_files(folder):
        target = dest / source.relative_to(folder)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    return dest


def check_files() -> None:
    """starters-v1/AC-4 (workflow YAML parses) and starters-v1/AC-7 (no secret, no product string)."""
    for path in [p for folder in (WEB, PYTHON) for p in starter_files(folder)]:
        name = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            if SECRET.search(line):
                raise CheckFailed(f"secret-looking value at {name}:{number}")
            if PRODUCT.search(line):
                raise CheckFailed(f"product-specific string at {name}:{number}")
            if path.name == ".env.example" and line and not line.startswith("#") and not ENV_NAME_ONLY.fullmatch(line):
                raise CheckFailed(f"env example holds more than a name at {name}:{number}")
        if path.suffix in {".yml", ".yaml"}:
            try:
                yaml.safe_load(text)
            except yaml.YAMLError as err:
                raise CheckFailed(f"invalid YAML in {name}: {err}") from err


def get(port: int, path: str) -> tuple[int, str, str]:
    """Status, Location header and body, without following redirects."""
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=REQUEST_TIMEOUT_S)
    try:
        conn.request("GET", path)
        response = conn.getresponse()
        return response.status, response.getheader("Location") or "", response.read().decode("utf-8")
    finally:
        conn.close()


def start_server(app: Path) -> tuple[subprocess.Popen, int]:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    server = subprocess.Popen([shutil.which("pnpm"), "start", "--port", str(port)], cwd=app, stdin=subprocess.DEVNULL)
    deadline = time.monotonic() + SERVER_START_TIMEOUT_S
    while time.monotonic() < deadline and server.poll() is None:
        try:
            get(port, "/")
            return server, port
        except OSError:
            time.sleep(0.5)
    kill_tree(server)
    raise CheckFailed(f"web server: not answering within {SERVER_START_TIMEOUT_S} s")


def expect(name: str, ok: bool, got: object) -> None:
    if not ok:
        raise CheckFailed(f"{name}: got {got}")
    print(f"ok: {name}", flush=True)


def check_web(tmp: Path) -> None:
    """starters-v1/AC-1 (install and gate) and starters-v1/AC-2 (the built app answers)."""
    app = copy_starter(WEB, tmp / "web")
    run("web install", ["pnpm", "install", "--frozen-lockfile"], app)
    run("web gate", ["pnpm", "gate"], app)
    server, port = start_server(app)
    try:
        status, _, body = get(port, "/")
        expect("web / answers 200 with the home page", status == 200 and "<h1" in body, status)
        status, _, body = get(port, "/api/health")
        expect("web /api/health answers 200 ok", status == 200 and json.loads(body) == {"status": "ok"}, (status, body))
    finally:
        kill_tree(server)


def check_addons(tmp: Path) -> None:
    """starters-v1/AC-4 and starters-v1/AC-5: every add-on applied together, by its README, with no credentials."""
    app = copy_starter(WEB, tmp / "web-addons")
    run("add-ons base install", ["pnpm", "install", "--frozen-lockfile"], app)
    for addon in sorted(p for p in ADDONS.iterdir() if p.is_dir()):
        copy_starter(addon / "files", app)
        for line in (addon / "README.md").read_text(encoding="utf-8").splitlines():
            if line.startswith("pnpm add "):
                run(f"add-on {addon.name}", line.split(), app)
    run("add-ons gate", ["pnpm", "gate"], app)
    server, port = start_server(app)
    try:
        status, location, _ = get(port, "/dashboard")
        expect("sign-in add-on sends an anonymous visitor to sign in", status == 307 and "/api/auth/signin" in location,
               (status, location))
        status, _, body = get(port, "/api/health")
        expect("database add-on reports a missing database as 503", status == 503, (status, body))
    finally:
        kill_tree(server)


def check_python(tmp: Path) -> None:
    """starters-v1/AC-3: fresh venv, install, lint, tests, entry point."""
    app = copy_starter(PYTHON, tmp / "python")
    run("python venv", [sys.executable, "-m", "venv", ".venv"], app)
    python = str(app / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
    run("python install", [python, "-m", "pip", "install", "--quiet", "-e", ".[dev]"], app)
    run("python lint", [python, "-m", "ruff", "check", "."], app)
    run("python tests", [python, "-m", "pytest"], app)
    run("python entry point", [python, "-m", "starter_service", "examples/item.json"], app, timeout=QUICK_TIMEOUT_S)


def main() -> int:
    try:
        check_files()
        with tempfile.TemporaryDirectory(prefix="starters-", ignore_cleanup_errors=True) as tmp:
            check_web(Path(tmp))
            check_addons(Path(tmp))
            check_python(Path(tmp))
    except CheckFailed as err:
        print(f"FAILED: {err}", flush=True)
        return 1
    print("PASSED: all starters", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
