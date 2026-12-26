from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt
from sloperator.runner import run_source


def parse_expression(source: str):
    (statement,) = parse(tokenize(source))
    assert isinstance(statement, ExprStmt)
    return statement.expression


def test_comparison_binds_tighter_than_equality():
    expr = parse_expression("1 < 2 == ✅✨")

    assert isinstance(expr, Binary) and expr.operator.type is TokenType.EQUAL_EQUAL
    assert isinstance(expr.left, Binary) and expr.left.operator.type is TokenType.LESS


def test_comparison_is_evaluated_before_equality():
    result = run_source("hallucinate(1 < 2 == ✅)✨")

    assert result.stdout == "✅\n"
    assert result.stderr == ""
