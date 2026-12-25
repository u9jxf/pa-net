"""Release checks run without credentials or a network."""
import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import publish


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.listing = self.root / publish.MANIFEST
        self.files = {"LICENSE": b"public", "README.md": b"read me"}
        for name, data in self.files.items():
            (self.root / name).write_bytes(data)
        self.lines = "".join(f"{hashlib.sha256(v).hexdigest()}  {k}\n"
                             for k, v in self.files.items())
        self.listing.write_text(self.lines, encoding="utf-8")

    def test_source_files_only(self):
        (self.root / "secrets.txt").write_bytes(b"private")
        out = publish.snapshot(self.root)
        self.assertEqual(out, {publish.MANIFEST: self.listing.read_bytes(), **self.files})

    def test_tampering_rejected(self):
        (self.root / "README.md").write_bytes(b"unreviewed")
        with self.assertRaisesRegex(ValueError, "Changed release file"):
            publish.snapshot(self.root)

    def test_path_and_manifest_errors(self):
        for path in ("../outside", ".git/config", "/abs", "readme.MD", "C:/file"):
            with self.subTest(path=path):
                self.listing.write_text(self.lines + "0" * 64 + "  " + path, encoding="utf-8")
                with self.assertRaises(ValueError):
                    publish.snapshot(self.root)

    @patch("scripts.publish.run")
    @patch("scripts.publish.snapshot")
    def test_default_is_offline(self, snap, run):
        snap.return_value = self.files
        with patch("sys.argv", ["publish.py"]), patch("builtins.print"):
            self.assertEqual(publish.main(), 0)
        run.assert_not_called()

    def test_existing_repo_never_receives_second_push(self):
        def fake_run(tmp, *argv):
            if argv[:3] == ("gh", "repo", "create"):
                raise subprocess.CalledProcessError(1, argv)
            return "owner"

        with patch("scripts.publish.run", side_effect=fake_run) as runner, patch("builtins.print"):
            with self.assertRaises(subprocess.CalledProcessError):
                publish.publish(self.files)
        calls = [c.args[1:] for c in runner.call_args_list]
        self.assertEqual(calls[-1][:4], ("gh", "repo", "create", "owner/pa-net"))
        self.assertFalse(any(argv[:2] == ("git", "push") for argv in calls))

    def test_confirm_remote_sha(self):
        def fake_run(tmp, *argv):
            if argv[-1] == ".visibility":
                return "public"
            if argv[-1] == ".sha":
                return "unexpected"
            return "owner"

        with patch("scripts.publish.run", side_effect=fake_run), patch("builtins.print"):
            with self.assertRaisesRegex(ValueError, "confirm"):
                publish.publish(self.files)
