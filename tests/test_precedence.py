import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal


def parse_source(source: str):
    return parse(tokenize(source))


def only_expression(source: str):
    (statement,) = parse_source(source)
    assert isinstance(statement, ExprStmt)
    return statement.expression


def test_multiplication_happens_before_addition():
    # 1 + 2 * 3 should parse as 1 + (2 * 3), not (1 + 2) * 3
    expr = only_expression("1 + 2 * 3✨")

    assert isinstance(expr, Binary)
    assert expr.operator.type is TokenType.PLUS

    assert isinstance(expr.left, Literal)
    assert expr.left.value == 1

    assert isinstance(expr.right, Binary)
    assert expr.right.operator.type is TokenType.STAR
    assert isinstance(expr.right.left, Literal)
    assert expr.right.left.value == 2
    assert isinstance(expr.right.right, Literal)
    assert expr.right.right.value == 3
