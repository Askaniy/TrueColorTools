""" Tests for the presentation helpers used by the GUI. """

from truecolortools import auxiliary as aux


def test_format_measurement_uses_uncertainty():
    assert aux.format_measurement(0.5, 0.1) == '0.5 ± 0.1'
    assert aux.format_measurement(0.5123, 0.0123) == '0.51 ± 0.01'


def test_format_measurement_without_positive_uncertainty():
    assert aux.format_measurement(0.5123) == '0.512'
    assert aux.format_measurement(0.5, 0.0) == '0.5'


def test_format_measurement_handles_non_finite_values():
    assert aux.format_measurement(float('nan')) == '—'
    assert aux.format_measurement(float('inf')) == '—'
