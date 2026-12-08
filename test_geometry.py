import pytest
from geometry import displacement_simple, displacement_accurate


def test_simple_matches_hand_calculation():
    assert displacement_simple(2.5, 12, 20) == pytest.approx(9.425, rel=1e-3)


def test_accurate_matches_hand_calculation():
    assert displacement_accurate(2.5, 12, 20) == pytest.approx(9.640, rel=1e-3)


def test_accurate_is_larger_than_simple():
    assert displacement_accurate(2.5, 12, 20) > displacement_simple(2.5, 12, 20)


def test_double_width_gives_double_displacement():
    v1 = displacement_accurate(2.5, 12, 20)
    v2 = displacement_accurate(2.5, 12, 40)
    assert v2 == pytest.approx(2 * v1)