from core.blank_check import is_blank


def test_is_blank_returns_false_for_non_empty_string():
    assert is_blank("hi") == False


def test_is_blank_returns_true_for_empty_string():
    assert is_blank("")


def test_is_blank_returns_true_for_whitespace_string():
    assert is_blank(" ")
