import pytest

from sloperator.runner import run_source


def test_not_operator():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "❌ ✅ ✅\n"


@pytest.mark.parametrize(
    ("literal", "type_name"),
    [
        ("1", "number"),
        ("“hi”", "string"),
    ],
)
def test_not_operator_rejects_non_booleans(literal: str, type_name: str):
    result = run_source(f"hallucinate(!{literal})✨")
    assert result.exit_code == 1
    assert result.stderr == (
        f"SlopLang runtime error at line 1: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
