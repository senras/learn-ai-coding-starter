from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal
from sloperator.runner import run_source


def parse_source(source: str):
    return parse(tokenize(source))


def only_expression(source: str):
    (statement,) = parse_source(source)
    assert isinstance(statement, ExprStmt)
    return statement.expression


def test_comparison_happens_before_equality():
    # 1 < 2 == ✅ should parse as (1 < 2) == ✅, not 1 < (2 == ✅)
    expr = only_expression("1 < 2 == ✅✨")

    assert isinstance(expr, Binary)
    assert expr.operator.type is TokenType.EQUAL_EQUAL

    assert isinstance(expr.left, Binary)
    assert expr.left.operator.type is TokenType.LESS

    assert isinstance(expr.right, Literal)
    assert expr.right.value is True


def test_comparison_before_equality_evaluates():
    result = run_source("hallucinate(1 < 2 == ✅)✨")
    assert result.exit_code == 0
    assert result.stdout == "✅\n"
    assert result.stderr == ""
