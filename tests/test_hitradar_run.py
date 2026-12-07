import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("hitradar_run", ROOT / "hitradar" / "run.py")
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)


class HitRadarStartupTest(unittest.TestCase):
    def test_required_origin_and_boolean_options_are_not_silently_defaulted(self):
        for options in ({}, {"public_origin": "https://charts.example.test", "mcp_enabled": "false"}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                run.settings(options, Path("/data/hitradar"))

    def test_supervisor_options_map_to_runtime_without_overriding_beta_tag(self):
        env = run.settings(
            {"public_origin": "https://charts.example.test/", "artist_lookup": False,
             "mcp_enabled": False, "mcp_origins": "http://localhost:6274", "update_check": True},
            Path("/data/hitradar"),
        )
        self.assertEqual(env["HITRADAR_ORIGIN"], "https://charts.example.test")
        self.assertEqual(env["HITRADAR_ARTIST_LOOKUP"], "false")
        self.assertEqual(env["HITRADAR_MCP_ENABLED"], "false")
        self.assertEqual(env["HITRADAR_MCP_ORIGINS"], "http://localhost:6274")
        self.assertEqual(env["HITRADAR_UPDATE_CHECK"], "true")
        self.assertNotIn("HITRADAR_TAG", env)

    def test_sign_in_options_map_to_runtime(self):
        base = {"public_origin": "https://charts.example.test"}
        env = run.settings(base, Path("/data/hitradar"))
        self.assertEqual(env["HITRADAR_PASSWORD_ENABLED"], "true")
        self.assertFalse(any(key.startswith("HITRADAR_OIDC_") for key in env))
        env = run.settings(
            {**base, "password_enabled": False, "oidc_issuer": " https://id.example.test/ ",
             "oidc_client_id": "hitradar", "oidc_client_secret": ""},
            Path("/data/hitradar"),
        )
        self.assertEqual(env["HITRADAR_PASSWORD_ENABLED"], "false")
        self.assertEqual(env["HITRADAR_OIDC_ISSUER"], "https://id.example.test/")
        self.assertEqual(env["HITRADAR_OIDC_CLIENT_ID"], "hitradar")
        self.assertEqual(env["HITRADAR_OIDC_CLIENT_SECRET"], "")
        self.assertNotIn("HITRADAR_OIDC_ENABLED", env)

    def test_incomplete_oidc_options_fail_before_start(self):
        base = {"public_origin": "https://charts.example.test"}
        for options in (
            {"oidc_issuer": "https://id.example.test/"},
            {"oidc_client_id": "hitradar"},
            {"oidc_client_secret": "secret"},
            {"password_enabled": "true"},
        ):
            with self.subTest(options=options), self.assertRaises(ValueError):
                run.settings({**base, **options}, Path("/data/hitradar"))

    def test_generated_setup_code_survives_restart_and_short_codes_fail(self):
        with tempfile.TemporaryDirectory() as folder:
            data = Path(folder)
            with patch("builtins.print"):
                code = run.setup_code({}, data)
            self.assertGreaterEqual(len(code), 32)
            self.assertEqual(run.setup_code({}, data), code)
            if os.name == "posix":
                self.assertEqual((data / "hitradar-setup-code").stat().st_mode & 0o777, 0o600)
            with self.assertRaises(ValueError):
                run.setup_code({"setup_code": "too-short"}, data)
            (data / "hitradar-setup-code").write_text("corrupt", encoding="utf-8")
            with self.assertRaises(ValueError):
                run.setup_code({}, data)

    def test_runtime_replaces_pid_one_after_dropping_privileges(self):
        events = []
        with tempfile.TemporaryDirectory() as folder:
            data = Path(folder)
            options = data / "options.json"
            options.write_text('{"public_origin":"https://charts.example.test"}', encoding="utf-8")
            with (
                patch.object(run, "DATA", data),
                patch.object(run, "APP_DATA", data / "hitradar"),
                patch.object(run, "OPTIONS", options),
                patch("builtins.print"),
                patch.object(run.os, "chown", side_effect=lambda *args: events.append("chown"), create=True),
                patch.object(run.os, "setgroups", side_effect=lambda *args: events.append("groups"), create=True),
                patch.object(run.os, "setgid", side_effect=lambda *args: events.append("gid"), create=True) as gid,
                patch.object(run.os, "setuid", side_effect=lambda *args: events.append("uid"), create=True) as uid,
                patch.object(run.os, "execvpe", side_effect=lambda *args: events.append("exec")) as execute,
                patch.dict(os.environ, {"HITRADAR_TAG": "beta"}),
            ):
                run.main()
            self.assertEqual(events, ["chown", "groups", "gid", "uid", "exec"])
            gid.assert_called_once_with(10001)
            uid.assert_called_once_with(10001)
            command, arguments, env = execute.call_args.args
            self.assertEqual(command, "hypercorn")
            self.assertEqual(arguments[-1], "app:app")
            self.assertEqual(env["HITRADAR_TAG"], "beta")
            self.assertEqual(env["HITRADAR_DATA_DIR"], str(data / "hitradar"))
            self.assertGreaterEqual(len(env["HITRADAR_SETUP_CODE"]), 32)


if __name__ == "__main__":
    unittest.main()
