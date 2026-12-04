import math, numpy as np, pytest
from stembench.solver import voltage_divider, second_order_metrics, dominant_fft_frequency

def test_divider(): assert voltage_divider(12, 1000, 1000) == 6
def test_bad_resistance():
    with pytest.raises(ValueError): voltage_divider(12, -1, 10)
def test_second_order():
    assert second_order_metrics(10, .5)["wd"] == pytest.approx(10*math.sqrt(.75))
def test_fft():
    fs=1000; t=np.arange(1000)/fs
    assert dominant_fft_frequency(np.sin(2*np.pi*50*t), fs) == pytest.approx(50)
