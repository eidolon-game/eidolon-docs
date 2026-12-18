"""Cross-process test of the frozen Development receipts. No UE, game or real saves."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import uuid

HERE = Path(__file__).resolve().parent
PINS = json.loads((HERE.parent / 'provenance.json').read_bytes())['repositories']


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def checkout(root, name):
    repo = root / name
    pin = PINS[name]
    def git(*args):
        return subprocess.check_output(['git', '--no-replace-objects', '-C', repo, *args], text=True).strip()
    require(git('rev-parse', 'HEAD') == pin['commit'] and git('rev-parse', 'HEAD^{tree}') == pin['tree']
            and not git('status', '--porcelain', '--untracked-files=all'), 'Require clean pinned ' + name)
    print(name, pin['commit'], flush=True)
    return repo


def replace_once(text, old, new):
    require(text.count(old) == 1, 'Review fixture at ' + old)
    return text.replace(old, new)


def generate(game, tmp):
    spec = importlib.util.spec_from_file_location('extract', game / 'tests/test_chapter_four_handoff.py')
    extract = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(extract)
    extract.generate(tmp)
    # Modify stand-ins in the temporary directory only. Never edit the game's method bodies.
    stub = (extract.FIXTURE / 'services.h').read_text(encoding='utf-8')
    for start, end, replacement in (
        ('inline void UEidolonCampaignSubsystem::Initialize', 'using Save =', 'using Super = UGameInstanceSubsystem;\n'),
        ('struct FCommandLine', 'struct FPackageName', '#include "runtime.h"\n'),
        ('    inline static std::map<FString,Save> Slots;', '    inline static std::vector<FName> Travel;', ''),
        ('    static bool DoesSaveGameExist', '    static AEidolonCharacter* GetPlayerCharacter',
         '    #include "storage.inc"\n'),
    ):
        require(stub.count(start) == stub.count(end) == 1, start)
        stub = stub[:stub.index(start)] + replacement + stub[stub.index(end):]
    for old, new in (
        ('#define UE_BUILD_DEVELOPMENT 0', '#define UE_BUILD_DEVELOPMENT 1'),
        ('#define UE_LOG(...) ((void)0)', r'''#define UE_LOG(Cat,Level,...) do { std::printf(__VA_ARGS__); std::putchar('\n'); } while(false)'''),
        ('    bool IsValidIndex(', '    int Num() const { return int(this->size()); }\n    bool IsValidIndex('),
        ('    bool IsValid() const { return false; }', '    bool IsValid() const { return true; }\n    int Num() const { return 4; }'),
        ('return Available && path == "/Game/Eidolon/Maps/AbyssFloor002";',
         'return Available && (path == "/Game/Eidolon/Maps/AbyssFloor001" || path == "/Game/Eidolon/Maps/ValdrisPrologue");'),
        ('bool CanInteract(AEidolonCharacter&, const AActor&, int,', 'bool CanInteract(const AEidolonCharacter&, const AActor&, int index,'),
        ('    { return false; }\n};\nstruct AEidolonValdris', '    { return Nearby == index; }\n};\nstruct AEidolonValdris'),
        ('    void RefreshHousehold()', '    void OnBoundMap();\n    void RefreshHousehold()'),
    ):
        stub = replace_once(stub, old, new)
    (tmp / 'services.h').write_text(stub, encoding='utf-8')
    for path in ('HAL/PlatformProcess.h', 'Misc/CommandLine.h', 'Misc/DateTime.h', 'Misc/Guid.h', 'Misc/Parse.h'):
        header = tmp / path
        header.parent.mkdir(exist_ok=True)
        header.touch()
    chapters = json.loads((game / 'Content/Eidolon/Data/campaign.json').read_bytes())['chapters']
    (tmp / 'all.inc').write_text(''.join(f'Chapter({c["id"]}, {json.dumps(c["type"])}, {c["target"]}, '
        f'{len(c.get("dialogue", []))});\n' for c in chapters), encoding='utf-8')
    def source(name):
        return (extract.SRC / name).read_text(encoding='utf-8')
    def piece(data, start, end):
        require(data.count(start) == 1, start)
        pos = data.index(start)
        return data[pos:data.index(end, pos)]
    logic = source('EidolonCampaignSubsystem.cpp')
    valdris = source('World/EidolonValdrisPrologueGameMode.cpp')
    floor = source('EidolonAbyssFloorGameMode.cpp')
    body = extract.body
    startup = body(logic, 'TraceCampaignCheckpoint', '    ')
    startup += ''.join(body(logic, name, prefix='UEidolonCampaignSubsystem::')
                       for name in ('NewCampaign', 'Initialize', 'Deinitialize', 'GetEnding'))
    startup += (tmp / 'producer.inc').read_text(encoding='utf-8')
    launch = body(valdris, 'StartPlay', prefix='AEidolonValdrisPrologueGameMode::')
    startup += 'void AEidolonValdrisPrologueGameMode::OnBoundMap()\n{\n' + launch[launch.index('    if (auto* Campaign = GetCampaign())'):]
    tick = body(source('EidolonCharacter.cpp'), 'Tick', prefix='AEidolonCharacter::')
    startup += 'void ObserveMovement(int Distance) {\n' + piece(tick, '        if (Distance > 0)', '    }') + '}\n'
    startup += piece(floor, '    const FString SurfaceMap', '    const TCHAR* FloorText')
    startup += body(floor, 'MakeEvent', '    ')
    startup += piece(source('EidolonAbyssFloorGameMode.h'), '    static constexpr int32 CrawlerCount', '\n') + '\n'
    startup += '#include "floor.h"\n'
    launch = body(floor, 'StartPlay', prefix='AEidolonAbyssFloorGameMode::')
    startup += ('void AEidolonAbyssFloorGameMode::OnBoundMap() {\n    auto* Campaign = GetCampaign();\n' +
                piece(launch, '    if (Campaign->CurrentChapter().Id != 2)', '    UpdateGate(Cursor);') + '}\n')
    startup += ''.join(body(floor, name, prefix='AEidolonAbyssFloorGameMode::') for name in
                       ('CommitStep', 'ArriveAtFloor', 'ConfirmCrawlerDefeat', 'Interact'))
    (tmp / 'methods.inc').write_text(startup, encoding='utf-8')
    print('Extended method extraction SHA256', hashlib.sha256(startup.encode()).hexdigest(), flush=True)


def exercise(game, tools, temp, sanitize):
    generate(game, temp)
    exe = temp / ('session.exe' if os.name == 'nt' else 'session')
    flags = ['-std=c++17', '-Wall', '-Wextra', '-Werror', '-pedantic', '-Wformat=2', '-Wno-format-nonliteral']
    if sanitize:
        flags.extend(['-fsanitize=address,undefined', '-fno-sanitize-recover=all', '-fno-omit-frame-pointer', '-no-pie'])
    subprocess.run([os.environ.get('CXX', 'c++'), *flags, '-I', temp, '-I', HERE,
                    '-I', game / 'Source/Eidolon', HERE / 'session.cpp', '-o', exe], check=True)
    profile = uuid.uuid4().hex
    name = 'EidolonQA_' + profile + '.sav'
    slot = temp / name
    # Deliberately inert bytes. The Tools CLI hashes them, no package verification is claimed.
    placeholder = temp / 'NOT-A-PACKAGE.txt'
    placeholder.write_bytes(b'OFFLINE TEST ONLY')
    ordinary = {temp / 'EidolonCampaign01.sav', temp / 'EidolonAuthoredCampaign01.sav'}
    for reserved in ordinary:
        reserved.write_bytes(b'unchanged')

    def session(mode, key=profile):
        log = temp / (mode + '.log')
        cmd = [exe, mode, '/Game/Eidolon/Maps/ValdrisPrologue', '-EidolonAuthoredCampaign',
               '-EidolonSmokeLog', '-EidolonSmokeProfile=' + key]
        result = subprocess.run(cmd, check=True, capture_output=True, cwd=temp,
                                env=dict(os.environ, TEST_RUN=uuid.uuid4().hex))
        require(not result.stderr, result.stderr.decode(errors='replace'))
        log.write_bytes(result.stdout)
        return log

    def snapshot(label):
        dest = temp / label / name
        dest.parent.mkdir()
        shutil.copyfile(slot, dest)
        return dest

    def verify(other, expect=None):
        command = [sys.executable, '-B', tools / 'scripts/check_campaign_resume.py', first, other,
                   '--first-descent', '--save-before', before, '--save-after', after,
                   '--package', placeholder, '--commit', PINS['eidolon-game']['commit']]
        result = subprocess.run(command, cwd=temp, capture_output=True, text=True)
        if expect:
            require(result.returncode != 0 and not result.stdout and expect in result.stderr, result.stderr)
            print('REJECT as expected', other.stem, expect)
            return
        require(result.returncode == 0, result.stderr)
        receipt = json.loads(result.stdout)
        require(receipt['playtest'] == 'pending human review' and receipt['completed'] == 'noah_reveal'
                and receipt['restored']['objective'] == 'meet_riven' and receipt['shutdown_and_restart']
                and receipt['checkpoint_sha256'] == hashlib.sha256(before.read_bytes()).hexdigest(), receipt)
        print('PASS two standalone processes | 8 writes, 29 fields re-encoded | Noah -> meet_riven | identical test bytes',
              receipt['checkpoint_sha256'])

    invalid = session('invalid', 'invalid')
    require(b'Invalid isolated campaign profile' in invalid.read_bytes() and not slot.exists(), 'bad profile')
    first = session('first')
    before = snapshot('before')
    second = session('resume')
    after = snapshot('after')
    require(first.read_bytes().count(b'operation=written') == 8 and
            second.read_bytes().count(b'operation=loaded') == 1, 'Expected eight writes and one load')
    verify(second)
    verify(session('lost-memory'), 'Expected matching checkpoint and objective')
    require(slot.read_bytes() == before.read_bytes(), 'Load changed stored bytes')
    verify(session('other-profile', uuid.uuid4().hex), 'Unexpected QA slot state')
    slot.write_bytes(b'truncated')
    invalid_data = session('invalid-data')
    require(b'Checkpoint write blocked' in invalid_data.read_bytes(), 'Occupied broken slot not protected')
    verify(invalid_data, 'Expected matching checkpoint and objective')
    require(slot.read_bytes() == b'truncated', 'Invalid data was overwritten')
    require(set(temp.glob('*.sav')) == ordinary | {slot}, 'Unexpected save file set')
    require(all(p.read_bytes() == b'unchanged' for p in ordinary), 'Normal slot touched')
    print('PASS malformed profile refused, truncated slot protected, normal test slots intact. Engine and Win64 not run.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path, help='Directory containing the clean Game and Tools checkouts')
    parser.add_argument('--sanitize', action='store_true')
    args = parser.parse_args()
    base = args.root.resolve()
    print('STANDALONE ONLY | Development probe, temporary text codec | sanitize:', args.sanitize)
    with tempfile.TemporaryDirectory(prefix='eidolon resume ') as tmp:
        exercise(checkout(base, 'eidolon-game'), checkout(base, 'eidolon-tools'), Path(tmp), args.sanitize)
