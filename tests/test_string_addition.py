import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("hallucinate(“” + “slop”)✨", "slop\n"),
        ("hallucinate(“slop” + “”)✨", "slop\n"),
        ("hallucinate(“café” + “✨”)✨", "café✨\n"),
    ],
)
def test_string_addition(source: str, expected: str):
    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == expected
