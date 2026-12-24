import ast
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SecurityHygieneTests(unittest.TestCase):
    def test_no_hardcoded_access_key_comparisons(self):
        """Ensure access_key / access_code are never compared to string literals."""
        for rel in ("app.py", "dashboard.py", "logistics_engine.py"):
            tree = ast.parse((ROOT / rel).read_text(encoding="utf-8"), filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.Compare):
                    left_is_key = isinstance(node.left, ast.Name) and node.left.id in {
                        "access_key",
                        "access_code",
                    }
                    right_is_literal = any(
                        isinstance(c, ast.Constant) and isinstance(c.value, str)
                        for c in node.comparators
                    )
                    self.assertFalse(
                        left_is_key and right_is_literal,
                        f"Hardcoded access comparison found in {rel}:{node.lineno}",
                    )

    def test_apps_use_constant_time_compare_and_env_var(self):
        for rel in ("app.py", "dashboard.py", "logistics_engine.py"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("STORM_ACCESS_KEY", text, rel)
            self.assertIn("hmac.compare_digest", text, rel)

    def test_stk_push_requires_env_vars(self):
        from unittest import mock
        from plugins import stk_push

        env = {
            "DARAJA_SHORTCODE": "",
            "DARAJA_PASSKEY": "",
            "DARAJA_CALLBACK_URL": "",
        }
        with mock.patch.dict(os.environ, env, clear=False):
            with mock.patch("plugins.stk_push.get_mpesa_access_token", return_value="tok"):
                with self.assertRaises(ValueError):
                    stk_push.send_stk_push("254700000000", amount=1)


if __name__ == "__main__":
    unittest.main()
