"""Tests for the new `below_limit` helper of the pipeline canary.

The existing tests/test_canary.py remains the specification of `within_limit` and is left untouched.
"""

from scripts.canary import CANARY_LIMIT, below_limit, within_limit


def test_strictly_below_the_limit_is_below():
    assert below_limit(CANARY_LIMIT - 1)


def test_the_limit_itself_is_not_below():
    assert not below_limit(CANARY_LIMIT)


def test_above_the_limit_is_not_below():
    assert not below_limit(CANARY_LIMIT + 1)


def test_within_limit_still_allows_the_limit_itself():
    assert within_limit(CANARY_LIMIT)


def test_within_limit_still_rejects_above_the_limit():
    assert not within_limit(CANARY_LIMIT + 1)
