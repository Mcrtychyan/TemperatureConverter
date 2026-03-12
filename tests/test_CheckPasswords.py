import pytest
from src.CheckPasswords import CheckPasswords


@pytest.fixture
def checker():
    return CheckPasswords()

def test_valid_strong(checker):
    assert checker.check("Pass123!") == "medium"

def test_none_raises(checker):
    with pytest.raises(ValueError):
        checker.check(None)

def test_empty_raises(checker):
    with pytest.raises(ValueError):
        checker.check("")

def test_short_raises(checker):
    with pytest.raises(ValueError):
        checker.check("abc")

def test_banned_raises(checker):
    with pytest.raises(ValueError):
        checker.check("qwerty")