""" Tests for the presentation helpers used by the GUI. """

import numpy as np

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


def test_use_white_text():
    assert aux.use_white_text([0., 0., 0.])
    assert aux.use_white_text([0.49, 0.49, 0.49])
    assert not aux.use_white_text([0.5, 0.5, 0.5])
    assert not aux.use_white_text([1., 1., 1.])
    assert aux.use_white_text([0., 0., 1.])


def test_to_rgb_uint8_clips_and_scales():
    result = aux.to_rgb_uint8(np.array([-0.5, 0.5, 1.5]))
    assert result.dtype == np.uint8
    np.testing.assert_array_equal(result, [0, 128, 255])
