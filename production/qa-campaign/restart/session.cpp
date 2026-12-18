#include "services.h"
#include "methods.inc"
#include <cassert>
#include <sstream>
using Store = UGameplayStatics;

// Compare the re-encoded in-memory object, not just the two copies of the input file.
struct Harness {
    static bool RestoredAllFields(const CampaignType& campaign) {
        const auto fields = Store::Fields(*campaign.State.Get());
        static_assert(std::tuple_size_v<decltype(fields)> == 29);
        std::ostringstream active;
        std::apply([&](const auto&... f){ (Store::Field(active, f), ...); }, fields);
        std::ifstream input(Store::Filename(EidolonCampaignProbe::Get().Slot));
        std::ostringstream saved;
        saved << input.rdbuf();
        return active.str() == saved.str();
    }
};

// Use the campaign's chapter IDs, types, targets and dialogue counts. No UE JSON loader.
bool UEidolonCampaignSubsystem::LoadDefinitions() {
    const auto Chapter = [this](int id, const char* type, int target, int lines) {
        FEidolonChapter chapter;
        chapter.Id = id;
        chapter.Type = type;
        chapter.Target = target;
        chapter.Dialogue.resize(lines);
        Chapters.push_back(chapter);
    };
#include "all.inc"
    return Chapters.Num() == 26;
}

static void Travel(const char* destination) {
    assert(Store::Travel.size() == 1);
    assert(Store::Travel.back() == std::string("/Game/Eidolon/Maps/") + destination);
    WorldFixture.Level = destination;
    Store::Travel.clear();
}

static void Play(CampaignType& campaign, AEidolonValdrisPrologueGameMode& home) {
    auto* player = &Store::Player;
    assert(campaign.CurrentChapter().Id == 1);
    EidolonCampaignProbe::Motion motion;
    for (int i = 0; i < 13; ++i)
        ObserveMovement(motion.Observe(true, i * 10, 0, 1.0 / 60, 600));
    const auto dialogue = campaign.CurrentChapter().Dialogue.Num();
    for (int i = 0; i <= dialogue; ++i) home.Interact(player);
    assert(campaign.CurrentChapter().Id == 2);
    home.QuestInteraction.Nearby = Registration;
    home.Interact(player);
    home.QuestInteraction.Nearby = Descent;
    home.Interact(player);
    Travel("AbyssFloor001");
    AEidolonAbyssFloorGameMode floor(campaign);
    floor.OnBoundMap();
    floor.Interactions.Nearby = ArrivalStep;
    floor.ArriveAtFloor(campaign, *player);
    assert(CrawlerCount == 2 && campaign.GetFirstDescentCursor() == EncounterStep);
    floor.ConfirmCrawlerDefeat(floor.Enemies[0]);
    floor.ConfirmCrawlerDefeat(floor.Enemies[0]); // stale duplicate
    assert(campaign.GetFirstDescentCursor() == EncounterStep);
    floor.ConfirmCrawlerDefeat(floor.Enemies[1]);
    floor.Interactions.Nearby = AnomalyStep;
    floor.Interact(player);
    assert(floor.bAnomalyObserved && campaign.GetFirstDescentCursor() == AnomalyStep);
    floor.Interact(player);
    floor.Interactions.Nearby = SurfaceStep;
    floor.Interact(player);
    Travel("ValdrisPrologue");
    AEidolonValdrisPrologueGameMode returned(campaign);
    returned.OnBoundMap();
    assert(campaign.GetFirstDescentCursor() == Dormitory);
    returned.QuestInteraction.Nearby = Dormitory;
    returned.Interact(player);
    assert(!campaign.HasVeyrEvidence() && campaign.GetFirstDescentCursor() == Reveal);
    returned.QuestInteraction.Nearby = Reveal;
    returned.Interact(player);
    assert(IsNoahCheckpoint(campaign) && Store::Writes == 8);
}

int main(int argc, char** argv) {
    assert(argc >= 2 && std::getenv("TEST_RUN"));
    const std::string mode(argv[1]);
    for (int i = 2; i < argc; ++i) FCommandLine::Args += std::string(" ") + argv[i] + " ";
    Store::DropMemory = mode == "lost-memory";
    FSubsystemCollectionBase collection;
    CampaignType campaign;
    campaign.Initialize(collection);
    AEidolonValdrisPrologueGameMode home(campaign);
    home.OnBoundMap();
    if (mode == "first") Play(campaign, home);
    else {
        assert(Store::Writes == 0);
        if (mode == "resume") assert(IsNoahCheckpoint(campaign) && Harness::RestoredAllFields(campaign));
        if (mode == "lost-memory")
            assert(campaign.CurrentChapter().Id == 3 && !IsNoahCheckpoint(campaign) && !Harness::RestoredAllFields(campaign));
        if (mode == "invalid" || mode == "invalid-data")
            assert(campaign.CurrentChapter().Id == 1 && !campaign.BeginValdrisFirstDescent() && Store::Writes == 0);
    }
    campaign.Deinitialize();
}
