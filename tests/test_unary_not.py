import pytest

from sloperator.runner import run_source


def test_unary_not_negates_booleans():
    result = run_source("hallucinate(!✅, !❌)✨")
    assert result.exit_code == 0
    assert result.stdout == "❌ ✅\n"
    assert result.stderr == ""


def test_unary_not_double_negation():
    result = run_source("hallucinate(!!✅, !!❌)✨")
    assert result.exit_code == 0
    assert result.stdout == "✅ ❌\n"
    assert result.stderr == ""


@pytest.mark.parametrize(
    ("literal", "type_name"),
    [("1", "number"), ("“hi”", "string")],
)
def test_unary_not_rejects_non_booleans(literal: str, type_name: str):
    result = run_source(f"hallucinate(!{literal})✨")
    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line 1: operand of unary '!' must be a boolean, "
        f"got {type_name}\n"
    )
