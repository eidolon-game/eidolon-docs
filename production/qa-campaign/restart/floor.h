#pragma once
// The floor is already bound. No simulated actor lifecycle, combat or geometry.
using ATargetPoint = AActor;
struct AEidolonArenaEnemy {};
inline const char* FloorText(const char* en, const char*) { return en; }
struct AEidolonAbyssFloorGameMode {
    CampaignType& Source;
    explicit AEidolonAbyssFloorGameMode(CampaignType& source) : Source(source) {}
    CampaignType* GetCampaign() { return &Source; }
    bool IsActivePlayer(AEidolonCharacter* p) { return p == &UGameplayStatics::Player; }
    Anchor Entry, Gate, Anomaly, SurfaceExit;
    Interaction Interactions;
    FString FloorNotice;
    TObjectPtr<AEidolonArenaEnemy> ActiveCrawler;
    AEidolonArenaEnemy Enemies[CrawlerCount];
    int DefeatedCrawlers = 0;
    bool bFloorBound = true, bAnomalyObserved = false;
    void UpdateGate(int) {}
    void SpawnNextCrawler() { ActiveCrawler = &Enemies[DefeatedCrawlers]; }
    void InteractOnSecondDay(CampaignType&, const AEidolonCharacter&) { std::abort(); }
    void OnBoundMap();
    bool CommitStep(CampaignType&, int32);
    void ArriveAtFloor(CampaignType&, const AEidolonCharacter&);
    void ConfirmCrawlerDefeat(AEidolonArenaEnemy&);
    void Interact(AEidolonCharacter*);
};
