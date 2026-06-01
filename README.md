# Auralogs for Codex

Codex plugin for installing [Auralogs](https://auralogs.ai) SDKs in application codebases and preparing MCP access for AI agents.

This is the Codex counterpart to the Claude Code skill: it helps Codex add Auralogs logging without making users copy logs into chat.

## What It Does

- Detects common project stacks from local files.
- Installs the right Auralogs SDK package.
- Adds safe `.env` plumbing for ingest keys.
- Inserts initialization code that reads from environment variables.
- Preserves existing logging libraries.
- Optionally guides MCP read-key setup so Codex can query production logs.

## Supported Stacks

| Stack | SDK |
|---|---|
| JavaScript / TypeScript | `auralogs-sdk` |
| Python | `auralogs` |
| Java | `ai.auralogs:auralogs-core` |
| Go | `github.com/auralogs-ai/auralogs-go` |
| Rust | `auralogs` |
| Swift | `auralogs-swift` |
| C++ | `auralogs-cpp` |
| Godot | `auralogs-godot` |

The skill is conservative: it asks before editing ambiguous monorepos or unclear entrypoints.

## Install

Install this repository through the Codex app's plugin install flow using:

```text
https://github.com/auralogs-ai/auralogs-codex
```

If your Codex environment uses marketplace files instead of direct repository URLs, add this repository as a plugin source in that marketplace.

## Usage

From the project you want to instrument, ask Codex:

> Use $auralogs-sdk-setup to install Auralogs in this project.

Codex will ask for:

- `AURALOG_INGEST_KEY` (`aura_*`)
- `AURALOG_PROJECT_ID`
- Optional read key (`aura_read_*`) for verification and MCP setup

The plugin never commits, pushes, or writes secrets into tracked source files unless you explicitly ask Codex to do broader repository work.

## Development

Validate the plugin structure:

```bash
python3 ~/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py .
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/auralogs-sdk-setup
```

Run the detector manually:

```bash
python3 skills/auralogs-sdk-setup/scripts/detect_project.py /path/to/project
```

## Related

- [Auralogs](https://auralogs.ai)
- [Auralogs docs](https://docs.auralogs.ai)
- [Auralogs Claude skill](https://github.com/auralogs-ai/claude-skill)
