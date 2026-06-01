# Auralogs SDK Matrix

Use current docs when available. This matrix provides package names, source repos, and fallback install commands.

| Stack | Package | Install | Docs | Source |
|---|---|---|---|---|
| JavaScript / TypeScript | `auralogs-sdk` | `pnpm add auralogs-sdk` / `npm install auralogs-sdk` | https://docs.auralogs.ai/javascript-sdk/installation/ | https://github.com/auralogs-ai/auralogs-js |
| Python | `auralogs` | `pip install auralogs` | https://docs.auralogs.ai/python-sdk/installation/ | https://github.com/auralogs-ai/auralogs-python |
| Java | `ai.auralogs:auralogs-core` | Gradle/Maven dependency | https://docs.auralogs.ai/java-sdk/installation/ | https://github.com/auralogs-ai/auralogs-java |
| Swift | Swift Package | `https://github.com/auralogs-ai/auralogs-swift` | https://docs.auralogs.ai/swift-sdk/installation/ | https://github.com/auralogs-ai/auralogs-swift |
| Go | `github.com/auralogs-ai/auralogs-go` | `go get github.com/auralogs-ai/auralogs-go` | Repo README | https://github.com/auralogs-ai/auralogs-go |
| Rust | `auralogs` | `cargo add auralogs` | Repo README | https://github.com/auralogs-ai/auralogs-rust |
| C++ | `auralogs::auralogs` | CMake from source/package | Repo README | https://github.com/auralogs-ai/auralogs-cpp |
| Godot | Godot addon | copy `addons/auralogs` | Repo README | https://github.com/auralogs-ai/auralogs-godot |

Canonical environment variables:

```text
AURALOG_INGEST_KEY=aura_...
AURALOG_PROJECT_ID=<uuid>
```

Use `AURALOG_INGEST_KEY` in source. Do not use older singular names such as `AURALOG_API_KEY` unless the user’s existing integration already depends on them.
