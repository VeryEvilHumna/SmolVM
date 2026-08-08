# Copyright 2026 Celesto AI
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""opencode CLI preset (https://opencode.ai)."""

from __future__ import annotations

from smolvm.presets._scripts import NODE20_BOOTSTRAP, npm_install_global
from smolvm.presets._types import HostConfigCopy, Preset

OPENCODE_CONFIG_INCLUDE_PATTERNS: tuple[str, ...] = (
    "opencode.json",
    "opencode.jsonc",
    "tui.json",
    "tui.jsonc",
    "*.md",
    "agents",
    "agents/**",
    "commands",
    "commands/**",
    "modes",
    "modes/**",
    "plugins",
    "plugins/**",
    "skills",
    "skills/**",
    "themes",
    "themes/**",
    "tools",
    "tools/**",
)

OPENCODE_CONFIG_EXCLUDE_PATTERNS: tuple[str, ...] = (
    ".gitignore",
    "node_modules",
    "node_modules/**",
    "package.json",
    "package-lock.json",
)

OPENCODE_HOST_CONFIGS: tuple[HostConfigCopy, ...] = (
    HostConfigCopy(
        host_path="~/.local/share/opencode/auth.json",
        guest_path="/root/.local/share/opencode/auth.json",
        file_mode=0o600,
    ),
    HostConfigCopy(
        host_path="~/.config/opencode",
        guest_path="/root/.config/opencode",
        include_patterns=OPENCODE_CONFIG_INCLUDE_PATTERNS,
        exclude_patterns=OPENCODE_CONFIG_EXCLUDE_PATTERNS,
    ),
)

OPENCODE_PRESET = Preset(
    name="opencode",
    summary="Start a sandbox with the opencode CLI preinstalled.",
    setup_script=NODE20_BOOTSTRAP,
    install_script=npm_install_global("opencode-ai"),
    host_env_vars=("ANTHROPIC_API_KEY", "OPENAI_API_KEY"),
    host_configs=OPENCODE_HOST_CONFIGS,
    launch_command="opencode",
    no_env_hint=(
        "No API key found. Set ANTHROPIC_API_KEY or OPENAI_API_KEY on your"
        " machine, or run /connect inside the sandbox to sign in."
    ),
)
