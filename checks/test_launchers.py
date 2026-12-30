"""Regression checks for the fixed fictional launchers, using only temp copies."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


LAB = Path(__file__).resolve().parents[1] / "experiments" / "practical-cases"
FILES = (
    "cases.py",
    "test_cases.py",
    "run-practical-cases.sh",
    "Run-PracticalCases.cmd",
)


class LauncherTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="fib launcher ")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.lab = self.root / "lab copy"
        self.caller = self.root / "caller directory"
        self.lab.mkdir()
        self.caller.mkdir()
        for name in FILES:
            shutil.copy2(LAB / name, self.lab / name)

    def invoke(self, *args, env=None):
        # Only the following literal arguments are used in these regressions.
        self.assertTrue(all(arg in ("--unexpected", "") for arg in args))
        if os.name == "nt":
            cmd = Path(os.environ["SystemRoot"]) / "System32" / "cmd.exe"
            # /s strips the outer /c quotes, retaining the relative script
            # path's quotes and the literal empty argument's own quotes.
            # The command line never interpolates a real path or arbitrary input.
            suffix = "".join(' "' + arg + '"' for arg in args)
            command = (
                f'"{cmd}" /d /v:off /s /c '
                f'""..\\lab copy\\Run-PracticalCases.cmd"{suffix}"'
            )
            executable = str(cmd)
        else:
            shell = shutil.which("sh")
            self.assertIsNotNone(shell, "POSIX sh is required for launcher tests")
            command = [shell, "../lab copy/run-practical-cases.sh", *args]
            executable = None

        before = {name: (self.lab / name).read_bytes() for name in FILES}
        result = subprocess.run(
            command,
            executable=executable,
            cwd=self.caller,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
            check=False,
        )
        self.assertEqual(list(self.caller.iterdir()), [], "caller directory changed")
        self.assertEqual(sorted(path.name for path in self.lab.iterdir()), sorted(FILES))
        self.assertEqual(
            {name: (self.lab / name).read_bytes() for name in FILES},
            before,
            "launcher modified copied source files",
        )
        return result

    def test_exact_report_after_tests_with_spaces_and_external_cwd(self):
        # The launcher must run without inheriting these incompatible settings.
        env = {
            **os.environ,
            "PYTHONHOME": str(self.root / "absent Python home"),
            "PYTHONPATH": str(self.root / "absent Python path"),
        }
        result = self.invoke(env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Running fictional case tests", result.stderr)
        self.assertIn("OK", result.stderr)

        direct = subprocess.run(
            [sys.executable, "-I", "-B", str(LAB / "cases.py")],
            cwd=self.caller,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=15,
            check=True,
        )
        self.assertEqual(result.stdout, direct.stdout)
        decoded = json.loads(result.stdout)
        self.assertEqual(decoded["case_count"], 6)
        self.assertEqual(decoded["firmware_integrity"], "NOT_VERIFIED")
        self.assertEqual(list(self.caller.iterdir()), [])

    def test_argument_refusal_including_explicit_empty_argument(self):
        for argument in ("--unexpected", ""):
            with self.subTest(argument=argument):
                result = self.invoke(argument)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(result.stdout, "")
                self.assertIn("accepts no arguments", result.stderr)
                self.assertNotIn("Running fictional case tests", result.stderr)

    def test_failed_tests_never_emit_a_report(self):
        # Deliberately fail a harmless test in the temporary copy only.
        (self.lab / "test_cases.py").write_text(
            "import unittest\n"
            "class ControlledFailure(unittest.TestCase):\n"
            "    def test_failure(self):\n"
            '        self.fail("controlled test failure")\n',
            encoding="utf-8",
        )
        result = self.invoke()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn("controlled test failure", result.stderr)
        self.assertIn("Tests failed; no report produced", result.stderr)

    def test_missing_python_manual_guidance_with_isolated_child_path(self):
        # Keep the machine's installed runtimes untouched. Restrict only the
        # child PATH; never install, uninstall, shadow, or invoke a fake runtime.
        empty_path = self.root / "empty path"
        empty_path.mkdir()
        env = {**os.environ, "PATH": str(empty_path)}
        if os.name == "nt":
            # A Windows installation may expose registered tools outside PATH.
            # Only run this negative case if the same discovery utility cannot
            # see py.exe in the restricted environment.
            where = Path(os.environ["SystemRoot"]) / "System32" / "where.exe"
            probe = subprocess.run(
                [str(where), "py.exe"],
                cwd=self.caller,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                timeout=15,
                check=False,
            )
            if probe.returncode == 0:
                self.skipTest("Windows can still discover py.exe outside child PATH")
            self.assertEqual(probe.returncode, 1, "unexpected where.exe result")

        result = self.invoke(env=env)
        self.assertEqual(result.returncode, 3, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn("Python 3.12", result.stderr)
        self.assertIn("https://www.python.org/downloads/", result.stderr)
        self.assertNotIn("Running fictional case tests", result.stderr)


if __name__ == "__main__":
    unittest.main()
