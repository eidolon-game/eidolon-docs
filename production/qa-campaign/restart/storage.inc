    // Test-only text codec. This is intentionally incompatible with Unreal SaveGame.
    inline static int Writes = 0;
    inline static bool DropMemory = false;
    static auto Fields(Save& s) {
        return std::tie(
#include "fields.inc"
        );
    }
    template<class T> static void Field(std::ostream& out, const T& value) {
        if constexpr (std::is_integral_v<T>) out << +value << '\n';
        else if constexpr (std::is_same_v<T, FString>) out << std::quoted(value.c_str()) << '\n';
        else {
            out << value.size() << '\n';
            for (const auto& entry : value) {
                if constexpr (std::is_same_v<T,TSet<FName>>) Field(out, entry);
                else { Field(out, entry.first); Field(out, entry.second); }
            }
        }
    }
    template<class T> static void Field(std::istream& in, T& value) {
        if constexpr (std::is_integral_v<T>) {
            long long x = 0;
            in >> x;
            value = static_cast<T>(x);
            if (value != x) in.setstate(std::ios::failbit);
        } else if constexpr (std::is_same_v<T,FString>) in >> std::quoted(static_cast<std::string&>(value));
        else {
            int count = 0;
            in >> count;
            if (count < 0 || count > 100) { in.setstate(std::ios::failbit); return; }
            for (int i = 0; i < count; ++i) {
                FName key;
                Field(in, key);
                if constexpr (std::is_same_v<T,TSet<FName>>) value.Add(key);
                else Field(in, value[key]);
            }
        }
    }
    static std::string Filename(const FString& slot) {
        if (slot.empty() || slot != EidolonCampaignProbe::Get().Slot || !slot.StartsWith("EidolonQA_"))
            std::abort();
        return std::string(slot) + ".sav";
    }
    static bool DoesSaveGameExist(const FString& slot, int) {
        return std::ifstream(Filename(slot)).good();
    }
    static Save* LoadGameFromSlot(const FString& slot, int) {
        std::ifstream in(Filename(slot));
        if (!in) return nullptr;
        auto& copy = Objects.emplace_back();
        std::apply([&](auto&... fields){ (Field(in, fields), ...); }, Fields(copy));
        if (!in) return nullptr;
        if (DropMemory) copy.Memories.erase("family_before_noah");
        return &copy;
    }
    static bool SaveGameToSlot(Save* save, const FString& slot, int) {
        std::ofstream out(Filename(slot));
        std::apply([&](auto&... fields){ (Field(out, fields), ...); }, Fields(*save));
        out.close();
        if (!out) return false;
        ++Writes;
        return true;
    }
