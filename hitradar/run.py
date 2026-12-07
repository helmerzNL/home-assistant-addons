#!/usr/bin/env python3
"""Map Supervisor options, prepare private storage, then replace this process with HitRadar."""
import json
import os
import secrets
import sys
from pathlib import Path

DATA = Path("/data")
APP_DATA = DATA / "hitradar"
OPTIONS = DATA / "options.json"
USER_ID = GROUP_ID = 10001


def settings(options: dict, app_data: Path) -> dict[str, str]:
    origin = options.get("public_origin", "")
    if not isinstance(origin, str) or not origin.strip():
        raise ValueError("Set public_origin to your HTTPS hostname before starting HitRadar.")
    env = {
        "HITRADAR_ORIGIN": origin.strip().rstrip("/"),
        "HITRADAR_DATA_DIR": str(app_data),
        "HITRADAR_MCP_ORIGINS": options.get("mcp_origins", ""),
    }
    for key, target, default in (
        ("password_enabled", "HITRADAR_PASSWORD_ENABLED", True),
        ("artist_lookup", "HITRADAR_ARTIST_LOOKUP", True),
        ("mcp_enabled", "HITRADAR_MCP_ENABLED", True),
        ("update_check", "HITRADAR_UPDATE_CHECK", False),
    ):
        value = options.get(key, default)
        if not isinstance(value, bool):
            raise ValueError(f"{key} must be true or false.")
        env[target] = "true" if value else "false"
    if not isinstance(env["HITRADAR_MCP_ORIGINS"], str):
        raise ValueError("mcp_origins must be a comma-separated string.")
    env.update(oidc(options))
    return env


def oidc(options: dict) -> dict[str, str]:
    """Optional OIDC fallback. Empty leaves it to the first-run wizard or Account security."""
    fields = {}
    for key in ("oidc_issuer", "oidc_client_id", "oidc_client_secret"):
        value = options.get(key, "")
        if not isinstance(value, str):
            raise ValueError(f"{key} must be a string.")
        fields[key] = value.strip()
    if not any(fields.values()):
        return {}
    if not fields["oidc_issuer"] or not fields["oidc_client_id"]:
        raise ValueError("Set both oidc_issuer and oidc_client_id, or leave all OIDC options empty.")
    return {
        "HITRADAR_OIDC_ISSUER": fields["oidc_issuer"],
        "HITRADAR_OIDC_CLIENT_ID": fields["oidc_client_id"],
        "HITRADAR_OIDC_CLIENT_SECRET": fields["oidc_client_secret"],
    }


def setup_code(options: dict, data: Path) -> str:
    supplied = options.get("setup_code", "")
    if not isinstance(supplied, str):
        raise ValueError("setup_code must be a string.")
    code = supplied.strip()
    if not code:
        path = data / "hitradar-setup-code"
        if path.exists():
            code = path.read_text(encoding="utf-8").strip()
        else:
            code = secrets.token_urlsafe(32)
            descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(descriptor, "w", encoding="utf-8") as file:
                file.write(code + "\n")
            print(f"[hitradar] First owner setup code: {code}", flush=True)
    if len(code) < 32:
        raise ValueError("setup_code must contain at least 32 characters.")
    return code


def main() -> None:
    options = json.loads(OPTIONS.read_text(encoding="utf-8"))
    if not isinstance(options, dict):
        raise ValueError("Supervisor options must be a JSON object.")
    env = settings(options, APP_DATA)
    env["HITRADAR_SETUP_CODE"] = setup_code(options, DATA)
    APP_DATA.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chown(APP_DATA, USER_ID, GROUP_ID)
    os.setgroups([])
    os.setgid(GROUP_ID)
    os.setuid(USER_ID)
    os.execvpe(
        "hypercorn",
        ["hypercorn", "--bind", "0.0.0.0:7272", "--workers", "0", "app:app"],
        {**os.environ, **env},
    )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"[hitradar] ERROR: {error}", file=sys.stderr, flush=True)
        raise SystemExit(1) from error
