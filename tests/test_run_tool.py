from core.tools import run_tool


def test_run_tool_returns_error_for_unknown_tool():
    assert run_tool("missing_tool", "{}") == "Error: unknown tool 'missing_tool'"
