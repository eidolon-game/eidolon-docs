"""Bind the frozen three-repository candidate to source archives or a Studio receipt."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile, BadZipFile

PIN = Path(__file__).with_name("provenance.json")
SPEC = json.loads(PIN.read_bytes())
REPOS = SPEC["repositories"]
GAME = REPOS["eidolon-game"]["commit"]
FULL = SPEC.get("first_descent", False)


def require(test, message):
    if not test:
        raise ValueError(message)


def checksum(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            result.update(block)
    return result.hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def sources(root):
    for name, pin in REPOS.items():
        repo = root / name
        require(git(repo, "rev-parse", "HEAD") == pin["commit"], f"{name}: wrong commit")
        require(git(repo, "rev-parse", "HEAD^{tree}") == pin["tree"], f"{name}: wrong tree")
        git(repo, "merge-base", "--is-ancestor", pin["cloud"], pin["staging"])
        git(repo, "merge-base", "--is-ancestor", pin["staging"], pin["commit"])
        require(not git(repo, "status", "--porcelain", "--untracked-files=all"), f"{name}: dirty checkout")


def archives(root, folder):
    with tempfile.TemporaryDirectory() as tmp:
        for label, item in SPEC["archives"].items():
            path = folder / item["name"]
            require(path.stat().st_size == item["bytes"] and checksum(path) == item["sha256"],
                    f"{label}: source ZIP mismatch")
            with ZipFile(path) as package:
                for name, pin in REPOS.items():
                    suffix = "/" + name + ".bundle"
                    files = [p for p in package.namelist() if p.endswith(suffix)]
                    require(len(files) == 1, f"{label}: missing or ambiguous bundle for {name}")
                    bundle = Path(tmp) / (name + ".bundle")
                    bundle.write_bytes(package.read(files[0]))
                    require(checksum(bundle) == pin[label + "_bundle_sha256"], f"{name}: bundle mismatch")
                    heads = git(root / name, "bundle", "list-heads", str(bundle)).splitlines()
                    target = pin["staging" if label == "staging" else "commit"]
                    require(len(heads) == 1 and heads[0].split()[0] == target, f"{name}: wrong bundle head")


def studio_package(root, delivery):
    # Studio already checks cook order, UE automation and binary contents at packaging.
    # Tie its output to the frozen source and feed only that archive to the existing log checker.
    manifest = delivery / "manifest.json"
    build = json.loads(manifest.read_text(encoding="utf-8-sig"))
    expected = SPEC["build_target"]
    require(build["commit"] == GAME, "Wrong build revision")
    for key in ("platform", "configuration", "map", "launcher"):
        require(build[key] == expected[key], f"Wrong Studio {key}")
    version = build["engine"]
    require(f'{version["MajorVersion"]}.{version["MinorVersion"]}' == expected["engine"], "Wrong UE version")
    require(type(build["automationTestsPassed"]) is int and build["automationTestsPassed"] > 0,
            "No automation reported")
    archive = delivery / f"Eidolon-Campaign-Prototype-Win64-{GAME}.zip"
    cook = delivery / "authored-maps.json"
    require(build["archive"] == archive.name and build["cook_input_manifest"] == cook.name,
            "Wrong archive or cook reference")
    require(checksum(cook) == build["cook_input_sha256"].lower(), "Cook digest mismatch")
    plan = json.loads(cook.read_text(encoding="utf-8-sig"))
    require(plan["startup_map"] == build["map"],
            "Cook and Studio disagree on the start map")
    if FULL:
        require(plan["maps"] == [expected["map"]] + [f"/Game/Eidolon/Maps/AbyssFloor{i:03d}" for i in range(1, 22)],
                "Expected all 22 Campaign maps in order")
    require(type(build["crawler_rig_requested"]) is bool, "Missing rig selection")
    if build["crawler_rig_requested"]:
        rig = root / "eidolon-game/ContentSource/FirstDescentRig/SK_CrawlerStrike.glb"
        require(checksum(rig) == build["crawler_glb_sha256"].lower(), "Rig digest mismatch")
    # The fixed Studio script writes ASCII. Compare the entire packaged launcher,
    # including command order. A matching command hidden after an early exit is insufficient.
    with ZipFile(archive) as package:
        names = [n for n in package.namelist() if n.casefold() == build["launcher"].casefold()]
        require(names == [build["launcher"]], "Missing or ambiguous Campaign launcher")
        if FULL:
            members = package.infolist()
            paths = [m.filename.casefold() for m in members]
            require(len(set(paths)) == len(paths), "Ambiguous archive member")
            require(all("\\" not in n and ":" not in n and not n.startswith("/") and ".." not in n.split("/")
                        for n in paths), "Unsafe package path")
            require("Eidolon.exe" in package.namelist(), "No startup executable")
            with package.open("Eidolon.exe") as exe:
                require(exe.read(2) == b"MZ", "Missing Windows executable signature")
            require(any(m.filename.startswith("Eidolon/Binaries/Win64/Eidolon") and
                        m.filename.endswith(".exe") and m.file_size for m in members), "Missing packaged runtime")
            require(any(m.filename.startswith("Eidolon/Content/Paks/") and
                        m.filename.endswith(".pak") and m.file_size for m in members), "Missing packaged PAK")
        batch = package.read(names[0]).replace(b"\r\n", b"\n")
        require(hashlib.sha256(batch).hexdigest() == expected["launcher_lf_sha256"],
                "Packaged launcher differs from candidate")
    return archive, build, checksum(manifest)


def link_receipt(root, delivery, first, second, before=None, after=None):
    archive, build, manifest_sha = studio_package(root, delivery)
    # The checker returns only the package checksum, safe state summary and log digests.
    flags = []
    if FULL:
        require(before and after, "Require checkpoint copies from both exits")
        flags = ["--first-descent", "--save-before", str(before), "--save-after", str(after)]
    result = subprocess.run([sys.executable, "-B", str(root / "eidolon-tools/scripts/check_campaign_resume.py"),
                             str(first), str(second), "--package", str(archive), "--commit", GAME, *flags],
                            text=True, capture_output=True)
    require(result.returncode == 0, "Two-process trace rejected by check_campaign_resume.py")
    trace = json.loads(result.stdout)
    require(trace["supplied_package_sha256"] == build["sha256"].lower(), "Package digest mismatch")
    return {"source_manifest_sha256": checksum(PIN), "studio_manifest_sha256": manifest_sha,
            "rig_requested": build["crawler_rig_requested"], "observations": trace,
            "scope": "Receipt consistency only. Confirm the actual process, window and playtest separately."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Directory with the three clean candidate repositories")
    actions = parser.add_subparsers(dest="action", required=True)
    src = actions.add_parser("sources")
    if not FULL:
        src.add_argument("--archives", type=Path)
    actions.add_parser("package").add_argument("delivery", type=Path)
    link = actions.add_parser("link")
    for name in ("delivery", "first", "second"):
        link.add_argument(name, type=Path)
    if FULL:
        link.add_argument("before", type=Path)
        link.add_argument("after", type=Path)
    parser.set_defaults(before=None, after=None, archives=None)
    args = parser.parse_args()
    root = args.root.resolve()
    sources(root)
    if args.action == "sources":
        if args.archives:
            archives(root, args.archives)
        print(json.dumps({"source_manifest_sha256": checksum(PIN),
                          "commits": {r: pin["commit"] for r, pin in REPOS.items()},
                          "archives_checked": bool(args.archives), "engine_executed": False}, indent=2))
    elif args.action == "package":
        archive, build, manifest_sha = studio_package(root, args.delivery)
        require(checksum(archive) == build["sha256"].lower(), "Package digest mismatch")
        print(json.dumps({"source_manifest_sha256": checksum(PIN), "studio_manifest_sha256": manifest_sha,
                          "archive": archive.name, "sha256": build["sha256"].lower(),
                          "scope": "Matching metadata and launcher only. Execution not checked."}, indent=2))
    else:
        print(json.dumps(link_receipt(root, args.delivery, args.first, args.second, args.before, args.after), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, BadZipFile, subprocess.CalledProcessError) as exc:
        sys.exit(f"REJECT: {exc}")
