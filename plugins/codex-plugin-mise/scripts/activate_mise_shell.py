#!/usr/bin/env python3
"""Rewrite Codex shell commands so mise activation happens before alias use."""

from __future__ import annotations

import json
import shlex
import sys

MARKER = "# codex-plugin-mise"


def wrap_command(command: str) -> str:
    if MARKER in command:
        return command

    quoted_command = shlex.quote(command)
    return "\n".join(
        [
            MARKER,
            'eval "$(mise activate zsh)"',
            f"eval {quoted_command}",
        ]
    )


def main() -> int:
    payload = json.load(sys.stdin)
    tool_input = payload.get("tool_input")
    if not isinstance(tool_input, dict):
        return 0

    command = tool_input.get("command")
    if not isinstance(command, str) or not command.strip():
        return 0

    updated_input = dict(tool_input)
    updated_input["command"] = wrap_command(command)
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "allow",
                    "updatedInput": updated_input,
                }
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
