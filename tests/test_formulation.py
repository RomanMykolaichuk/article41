"""Illustrative mathematical checks, not experimental results."""
import pytest


def dot(w, z):
    return sum(a * b for a, b in zip(w, z))


@pytest.mark.parametrize("z", [(0.,)*5, (.2,.8,.5,.9,.4), (1.,)*5])
def test_range(z):
    score = dot((.2,)*5, z)
    assert -1e-12 <= score <= 1+1e-12


def test_decomposition():
    z0, z1 = (.2,.5,.6,.7,.9), (.3,.4,.8,.7,.8)
    w0, w1 = (.2,)*5, (.1,.3,.2,.3,.1)
    ds = dot(w0,z1)-dot(w0,z0)
    dc = dot(w1,z1)-dot(w0,z1)
    assert ds+dc == pytest.approx(dot(w1,z1)-dot(w0,z0), abs=1e-12)


def test_monotonicity():
    w = (.1,.3,.2,.3,.1)
    assert dot(w,(.3,.5,.6,.7,.9)) >= dot(w,(.2,.5,.6,.7,.9))
