"""Inspect the current GLBs and their manifest hashes. No patch application."""
import hashlib
import json
from pathlib import Path
import struct
import subprocess

ROOT = Path(__file__).resolve().parents[3]
GAME = ROOT / "eidolon-game"
TOOLS = ROOT / "eidolon-tools"


def revision(repo):
    return subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()


def inventory(path):
    data = path.read_bytes()
    magic, version, length, extent, chunk = struct.unpack_from("<4sIII4s", data)
    if (magic, version, length, chunk) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError(path)
    doc = json.loads(data[20:20 + extent])
    normal = [
        p for mesh in doc["meshes"] for p in mesh["primitives"]
        if "material" in p and "normalTexture" in doc["materials"][p["material"]]
    ]
    return {
        "path": path.relative_to(ROOT).as_posix(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "normal_mapped": len(normal),
        "missing_tangent": sum("TANGENT" not in p["attributes"] for p in normal),
        "skins": len(doc.get("skins", [])),
        "animations": len(doc.get("animations", [])),
    }


def main():
    source = GAME / "ContentSource"
    master = inventory(TOOLS / "previews/art-fidelity/crawler/CatacombCrawler.glb")
    art = json.loads((source / "FirstDescent/manifest.json").read_bytes())
    take = json.loads((source / "FirstDescentRig/rig.json").read_bytes())
    if not master["sha256"] == art["crawler_source_sha256"] == take["master"]:
        raise ValueError("Check the master recorded in both Crawler manifests")

    entries = [master]
    for key in ("Crawler", "Veyr", "Toy"):
        mesh = art["meshes"][key]
        row = inventory(source / "FirstDescent" / mesh["file"])
        if row["sha256"] != mesh["sha256"]:
            raise ValueError(row["path"])
        entries.append(row)

    rig = inventory(source / "FirstDescentRig/SK_CrawlerStrike.glb")
    if rig["sha256"] != take["sha256"]:
        raise ValueError(rig["path"])
    entries.append(rig)
    print(json.dumps({
        "game": revision(GAME), "tools": revision(TOOLS), "assets": entries
    }, indent=2))


if __name__ == "__main__":
    main()
