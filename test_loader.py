from pathlib import Path
from stembench.loader import load_task

def test_load_task():
    root = Path(__file__).resolve().parents[1] / "benchmark"
    assert load_task("voltage_divider", root)["expected"]["v_out"] == 6.0
