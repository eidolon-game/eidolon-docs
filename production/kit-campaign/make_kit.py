"""Assemble only the frozen source refs and the QA handoff. No remote operations."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import runpy
import subprocess
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_STORED
import shutil

HERE = Path(__file__).resolve().parent
restore = runpy.run_path(str(HERE / "Ripristina.py"))
TIP, QA, QA_COMMIT, PIN = (restore[key] for key in ("REF", "QA_REF", "QA_COMMIT", "PIN"))
EXTERNAL = {
    "name": "Campagna 08 / E", "branch": "feature/08-continuity",
    "game": "c8daee6842826846724c1dd79b264753ad722a48",
    "docs": "e1503e553726fa038f7b61dd820d7e71485b1a03",
    "producer_tested_game": "0098092d98cee303b5b4c8ed3ea3d0937cbbc2a0",
    "included": False, "tested_with_candidate": False, "required_for_restore": False,
    "evidence": "Eidolon-08-continuita.md (text only)",
    "producer_report": {"standalone_routes": 4, "epilogues": 4, "simulated_retry_and_reload": 1981},
    "pending": "AcceptsDescent vs Prima Discesa staging, six separate hooks, UE verification"
}


def git(repo, *args):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(repo), *args])


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def create(root, folder):
    docs = root / "eidolon-docs"
    check(git(docs, "rev-parse", QA).decode().strip() == QA_COMMIT, "QA revision differs")
    qa = folder / "qa-entry"
    for local, source in restore["QA_FILES"].items():
        target = folder / local
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(git(docs, "cat-file", "blob", QA_COMMIT + ":production/" + source))
    staging = json.loads(git(docs, "cat-file", "blob", QA_COMMIT + ":production/staging-manifest.json"))
    external = [EXTERNAL] + [
        {key: item[key] for key in ("name", "branch", "game", "tools", "docs", "included",
                                    "tested_with_candidate", "required_for_restore") if key in item}
        for item in staging["external_candidates"]]
    for name, revisions in (("08 textual cases", {"game": "5791c74"}), ("R9", {"tools": "245a71d", "docs": "1b7e22e"})):
        external.append(dict(name=name, **revisions, included=False, tested_with_candidate=False,
                             required_for_restore=False))
    check(sha(qa / "provenance.json") == PIN, "Unknown release pins")
    pins = json.loads((qa / "provenance.json").read_bytes())
    manifest = {
        "schema": 1, "kit": "Eidolon Prima Discesa / Campaign Win64", "source_only": True,
        "external_git_bases": [], "build_target": pins["build_target"],
        "assembled_with": {"git": git(docs, "--version").decode().strip(), "python": platform.python_version()},
        "restoration": {"python_min": "3.10", "git_min": "2.31", "network": False, "engine": False},
        "qa": {"ref": QA, "commit": QA_COMMIT, "source_provenance_sha256": PIN},
        "repositories": {}, "external_candidates": external,
        "excluded": ["Campagna 08 including E, F, authoring and hooks", "R1-R4, R6, R9", "Pages", "UE 5.8 migration",
                     "engine, SDKs, installers and playable binaries"]
    }
    (folder / "bundles").mkdir()
    for name, spec in pins["repositories"].items():
        repo = root / name
        check(git(repo, "rev-parse", TIP).decode().strip() == spec["commit"], name + ": wrong ref")
        refs = [TIP] + ([QA] if name == "eidolon-docs" else [])
        if name != "eidolon-tools":
            check(subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                                  EXTERNAL[name[8:]], TIP], stderr=subprocess.DEVNULL).returncode != 0,
                  "Unexpected external candidate")
        output = folder / "bundles" / (name + ".bundle")
        git(repo, "-c", "pack.threads=1", "-c", "pack.allowPackReuse=false",
            "-c", "pack.useBitmaps=false", "bundle", "create", "--version=2", str(output), *refs)
        with output.open("rb") as stream:
            check(stream.readline().strip() == b"# v2 git bundle", "Unsupported bundle")
            for line in iter(stream.readline, b"\n"):
                check(line and not line.startswith(b"-"), "Bundle would require an external Git base")
        manifest["repositories"][name] = {
            **{k: spec[k] for k in ("commit", "tree", "cloud", "staging")},
            "ref": TIP, "bundle": output.relative_to(folder).as_posix(),
            "sha256": sha(output), "bytes": output.stat().st_size, "prerequisites": []}
        print(name, output.stat().st_size, flush=True)
    for name in ("Ripristina.py", "make_kit.py"):
        (folder / name).write_bytes((HERE / name).read_bytes().replace(b"\r\n", b"\n"))
    (folder / "manifest.json").write_bytes((json.dumps(manifest, indent=2) + "\n").encode())
    lines = [f"{sha(p)}  {p.relative_to(folder).as_posix()}\n" for p in sorted(folder.rglob("*")) if p.is_file()]
    (folder / "SHA256SUMS").write_bytes("".join(lines).encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a new ZIP path")
    with tempfile.TemporaryDirectory(prefix="eidolon-pack-") as scratch:
        folder = Path(scratch).resolve()
        create(args.root.resolve(), folder)
        with ZipFile(args.output, "x", compression=ZIP_STORED) as archive:
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    info = ZipInfo("Eidolon-Win64/" + path.relative_to(folder).as_posix())
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    info.file_size = path.stat().st_size
                    with archive.open(info, "w") as dst, path.open("rb") as src:
                        shutil.copyfileobj(src, dst, 1024*1024)
    print(sha(args.output), args.output.name)


if __name__ == "__main__":
    main()
