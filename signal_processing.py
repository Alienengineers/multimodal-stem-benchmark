import numpy as np
from stembench.solver import dominant_fft_frequency

def solve_reference():
    fs = 1000.0; t = np.arange(1000)/fs
    return {"dominant_frequency": dominant_fft_frequency(np.sin(2*np.pi*50*t), fs)}
