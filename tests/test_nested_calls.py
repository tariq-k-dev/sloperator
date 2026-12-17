from sloperator.lexer import tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Call, ExprStmt, FunctionDecl, Literal, Variable


def parse_source(source: str):
    return parse(tokenize(source))


def test_nested_call_is_parsed_as_an_argument():
    source = """clanker add(left, right) {
    ship left + right✨
}
hallucinate(add(1, 2))✨"""
    declaration, statement = parse_source(source)
    assert isinstance(declaration, FunctionDecl)

    assert isinstance(statement, ExprStmt)
    outer = statement.expression
    assert isinstance(outer, Call)
    assert isinstance(outer.callee, Variable) and outer.callee.name.lexeme == "hallucinate"
    assert len(outer.arguments) == 1

    inner = outer.arguments[0]
    assert isinstance(inner, Call)
    assert isinstance(inner.callee, Variable) and inner.callee.name.lexeme == "add"
    first, second = inner.arguments
    assert isinstance(first, Literal) and first.value == 1
    assert isinstance(second, Literal) and second.value == 2
