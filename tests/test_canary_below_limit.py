from scripts.canary import CANARY_LIMIT, below_limit, within_limit


def test_the_limit_itself_is_below_no_limit():
    assert not below_limit(CANARY_LIMIT)


def test_below_the_limit_is_below():
    assert below_limit(CANARY_LIMIT - 1)


def test_below_limit_and_within_limit_disagree_at_the_limit():
    assert within_limit(CANARY_LIMIT)
    assert not below_limit(CANARY_LIMIT)
