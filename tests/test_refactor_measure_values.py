import pytest

from lejaren.notation.measure import Measure 

from lejaren.notation._refactor_measure_values import _refactor_measure_values

@pytest.mark.parametrize("time_sig, factor",
    [((4,4), (x*0.1)) for x in range(1,10)]
    + [((4,4), x) for x in range(1,10)]
                         )

def test_refactor(time_sig, factor):
    m = Measure(time_sig,factor)
    new_m = _refactor_measure_values(m)
    assert new_m
    assert new_m.measure_factor == 1