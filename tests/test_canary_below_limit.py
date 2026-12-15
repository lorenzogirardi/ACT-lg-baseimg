from scripts.canary import CANARY_LIMIT, below_limit, within_limit


def test_below_the_limit_is_true():
    assert below_limit(CANARY_LIMIT - 1)


def test_the_limit_itself_is_not_below_the_limit():
    assert not below_limit(CANARY_LIMIT)


def test_above_the_limit_is_not_below_the_limit():
    assert not below_limit(CANARY_LIMIT + 1)


def test_within_limit_still_allows_the_limit_itself():
    assert within_limit(CANARY_LIMIT)
    assert not within_limit(CANARY_LIMIT + 1)


def test_the_two_helpers_differ_only_at_the_limit():
    assert within_limit(CANARY_LIMIT) != below_limit(CANARY_LIMIT)
    assert within_limit(CANARY_LIMIT - 1) == below_limit(CANARY_LIMIT - 1)
