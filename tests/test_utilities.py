import pytest

from numengine.utilities import absolute_error, relative_error


def test_absolute_error_rejects_non_finite_inputs():
    with pytest.raises(ValueError):
        absolute_error(10, float("inf"))


def test_relative_error_rejects_non_finite_inputs():
    with pytest.raises(ValueError):
        relative_error(10, float("nan"))