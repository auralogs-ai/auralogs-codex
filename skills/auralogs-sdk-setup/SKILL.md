---
name: auralogs-sdk-setup
description: Use when the user asks Codex to install, add, set up, or wire Auralogs logging in a codebase, including requests like "install Auralogs", "add Auralogs to this Next.js app", "instrument this service with Auralogs", or "connect this repo to Auralogs". Detects the project stack, installs the right SDK, adds safe environment-variable plumbing, inserts initialization code, and optionally helps configure MCP read access. Do not use for other observability products, generic logging advice, or debugging an already installed Auralogs integration unless the user asks to re-run setup.
---

# Auralogs SDK Setup

Install Auralogs in the codebase at the current working directory. The goal is to get logs flowing first; GitHub autofix and deeper automation are optional follow-ups after the SDK is working.

## Workflow

1. **Inspect the repo safely.**
   - Run `python3 <skill-dir>/scripts/detect_project.py .` if available.
   - If the script is unavailable, inspect only top-level project files first.
   - If this is a monorepo or multiple stacks are detected, ask which package/service to instrument before editing.

2. **Collect credentials.**
   Warn the user before accepting secrets:
   > Keys pasted into this chat may be stored in the conversation transcript. You can rotate them later from the Auralogs dashboard.

   Ask for:
   - Ingest key: `aura_*`
   - Project ID: UUID from the dashboard URL or settings
   - Optional read key: `aura_read_*`, only if they want verification or MCP setup now

3. **Read current SDK guidance.**
   Use `references/sdk-matrix.md` for package names and docs links. If network access is available, prefer the current docs page for the detected SDK before editing.

4. **Install the SDK with the project’s package manager.**
   Keep to the existing package manager and lockfile. Do not introduce a new package manager.

5. **Protect and write environment variables.**
   - Ensure `.env` is ignored before writing secrets.
   - Write the literal ingest key only to `.env`.
   - Write placeholders only to tracked files such as `.env.example`.
   - Use these canonical names:
     - `AURALOG_INGEST_KEY`
     - `AURALOG_PROJECT_ID`

6. **Insert initialization code.**
   - Never hardcode the ingest key in source.
   - Read from environment variables.
   - Place initialization in the earliest safe application entrypoint, after imports and before app/server startup.
   - If the entrypoint is ambiguous, ask before editing.

7. **Verify when possible.**
   - Run the project’s formatter/typecheck/test command when a source file changed.
   - If a read key was provided, emit a clearly named test log and search for it through Auralogs read access or the MCP setup path.
   - Delete temporary verification files before finishing.

8. **Report concisely.**
   Include files changed, package installed, env vars written, verification result, and any follow-up needed in the dashboard.

## Stack Guidance

Use existing local conventions first, then these defaults:

- **JavaScript/TypeScript:** install `auralogs-sdk`. Prefer `pnpm`, then `yarn`, then `npm`. For Next.js App Router, prefer `instrumentation.ts` when present or appropriate. For Vite/React, use `src/main.tsx` or `src/main.ts`.
- **Python:** install `auralogs`. Prefer Poetry, uv, or PDM if configured; otherwise use pip. Add `from auralogs import init, auralogs` and read keys with `os.environ`.
- **Java:** install `ai.auralogs:auralogs-core` and optionally `ai.auralogs:auralogs-slf4j`. Use the build system already present. Initialize with `System.getenv("AURALOG_INGEST_KEY")`.
- **Go:** install `github.com/auralogs-ai/auralogs-go`. Initialize from `os.Getenv("AURALOG_INGEST_KEY")`.
- **Rust:** install crate `auralogs`. Preserve existing `log` or `tracing` setup; add Auralogs alongside it.
- **Swift, C++, Godot:** follow the linked docs/repo README and ask before making broad project-structure changes.

## MCP Setup

If the user wants Codex to query logs after setup:

- Require a read key, not an ingest key.
- Do not write read keys into source.
- If the project already has MCP config, add Auralogs there.
- If the correct Codex MCP config location is unclear, provide the snippet and ask where to write it.
- Point the client at Auralogs MCP docs: `https://docs.auralogs.ai/read-api/setup/`.

## Safety Rules

- Never commit, push, or open a PR unless the user explicitly asks.
- Never put secrets in tracked files.
- Never replace an existing logger. Add Auralogs alongside pino, winston, Python logging, SLF4J, slog, tracing, etc.
- Do not install GitHub App/autofix during first SDK setup unless the user explicitly asks.
- Do not guess framework-specific error handlers. If a framework adapter is not documented, do the base SDK install and report the limitation.
