from passguard import *


def rating(pw):
    score, tips = check_password(pw)
    return get_rating(score, len(pw))


def test_short_is_weak():
    assert rating("abc123") == "Weak"


def test_common_with_year_is_weak():
    assert rating("Password2024!") == "Weak"


def test_hello_with_year_is_weak():
    assert rating("Hello2024") == "Weak"


def test_medium():
    assert rating("Mango#47pz") == "Medium"


def test_strong():
    assert rating("Blue!Tiger_42river") == "Strong"


def test_sequence():
    assert has_sequence("xxqwerxx")


def test_repeat():
    assert has_repeat("heyaaa")


def test_year():
    assert has_year("ravi2004")


def test_entropy():
    assert round(get_entropy("abcd"), 1) == 18.8