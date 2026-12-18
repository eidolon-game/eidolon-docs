"""Offline synthetic host. No subprocess or real Windows library is used."""
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch, Mock
from zipfile import ZipFile

import win64 as w


class VM(unittest.TestCase):
    def setUp(self):
        self.enter = self.enterContext if hasattr(self, "enterContext") else self._enter
        self.enter(redirect_stdout(io.StringIO()))
        self.path = Path(self.enter(tempfile.TemporaryDirectory())) / "Fake VM"
        self.path.mkdir()
        self.work = self.path / "run"
        self.kit = self.path / "test.zip"
        with ZipFile(self.kit, "x") as z:
            z.writestr("Eidolon-Win64/manifest.json", json.dumps({
                "repositories": {"eidolon-game": {"commit": w.GAME}},
                "build_target": {"engine": "5.6", "mode": "Campaign"}}))
        with self.kit.open("rb") as f:
            expected = w.digest(f)
        self.args = ["--sha256", expected, "--kit", str(self.kit), "--work", str(self.work)]
        self.enter(patch.dict(os.environ, {"UE_ROOT": str(self.path), "ProgramFiles(x86)": str(self.path)},
                              clear=True))
        # Only the native platform result is mocked, without switching the OS path implementation.
        self.enter(patch.object(w, "sys", SimpleNamespace(platform="win32", executable=sys.executable,
                                                          version_info=sys.version_info)))
        self.enter(patch.object(w.platform, "machine", return_value="AMD64"))
        self.enter(patch.object(w.shutil, "which", return_value=None))
        self.enter(patch.object(w, "sdk_root", return_value=self.path / "Kits"))
        self.free = self.enter(patch.object(w.shutil, "disk_usage", return_value=SimpleNamespace(free=125*w.GIB)))
        self.run = self.enter(patch.object(w.subprocess, "run"))
        self.vs = [{"installationVersion": "17.14.1", "installationPath": str(self.path / "VS")}]
        self.tools = {"dotnet.exe": "8.0.300 [sdk]", "git.exe": "git version 2.48.0.windows.1",
                      "lfs": "git-lfs/3.5.0", "pwsh.exe": "7.5.4"}
        self.enter(patch.object(w, "query", side_effect=self.query))
        self.files("Engine", *w.ENGINE_FILES, "Binaries/ThirdParty/DotNet/8.0.300/win-x64/dotnet.exe")
        self.version = self.path / "Engine/Build/Build.version"
        self.version.write_text('{"MajorVersion":5,"MinorVersion":6,"PatchVersion":1}')
        self.vc = "VS/VC/Tools/MSVC/14.38.33130"
        self.files(self.vc, *w.VC_FILES)
        self.files("Kits", "Include/10.0.22621.0/um/Windows.h", "Include/10.0.22621.0/ucrt/stdio.h",
                   "Lib/10.0.22621.0/um/x64/kernel32.lib", "Lib/10.0.22621.0/ucrt/x64/ucrt.lib",
                   "bin/10.0.22621.0/x64/rc.exe")

    def _enter(self, ctx):
        result = ctx.__enter__()
        self.addCleanup(ctx.__exit__, None, None, None)
        return result

    def files(self, folder, *names):
        for name in names:
            f = self.path / folder / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(b"fixture")

    def query(self, *cmd):
        if Path(cmd[0]).name == "vswhere.exe":
            self.assertIn("Microsoft.VisualStudio.Component.VC.Tools.x86.x64", cmd)
            self.assertIn("[17.8,18.0)", cmd)
            return json.dumps(self.vs)
        return self.tools["lfs" if "lfs" in cmd else Path(cmd[0]).name]

    def reject(self, error):
        with self.assertRaisesRegex(ValueError, error):
            w.main(["build", *self.args])
        self.run.assert_not_called()
        self.assertFalse(self.work.exists())

    def test_check_read_only(self):
        w.main(["check", *self.args])
        self.run.assert_not_called()
        self.assertFalse(self.work.exists())

    def test_unattended_campaign_only(self):
        with patch.object(w, "interactive", side_effect=AssertionError):
            w.main(["build", *self.args])
        restore, clone, switch, studio, qa = [c.args[0] for c in self.run.call_args_list]
        self.assertEqual(restore[-2].name, "Ripristina.py")
        self.assertEqual(clone[1:4], ["clone", "--no-hardlinks", "--no-checkout"])
        self.assertEqual(switch[-2:], ["--detach", w.GAME])
        self.assertEqual(studio[:4], ["pwsh.exe", "-NoProfile", "-NonInteractive", "-File"])
        self.assertEqual(studio[4].name, "Invoke-StudioWin64.ps1")
        self.assertEqual(studio[5:], ["-EngineRoot", self.path, "-Campaign"])
        self.assertEqual(qa[-2:], ["package", self.work / "source/Saved/StudioWin64/delivery"])
        for call in self.run.call_args_list:
            self.assertEqual(call.kwargs["env"]["GIT_ALLOW_PROTOCOL"], "file")
            self.assertTrue(call.kwargs["check"])

    def test_failure_stops_before_qa(self):
        self.run.side_effect = [None, None, None, subprocess.CalledProcessError(1, "fixture")]
        with self.assertRaises(subprocess.CalledProcessError):
            w.main(["build", *self.args])
        self.assertEqual(self.run.call_count, 4)

    def test_wrong_platform(self):
        w.sys.platform = "linux"
        self.reject("Windows x64")

    def test_actions_refused(self):
        os.environ["GITHUB_EVENT_NAME"] = "pull_request"
        self.reject("Actions")

    def test_corrupt_zip(self):
        self.kit.write_bytes(b"wrong")
        self.reject("SHA-256")

    def test_wrong_game_even_with_valid_archive_digest(self):
        with patch.object(w, "GAME", "0" * 40):
            self.reject("Kit incompatibile")

    def test_existing_path(self):
        self.work.mkdir()
        with self.assertRaisesRegex(ValueError, "nuova cartella"):
            w.main(["build", *self.args])
        self.assertEqual(list(self.work.iterdir()), [])
        self.run.assert_not_called()

    def test_disk(self):
        self.free.return_value.free = 99*w.GIB
        self.reject("Riserva")

    def test_root(self):
        del os.environ["UE_ROOT"]
        self.reject("UE_ROOT")

    def test_other_engine(self):
        self.version.write_text('{"MajorVersion":5,"MinorVersion":8}')
        self.reject("Unreal 5.6")

    def test_missing_uat(self):
        (self.path / "Engine/Build/BatchFiles/RunUAT.bat").write_bytes(b"")
        self.reject("RunUAT")

    def test_cpp(self):
        self.vs.clear()
        self.reject("workload")

    def test_msvc(self):
        (self.path / self.vc / "bin/Hostx64/x64/cl.exe").write_bytes(b"")
        self.reject("MSVC")

    def test_sdk(self):
        (self.path / "Kits/Lib/10.0.22621.0/um/x64/kernel32.lib").write_bytes(b"")
        self.reject("SDK x64")

    def test_versions(self):
        for key, wrong, msg in (("lfs", "", "LFS"), ("dotnet.exe", "7.0.0", "NET 8"),
                                ("pwsh.exe", "5.1", "PowerShell"), ("git.exe", "2.29", "Git")):
            with self.subTest(tool=key), patch.dict(self.tools, {key: wrong}):
                self.reject(msg)
        w.sys.version_info = (3, 9)
        self.reject("Python")

    def test_service_session(self):
        with patch.object(w, "interactive", return_value=False), self.assertRaisesRegex(ValueError, "Sessione"):
            w.main(["play"])

    def test_disconnected_or_inaccessible_desktop(self):
        c = w.ct
        state = c.c_int(0)
        def session(pid, out):
            out._obj.value = 3
            return 1
        def status(server, current, info, ptr, size):
            self.assertEqual(info, 8)
            c.cast(ptr, c.POINTER(c.POINTER(c.c_int)))[0] = c.pointer(state)
            size._obj.value = 4
            return 1
        fake = Mock()
        fake.ProcessIdToSessionId.side_effect = session
        fake.WTSQuerySessionInformationW.side_effect = status
        fake.OpenInputDesktop.return_value = 128
        fake.GetSystemMetrics.return_value = 1
        with patch.object(c, "WinDLL", create=True, return_value=fake):
            self.assertTrue(w.interactive())
            state.value = 4
            self.assertFalse(w.interactive())
            state.value = 0
            fake.OpenInputDesktop.return_value = None
            self.assertFalse(w.interactive())
            self.assertEqual(fake.WTSFreeMemory.call_count, 3)

    def test_graphics_without_build_tools(self):
        def hardware(*args):
            args[-2]._obj.value = 0xB000
            return 0
        fake = Mock()
        fake.D3D11CreateDevice.side_effect = hardware
        fake.D3D12CreateDevice.return_value = 1
        del os.environ["UE_ROOT"]
        with patch.object(w, "interactive", return_value=True), patch.object(w.ct, "WinDLL", create=True,
                                                                           return_value=fake):
            w.main(["play"])
            self.assertEqual(fake.D3D11CreateDevice.call_args.args[1], 1)
            fake.D3D12CreateDevice.return_value = -1
            with self.assertRaisesRegex(ValueError, "D3D12"):
                w.main(["play"])
            fake.D3D11CreateDevice.side_effect = None
            fake.D3D11CreateDevice.return_value = -1
            with self.assertRaisesRegex(ValueError, "hardware"):
                w.main(["play"])
        self.run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
