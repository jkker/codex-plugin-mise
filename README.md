# codex-plugin-mise

Codex plugin marketplace repository for activating mise before Codex shell tool
commands.

## What it does

The plugin installs a `PreToolUse` hook for shell commands. The hook rewrites
the pending command so Codex evaluates mise's zsh activation first:

```zsh
eval "$(mise activate zsh)"
```

Then it evaluates the original command. This makes mise-provided aliases and
tasks, such as `ctx7` and `gog`, available inside Codex shell tool sessions.

## Requirements

- `mise` is available on `PATH`
- Codex plugin support is enabled
- The shell tool is matched as `Bash` by the Codex hook runtime

## Install

From this marketplace repository:

```sh
codex plugin marketplace add Jkker/codex-plugin-mise
codex plugin add codex-plugin-mise@codex-plugin-mise
```

For local development from a checkout:

```sh
codex plugin marketplace add /path/to/codex-plugin-mise
codex plugin add codex-plugin-mise@codex-plugin-mise
```

## Repository layout

```text
.agents/plugins/marketplace.json
plugins/codex-plugin-mise/.codex-plugin/plugin.json
plugins/codex-plugin-mise/hooks/hooks.json
plugins/codex-plugin-mise/scripts/activate_mise_shell.py
```

The manifest points at `./hooks/hooks.json`, and the hook command uses
`${PLUGIN_ROOT}` so the plugin does not hardcode any user or checkout paths.
