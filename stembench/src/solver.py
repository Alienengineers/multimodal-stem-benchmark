import math
import numpy as np
import sympy as sp

def voltage_divider(v_in, r1, r2):
    if r1 < 0 or r2 <= 0: raise ValueError("Require R1 >= 0 and R2 > 0")
    return v_in * r2 / (r1 + r2)

def second_order_metrics(wn, zeta):
    if wn <= 0 or zeta < 0: raise ValueError("wn must be positive; zeta non-negative")
    wd = wn * math.sqrt(1-zeta**2) if zeta < 1 else 0.0
    overshoot = math.exp(-math.pi*zeta/math.sqrt(1-zeta**2)) if 0 <= zeta < 1 else 0.0
    return {"wd": wd, "overshoot_fraction": overshoot}

def dominant_fft_frequency(samples, sample_rate):
    x = np.asarray(samples, dtype=float)
    if x.ndim != 1 or len(x) < 4 or sample_rate <= 0:
        raise ValueError("Need >=4 one-dimensional samples and positive sample rate")
    spectrum = np.abs(np.fft.rfft(x - np.mean(x)))
    frequencies = np.fft.rfftfreq(len(x), d=1/sample_rate)
    spectrum[0] = 0
    return float(frequencies[int(np.argmax(spectrum))])

def symbolic_voltage_divider():
    vin, r1, r2 = sp.symbols("V_in R_1 R_2", positive=True)
    return sp.simplify(vin*r2/(r1+r2))
