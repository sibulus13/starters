"""Copy the two Supabase heartbeat secrets from a project's local env file to its GitHub repo.

Values go from the file to `gh secret set` through stdin. They are never printed, never put on a
command line and never written anywhere else; `gh` encrypts them before upload.

Usage: python set_heartbeat_secrets.py <project dir> [env file name]
"""
import subprocess
import sys
from pathlib import Path

GH_TIMEOUT_S = 60
URL_NAME = "NEXT_PUBLIC_SUPABASE_URL"
KEY_NAME = "NEXT_PUBLIC_SUPABASE_ANON_KEY"
HEALTH_PATH = "/auth/v1/health"


def read_env(path: Path) -> dict[str, str]:
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        name, sep, value = line.partition("=")
        if sep and not name.lstrip().startswith("#"):
            values[name.strip()] = value.strip().strip("\"'")
    return values


def ping_secrets(env: dict[str, str]) -> dict[str, str]:
    missing = [n for n in (URL_NAME, KEY_NAME) if not env.get(n)]
    if missing:
        raise SystemExit(f"FAILED: missing in env file: {', '.join(missing)}")
    return {
        "SUPABASE_PING_URL": env[URL_NAME].rstrip("/") + HEALTH_PATH,
        "SUPABASE_PING_KEY": env[KEY_NAME],
    }


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    project = Path(sys.argv[1])
    env_file = project / (sys.argv[2] if len(sys.argv) > 2 else ".env.local")
    for name, value in ping_secrets(read_env(env_file)).items():
        # Without --body, gh reads the value from stdin, so it never appears in the process list.
        done = subprocess.run(
            ["gh", "secret", "set", name], input=value, text=True, cwd=project,
            capture_output=True, timeout=GH_TIMEOUT_S,
        )
        if done.returncode != 0:
            raise SystemExit(f"FAILED: gh secret set {name}: {done.stderr.strip()}")
        print(f"set {name}")


if __name__ == "__main__":
    assert ping_secrets({URL_NAME: "https://x.supabase.co/", KEY_NAME: "k"}) == {
        "SUPABASE_PING_URL": "https://x.supabase.co/auth/v1/health",
        "SUPABASE_PING_KEY": "k",
    }
    main()
