"""Offline restore of the three pinned Eidolon source checkouts. No install or build."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
NAMES = ("eidolon-game", "eidolon-tools", "eidolon-docs")
PIN = "a1798ca261634e4a6b4a119b9f4a887b746993cf43129d1c9102eeede363853b"
QA_COMMIT = "341c3e17f8f9950f7e21c850eddb9fee3167e548"
REF = "refs/heads/rc/00-first-descent"
QA_REF = "refs/heads/qa/00-first-descent"
QA_FILES = {
    "qa-entry/provenance.json": "qa-campaign/provenance.json",
    "qa-entry/verify.py": "qa-entry/verify.py",
    "qa-entry/regress.py": "qa-entry/regress.py",
    "win64.py": "cloud-win64/win64.py",
    "Prova.ps1": "qa-campaign/Prova.ps1",
    "test_prova.ps1": "qa-campaign/test_prova.ps1",
    "LEGGIMI.md": "qa-campaign/LEGGIMI.md",
    "WIN64.md": "qa-campaign/WIN64.md",
}
# No network, alternate object stores, system templates or user Git filters.
ENV = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ATTR_NOSYSTEM="1",
           GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1")


def check(test, message):
    if not test:
        raise ValueError(message)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def git(repo, *args):
    proc = subprocess.run(["git", "-C", str(repo), *args], env=ENV, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    check(proc.returncode == 0, proc.stderr.strip() or "Comando Git fallito: " + args[0])
    return proc.stdout.strip()


def verify_files():
    entries = {}
    for line in (HERE / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        path = HERE / name
        check(name not in entries and HERE in path.resolve().parents and not path.is_symlink(),
              "Percorso non valido: " + name)
        check(digest(path) == expected, "SHA-256 diverso: " + name)
        entries[name] = expected
    check("manifest.json" in entries and entries.get("qa-entry/provenance.json") == PIN,
          "Manifesto di provenienza assente o inatteso")
    metadata = json.loads((HERE / "manifest.json").read_bytes())
    pins = json.loads((HERE / "qa-entry/provenance.json").read_bytes())
    check(metadata["schema"] == 1 and metadata["source_only"] is True and not metadata["external_git_bases"]
          and metadata["qa"]["commit"] == QA_COMMIT and metadata["build_target"] == pins["build_target"]
          and set(metadata["repositories"]) == set(NAMES), "Manifesto incoerente")
    check(set(entries) == set(QA_FILES) | {"manifest.json", "Ripristina.py", "make_kit.py"} |
          {f"bundles/{name}.bundle" for name in NAMES}, "File del kit mancanti o inattesi")
    check(metadata["qa"]["ref"] == QA_REF and metadata["qa"]["source_provenance_sha256"] == PIN
          and pins["first_descent"] is True, "Candidato o profilo QA errato")
    for name in NAMES:
        spec = metadata["repositories"][name]
        file = f"bundles/{name}.bundle"
        check(spec["bundle"] == file and spec["ref"] == REF and not spec["prerequisites"]
              and entries.get(file) == spec["sha256"] and (HERE / file).stat().st_size == spec["bytes"],
              "Bundle errato: " + name)
        check(all(spec[k] == pins["repositories"][name][k] for k in ("commit", "tree", "cloud", "staging")),
              "Revisione diversa dal fascicolo QA: " + name)
    return metadata


def restore_one(root, name, spec, templates):
    bundle = HERE / spec["bundle"]
    repo = root / name
    repo.mkdir()
    git(repo, "init", "-q", "--initial-branch=restore", "--template=" + str(templates))
    git(repo, "config", "--local", "core.autocrlf", "false")
    # Verifying in an empty Git repository rejects any missing prerequisite.
    git(repo, "bundle", "verify", str(bundle))
    refs = {REF: spec["commit"]}
    if name == "eidolon-docs":
        refs[QA_REF] = QA_COMMIT
    check(sorted(git(repo, "bundle", "list-heads", str(bundle)).splitlines()) ==
          sorted(f"{commit} {ref}" for ref, commit in refs.items()), "Ref inattesi: " + name)
    git(repo, "fetch", "-q", "--no-tags", "--no-write-fetch-head", str(bundle),
        *(f"{ref}:{ref}" for ref in refs))
    git(repo, "fsck", "--full", "--no-progress")
    git(repo, "switch", "-q", "--detach", spec["commit"])
    check(not git(repo, "remote") and git(repo, "rev-parse", "HEAD") == spec["commit"]
          and git(repo, "rev-parse", "HEAD^{tree}") == spec["tree"]
          and not git(repo, "status", "--porcelain", "--untracked-files=all"),
          "Checkout non confermato: " + name)
    if name == "eidolon-docs":
        git(repo, "merge-base", "--is-ancestor", spec["commit"], QA_COMMIT)
        for local, source in QA_FILES.items():
            expected = git(repo, "rev-parse", QA_COMMIT + ":production/" + source)
            actual = git(repo, "hash-object", "--no-filters", str(HERE / local))
            check(expected == actual, "File diverso dal commit QA: " + local)
    print("OK", name, spec["commit"], flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destinazione", type=Path, help="Nuova cartella sotto una directory esistente")
    arg = parser.parse_args().destinazione.expanduser().absolute()
    check(not arg.exists() and not arg.is_symlink(), "Destinazione esistente. Scegliere una nuova cartella.")
    target = arg.resolve()
    check(target.parent.is_dir(), "La directory padre deve esistere")
    check(sys.version_info >= (3, 10), "Serve Python 3.10 o successivo")
    version = git(HERE, "--version")
    match = re.search(r"git version (\d+)\.(\d+)", version)
    check(match and tuple(map(int, match.groups())) >= (2, 31), "Serve Git 2.31 o successivo")
    print("Controllo file del kit con", version, flush=True)
    spec = verify_files()
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".eidolon-") as scratch:
        root = Path(scratch) / "sources"
        templates = Path(scratch) / "templates"
        root.mkdir()
        templates.mkdir()
        for name in NAMES:
            restore_one(root, name, spec["repositories"][name], templates)
        subprocess.run([sys.executable, "-I", "-B", str(HERE / "qa-entry/verify.py"), str(root), "sources"],
                       check=True, env=ENV)
        check(not target.exists() and not target.is_symlink(), "Destinazione già occupata")
        root.rename(target)
    print("Ripristino verificato in", target)
    print("Per preparare il pacchetto Campaign su un host autorizzato, leggere WIN64.md.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"STOP: {error}")
