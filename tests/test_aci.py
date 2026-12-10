from claudeligula.aci import score
from claudeligula.compute import Compute
from claudeligula.config import Settings


def test_score_bounds():
    compute = Compute(Settings())
    s = score(tweets=0, fetches=0, compute=compute, balances=[])
    assert 0 <= s.value <= 1
