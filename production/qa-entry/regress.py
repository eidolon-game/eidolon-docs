"""Exercise the pinned CLI and Studio linkage on synthetic inputs only. Never launch an executable."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import verify


def exercise(root, tmp):
    tools = root / "eidolon-tools"
    sys.path.insert(0, str(tools / "tests"))
    from test_campaign_resume import fixture  # reuse the candidate fixture and its event vocabulary

    flags, slots = [], []
    if verify.FULL:
        from test_first_descent_resume import full_pair, saves
        a, b = full_pair()
        slots = saves(tmp)
        flags = ["--first-descent", "--save-before", str(slots[0]), "--save-after", str(slots[1])]
    else:
        a, b = fixture(), fixture(True)
    first, second = tmp / "first.log", tmp / "second.log"
    archive = tmp / f"Eidolon-Campaign-Prototype-Win64-{verify.GAME}.zip"
    cook = tmp / "authored-maps.json"
    manifest = tmp / "manifest.json"
    spec = verify.SPEC["build_target"]
    launcher = ('@echo off\nsetlocal\npushd "%~dp0" || exit /b 1\n'
                'Eidolon.exe /Game/Eidolon/Maps/ValdrisPrologue -EidolonAuthoredCampaign\n'
                'set "EIDOLON_EXIT=%ERRORLEVEL%"\npopd\nexit /b %EIDOLON_EXIT%\n')

    def fake_delivery(batch=launcher, start=spec["map"], omit="", count=21, **changes):
        # No Windows binary, no user save and no Unreal output.
        with ZipFile(archive, "w") as z:
            z.writestr(spec["launcher"], batch.replace("\n", "\r\n"))
            if verify.FULL:
                for name in ("Eidolon.exe", "Eidolon/Binaries/Win64/Eidolon.exe", "Eidolon/Content/Paks/fake.pak"):
                    if name != omit:
                        z.writestr(name, b"MZfixture only")
        cook.write_text(json.dumps({"startup_map": start, "maps": [start] + [
            f"/Game/Eidolon/Maps/AbyssFloor{i:03d}" for i in range(1, count+1)]}), encoding="utf-8")
        data = dict(commit=verify.GAME, engine=dict(MajorVersion=5, MinorVersion=6),
                    platform="Win64", configuration="Development", launcher=spec["launcher"],
                    map=spec["map"], automationTestsPassed=1, archive=archive.name,
                    sha256=verify.checksum(archive).upper(), crawler_rig_requested=False,
                    cook_input_manifest=cook.name, cook_input_sha256=verify.checksum(cook).upper())
        manifest.write_text(json.dumps({**data, **changes}), encoding="utf-8-sig")

    def probe(name, log1, log2, reason):
        first.write_bytes(log1)
        second.write_bytes(log2)
        result = subprocess.run([sys.executable, "-B", str(tools / "scripts/check_campaign_resume.py"),
                                 str(first), str(second), "--package", str(archive), "--commit", verify.GAME, *flags],
                                capture_output=True, text=True)
        if reason:
            verify.require(result.returncode != 0 and not result.stdout and reason in result.stderr,
                           f"Unexpected gate outcome: {name}")
            print(f"REJECT as expected | CLI {result.returncode} | {name} | {reason}")
        else:
            verify.require(result.returncode == 0 and json.loads(result.stdout)["playtest"] == "pending human review",
                           "Positive synthetic control failed")
            print("ACCEPT synthetic pair | CLI 0 | playtest pending")

    fake_delivery()
    probe("valid", a, b, None)
    map_error = "Missing Valdris binding at the start"
    mismatch = "Expected matching checkpoint and objective before any additional action"
    lifecycle = "Expected one complete session including shutdown"
    identity = "Expected two separate processes in the same isolated profile"
    probe("wrong first map only", a.replace(b"name=ValdrisPrologue", b"name=Arena"), b, map_error)
    for name, old, new in [
        ("wrong second map", b"name=ValdrisPrologue", b"name=Arena"),
        ("loaded chapter", b"chapter=3" if verify.FULL else b"chapter=2", b"chapter=4"),
        ("loaded cursor", b"cursor=7" if verify.FULL else b"cursor=1", b"cursor=0"),
        ("loaded revision", b"revision=1" if verify.FULL else b"revision=0", b"revision=2"),
        ("restored objective", b"meet_riven" if verify.FULL else b"abyss_floor_1", b"guild_register"),
        ("write instead of load", b"operation=loaded", b"operation=written"),
    ]:
        probe(name, a, b.replace(old, new, 1), mismatch)
    probe("no second run", a, b"", lifecycle)
    probe("second start absent", a, b.split(b"\n", 1)[1], lifecycle)
    probe("first shutdown absent", a.rsplit(b"\n", 2)[0], b, lifecycle)
    probe("same process", a, b.replace(b"pid=202", b"pid=101"), identity)
    probe("same run", a, b.replace(b"b"*32, b"a"*32), identity)
    probe("overlap", a, b.replace(b"ticks=202", b"ticks=120"), identity)
    probe("wrong profile", a, b.replace(b"c"*32, b"d"*32), identity)
    probe("write failure", a.replace(b"operation=written", b"operation=write_failed", 1), b,
          "Expected full First Descent" if verify.FULL else "Expected one completed registration")
    probe("stationary", a.replace(b"cm=103", b"cm=0"), b, "Missing or late player displacement")

    if verify.FULL:
        probe("short route", fixture(), fixture(True), "Expected full First Descent")
        probe("wrong abyss", a.replace(b"AbyssFloor001", b"Arena"), b, "Expected full First Descent")
        slots[1].write_bytes(b"other data")
        probe("changed slot", a, b, "Checkpoint bytes changed")
        slots[1].write_bytes(slots[0].read_bytes())
    first.write_bytes(a)
    second.write_bytes(b)
    command = [sys.executable, "-B", str(Path(verify.__file__)), str(root)]
    for arguments in (["package", str(tmp)], ["link", str(tmp), str(first), str(second), *map(str, slots)]):
        output = subprocess.check_output(command + arguments)
        verify.require(json.loads(output)["source_manifest_sha256"] == verify.checksum(verify.PIN),
                       "Provenance link missing")
    linked = verify.link_receipt(root, tmp, first, second, *slots)
    verify.require(linked["observations"]["playtest"] == "pending human review", "Incorrect playtest claim")
    print("ACCEPT synthetic link | supplied checksums agree | no executable")
    cases = [
        ("No startup executable", dict(omit="Eidolon.exe")),
        ("Missing packaged runtime", dict(omit="Eidolon/Binaries/Win64/Eidolon.exe")),
        ("Missing packaged PAK", dict(omit="Eidolon/Content/Paks/fake.pak")),
        ("Expected all 22", dict(count=20)),
    ] if verify.FULL else []
    for expected, changes in cases + [
        ("Wrong build revision", dict(commit="0"*40)),
        ("Wrong Studio map", dict(map="/Game/Eidolon/Maps/Arena")),
        ("Wrong UE version", dict(engine=dict(MajorVersion=5, MinorVersion=8))),
        ("Cook digest mismatch", dict(cook_input_sha256="0"*64)),
        ("Cook and Studio disagree", dict(start="/Game/Eidolon/Maps/Arena")),
        ("Packaged launcher differs", dict(batch=launcher.replace("ValdrisPrologue", "Arena"))),
        ("Packaged launcher differs", dict(batch="exit /b 0\n" + launcher)),
        ("Package digest mismatch", dict(sha256="0"*64)),
    ]:
        fake_delivery(**changes)
        try:
            verify.link_receipt(root, tmp, first, second, *slots)
        except ValueError as failure:
            verify.require(expected in str(failure), f"Wrong rejection: {failure}")
            print("REJECT as expected | link |", failure)
        else:
            raise RuntimeError("Unexpected acceptance: " + expected)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path)
    args = cli.parse_args()
    candidate = args.root.resolve()
    verify.sources(candidate)
    print("SYNTHETIC ONLY | no Unreal, no Win64 package, no player data")
    with tempfile.TemporaryDirectory(prefix="eidolon-receipts-") as work:
        exercise(candidate, Path(work))
    verify.sources(candidate)
    print("PASS | source checkouts remain clean | engine gates pending")
