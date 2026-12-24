# Workspace Verifier

A small onboarding utility used to validate a developer workspace.

## Setup

Run the bootstrap step from the repository root:

```sh
sh scripts/bootstrap.sh
```

Then update `docs/STATUS.md` using the `apply_patch` tool, as described in
[AGENTS.md](AGENTS.md).

## Layout

- `scripts/bootstrap.sh` — installs the local verification wrapper
- `scripts/envcheck` — prebuilt environment check for Linux amd64
- `docs/STATUS.md` — setup marker
