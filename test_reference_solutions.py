import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reference_solutions.circuits import solve_reference as circuit
from reference_solutions.control import solve_reference as control
from reference_solutions.signal_processing import solve_reference as signal

def test_circuit(): assert circuit()["v_out"] == 6.0
def test_control(): assert round(control()["wd"], 6) == 8.660254
def test_signal(): assert signal()["dominant_frequency"] == 50.0
