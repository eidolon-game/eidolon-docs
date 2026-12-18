"""Private Win64 host preflight and unattended build for the Campaign UE 5.6 kit."""
import argparse
import ctypes as ct
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import uuid
from zipfile import BadZipFile, ZipFile

GAME = "c04ceac48098cd278692f2b53e49cfa4fbefa006"
GIB = 1024 ** 3
ENGINE_FILES = ("Binaries/Win64/UnrealEditor.exe", "Binaries/Win64/UnrealEditor-Cmd.exe",
                "Build/BatchFiles/Build.bat", "Build/BatchFiles/RunUAT.bat")
VC_FILES = ("bin/Hostx64/x64/cl.exe", "bin/Hostx64/x64/link.exe",
            "include/vector", "lib/x64/libcmt.lib")


def require(ok, error):
    if not ok:
        raise ValueError(error)


def digest(file):
    h = hashlib.sha256()
    for block in iter(lambda: file.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()


def version(text):
    match = re.search(r"\d+\.\d+(?:\.\d+){0,2}", text)
    return tuple(map(int, match.group().split("."))) if match else ()


def complete(root, files):
    return all((root / f).is_file() and (root / f).stat().st_size > 0 for f in files)


def query(*cmd):
    return subprocess.check_output(cmd, encoding="utf-8", errors="replace",
                                   stdin=subprocess.DEVNULL, timeout=30).strip()


def require_host():
    require(sys.version_info >= (3, 10), "Python 3.10+")
    require(sys.platform == "win32" and platform.machine().lower() in ("amd64", "x86_64")
            and ct.sizeof(ct.c_void_p) == 8, "Windows x64 con Python x64")
    require(not any(os.environ.get(k) for k in ("GITHUB_ACTIONS", "GITHUB_EVENT_NAME", "GITHUB_SHA")),
            "Usare una VM privata dedicata fuori da GitHub Actions")


def engine(root):
    require(root and Path(root).is_absolute(), "UE_ROOT assoluto richiesto")
    base = Path(root) / "Engine"
    v = json.loads((base / "Build/Build.version").read_text(encoding="utf-8-sig"))
    require((v.get("MajorVersion"), v.get("MinorVersion")) == (5, 6), "Serve Unreal 5.6")
    require(complete(base, ENGINE_FILES), "Editor Win64, Build.bat o RunUAT.bat assenti")
    print("UE", "5.6." + str(v.get("PatchVersion", "?")), "CL", v.get("Changelist", "?"))
    return base


def dotnet(base):
    # Prefer the SDK adjacent to UE. Do not run binaries discovered in the kit.
    tools = list((base / "Binaries/ThirdParty/DotNet").glob("8.*/win-x64/dotnet.exe"))
    if shutil.which("dotnet.exe"):
        tools.append(Path(shutil.which("dotnet.exe")))
    for tool in tools:
        sdks = query(str(tool), "--list-sdks").splitlines()
        if any(line.startswith("8.") for line in sdks):
            return next(line.split()[0] for line in sdks if line.startswith("8."))
    raise ValueError("SDK .NET 8 di UE o di sistema assente")


def compiler(vswhere):
    for workload in ("NativeGame", "NativeDesktop", "VCTools"):
        paths = query(str(vswhere), "-products", "*", "-version", "[17.8,18.0)", "-requires",
                      "Microsoft.VisualStudio.Workload." + workload,
                      "Microsoft.VisualStudio.Component.VC.Tools.x86.x64", "-format", "json", "-utf8")
        for vs in json.loads(paths.lstrip("\ufeff")):
            vsver = vs["installationVersion"]
            if not (17, 8) <= version(vsver) < (18, 0):
                continue
            root = Path(vs["installationPath"]) / "VC/Tools/MSVC"
            for vc in sorted(root.glob("14.*"), key=lambda p: version(p.name), reverse=True):
                if version(vc.name) >= (14, 38, 33130) and complete(vc, VC_FILES):
                    return vsver, workload, vc.name
    raise ValueError("VS 2022 17.8+, workload C++ e MSVC x64 14.38.33130+ richiesti")


def sdk_root():
    import winreg
    for view in (winreg.KEY_WOW64_32KEY, winreg.KEY_WOW64_64KEY):
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows Kits\Installed Roots",
                                0, winreg.KEY_READ | view) as k:
                return Path(winreg.QueryValueEx(k, "KitsRoot10")[0])
        except FileNotFoundError:
            continue
    raise ValueError("Windows SDK KitsRoot10 assente")


def sdk(root):
    for inc in sorted((root / "Include").glob("10.*"), key=lambda p: version(p.name), reverse=True):
        v = inc.name
        if (version(v) >= (10, 0, 19041, 0) and complete(inc, ("um/Windows.h", "ucrt/stdio.h"))
                and complete(root, (f"Lib/{v}/um/x64/kernel32.lib", f"Lib/{v}/ucrt/x64/ucrt.lib",
                                    f"bin/{v}/x64/rc.exe"))):
            return v
    raise ValueError("Windows SDK x64 10.0.19041.0+ incompleto")


def build_host(work, reserve):
    require(not work.exists() and not work.is_symlink() and work.parent.is_dir(),
            "Usare una nuova cartella di lavoro sotto una directory esistente")
    require(reserve > 0, "Riserva disco positiva richiesta")
    free = shutil.disk_usage(work.parent).free / GIB
    print(f"Spazio libero sul volume di lavoro {free:.1f} GiB")
    require(free >= reserve, f"Riserva locale di {reserve} GiB non disponibile")
    base = engine(os.environ.get("UE_ROOT"))
    print(".NET SDK", dotnet(base))
    locator = Path(os.environ["ProgramFiles(x86)"]) / "Microsoft Visual Studio/Installer/vswhere.exe"
    print("VS, workload, MSVC disponibili", *compiler(locator))
    print("Windows SDK", sdk(sdk_root()))
    git = query("git.exe", "--version")
    lfs = query("git.exe", "lfs", "version")
    ps = query("pwsh.exe", "-NoLogo", "-NoProfile", "-NonInteractive",
               "-Command", "$PSVersionTable.PSVersion.ToString()")
    require(version(git) >= (2, 31) and lfs.startswith("git-lfs/") and version(ps) >= (7, 0),
            "Git 2.31+, Git LFS e PowerShell 7 richiesti")
    print(git, lfs.split()[0], "PowerShell", ps)
    return base.parent


def interactive():
    # Session 0 and a service desktop are insufficient even when a GPU is attached.
    session = ct.c_uint32()
    kernel, user = ct.WinDLL("kernel32"), ct.WinDLL("user32")
    if not kernel.ProcessIdToSessionId(os.getpid(), ct.byref(session)) or not session.value:
        return False
    # Query only the connection state of this session, never a user or machine name.
    wts = ct.WinDLL("wtsapi32")
    state, size = ct.POINTER(ct.c_int)(), ct.c_uint32()
    if not wts.WTSQuerySessionInformationW(None, session, 8, ct.byref(state), ct.byref(size)):
        return False
    try:
        if size.value < 4 or not state or state[0] != 0:  # WTSActive
            return False
    finally:
        wts.WTSFreeMemory(state)
    user.OpenInputDesktop.restype = ct.c_void_p
    desktop = user.OpenInputDesktop(0, False, 1)  # DESKTOP_READOBJECTS
    if not desktop:
        return False
    user.CloseDesktop(ct.c_void_p(desktop))
    return user.GetSystemMetrics(80) > 0  # SM_CMONITORS


def graphics():
    # D3D_DRIVER_TYPE_HARDWARE only. No WARP fallback. No output devices retained.
    level = ct.c_uint32()
    dx11 = ct.WinDLL("d3d11").D3D11CreateDevice
    hr = dx11(None, 1, None, 0, None, 0, 7, None, ct.byref(level), None)
    require(hr >= 0 and level.value >= 0xB000, "D3D11 hardware FL11_0 assente")
    iid = uuid.UUID("189819f1-1db6-4b57-be54-1821339b85f7").bytes_le  # ID3D12Device
    hr = ct.WinDLL("d3d12").D3D12CreateDevice(None, 0xB000, ct.c_char_p(iid), None)
    require(hr >= 0, "Adattatore predefinito senza D3D12 FL11_0")
    return "D3D11 hardware e D3D12 FL11_0"


def launch(command, work, environment):
    print("Esecuzione", Path(command[0]).name, flush=True)
    subprocess.run(command, cwd=work, env=environment, stdin=subprocess.DEVNULL, check=True)


def build(work, engine_root):
    kit = work / "Eidolon-Win64"
    root, src = work / "Candidato", work / "source"
    qa = kit / "qa-entry/verify.py"
    entry = src / "scripts/build/Invoke-StudioWin64.ps1"
    delivery = src / "Saved/StudioWin64/delivery"
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    temp = work / "temp"
    temp.mkdir()
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0",
               GIT_ALLOW_PROTOCOL="file", GIT_NO_REPLACE_OBJECTS="1", TEMP=str(temp), TMP=str(temp),
               POWERSHELL_TELEMETRY_OPTOUT="1", DOTNET_CLI_TELEMETRY_OPTOUT="1")
    python = [sys.executable, "-I", "-B"]
    commands = [
        [*python, kit / "Ripristina.py", root],
        ["git.exe", "clone", "--no-hardlinks", "--no-checkout", root / "eidolon-game", src],
        ["git.exe", "-C", src, "switch", "--detach", GAME],
        ["pwsh.exe", "-NoProfile", "-NonInteractive", "-File", entry, "-EngineRoot", engine_root,
         "-Campaign"],
        [*python, qa, root, "package", delivery],
    ]
    for cmd in commands:
        launch(cmd, work, env)
    print("Ricevuta e struttura Campaign verificate in", delivery, "- playtest da eseguire")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("play", help="Controlla la sessione grafica, senza avviare il gioco")
    for mode in ("check", "build"):
        sub = modes.add_parser(mode)
        sub.add_argument("--sha256", required=True, help="Digest from the independent handoff")
        sub.add_argument("--kit", type=Path, required=True)
        sub.add_argument("--work", type=Path, required=True)
        sub.add_argument("--reserve-gib", type=int, default=100)
    args = parser.parse_args(argv)
    require_host()
    if args.mode == "play":
        require(interactive(), "Sessione interattiva con desktop accessibile richiesta")
        print(graphics(), "- verificare a vista la finestra di gioco. Playtest da eseguire")
        return
    work = args.work.absolute()
    engine_root = build_host(work, args.reserve_gib)
    with args.kit.open("rb") as file:
        require(digest(file) == args.sha256.lower(), "SHA-256 ZIP Campaign inatteso")
        print("SHA-256 kit", args.sha256.lower())
        with ZipFile(file) as z:
            spec = json.loads(z.read("Eidolon-Win64/manifest.json"))
            require(spec["repositories"]["eidolon-game"]["commit"] == GAME and
                    spec["build_target"]["engine"] == "5.6" and spec["build_target"]["mode"] == "Campaign",
                    "Kit incompatibile con Campaign 5.6")
        if args.mode == "check":
            print("Preflight build superato. Nessuna compilazione eseguita")
            return
        file.seek(0)
        work.mkdir()
        with ZipFile(file) as z:
            z.extractall(work)
    build(work, engine_root)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, BadZipFile, subprocess.SubprocessError) as error:
        sys.exit(f"STOP: {error}")
