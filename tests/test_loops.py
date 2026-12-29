from sloperator.runner import run_source


def test_ralph_with_initially_false_condition_never_runs_body():
    result = run_source("ralph ❌ {\nhallucinate(“never”)✨\n}\n")
    assert result.stdout == ""
    assert result.stderr == ""
    assert result.exit_code == 0
