#pragma once
#include <chrono>
#include <cstring>
#include <fstream>
#include <iomanip>
#include <type_traits>
#ifdef _WIN32
#include <process.h>
#else
#include <unistd.h>
#endif

// Minimal substitutes for the probe header's platform services. Only synthetic strings.
inline FName NAME_None;
template<class T> T* NewObject(CampaignType*) { Objects.emplace_back(); return &Objects.back(); }
inline FString operator+(FString lhs, const FString& rhs) { lhs.append(rhs); return lhs; }
struct FCommandLine {
    inline static std::string Args;
    static const char* Get() { return Args.c_str(); }
};
struct FCString {
    static const char* Stristr(const char* args, const char* key) { return std::strstr(args, key); }
};
struct FParse {
    static bool Param(const char* args, const char* key) {
        return std::string(args).find(std::string(" -") + key + " ") != std::string::npos;
    }
    static bool Value(const char* args, const char* key, FString& value) {
        const auto* start = std::strstr(args, key);
        if (!start) return false;
        start += std::strlen(key);
        value.assign(start, std::strcspn(start, " "));
        return true;
    }
};
enum class EGuidFormats { Digits };
struct FGuid {
    FString Value;
    static bool ParseExact(FString value, EGuidFormats, FGuid& result) {
        result.Value = value;
        return value.size() == 32 && value.find_first_not_of("0123456789abcdef") == FString::npos;
    }
    bool IsValid() const { return Value.find_first_not_of('0') != FString::npos; }
    static FGuid NewGuid() { return {FString(std::getenv("TEST_RUN"))}; }
    FString ToString(EGuidFormats) const { return Value; }
};
struct FDateTime {
    static FDateTime UtcNow() { return {}; }
    long long GetTicks() const {
        return std::chrono::duration_cast<std::chrono::nanoseconds>(
            std::chrono::system_clock::now().time_since_epoch()).count() / 100;
    }
};
struct FPlatformProcess {
    static unsigned GetCurrentProcessId() {
#ifdef _WIN32
        return _getpid();
#else
        return getpid();
#endif
    }
};
#include "World/EidolonCampaignProbe.h"
#include "World/EidolonProbeMotion.h"
