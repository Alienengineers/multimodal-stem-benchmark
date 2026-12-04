from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def plot_signal(samples, sample_rate, output):
    values = np.asarray(samples, dtype=float)
    if values.ndim != 1 or sample_rate <= 0: raise ValueError("Invalid signal or sample rate")
    t = np.arange(len(values))/sample_rate
    path = Path(output); path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots()
    ax.plot(t, values); ax.set_xlabel("Time (s)"); ax.set_ylabel("Amplitude")
    ax.set_title("Time-domain signal"); ax.grid(True); fig.tight_layout()
    fig.savefig(path, dpi=160); plt.close(fig)
    return path
