"""Tests for the 'polybot mcp mode' CLI command."""

from __future__ import annotations

from click.testing import CliRunner

from polybot.cli import cli
from polybot.config import get_settings
from polybot.mcp.handlers import ALLOWED_CLI_COMMANDS


def test_mcp_mode_refuses_and_prints_env_instructions() -> None:
    """'polybot mcp mode' does not mutate runtime settings and tells the operator how to change mode."""
    original_mode = get_settings().mcp.ai_trading_mode
    result = CliRunner().invoke(cli, ["mcp", "mode", "live"])

    assert result.exit_code != 0
    assert "MCP_AI_TRADING_MODE=live" in result.output
    assert "restart" in result.output.lower()
    assert "Live trading mode enabled" not in result.output
    assert get_settings().mcp.ai_trading_mode == original_mode


def test_mcp_mode_prints_requested_mode_for_shadow_and_disabled() -> None:
    """The printed .env line matches whichever valid mode was requested."""
    for mode in ("shadow", "disabled"):
        result = CliRunner().invoke(cli, ["mcp", "mode", mode])
        assert result.exit_code != 0
        assert f"MCP_AI_TRADING_MODE={mode}" in result.output


def test_mcp_mode_remains_human_only() -> None:
    """'mcp mode' must stay outside ALLOWED_CLI_COMMANDS."""
    assert "mode" not in ALLOWED_CLI_COMMANDS.get("mcp", [])
