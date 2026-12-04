from stembench.solver import voltage_divider, symbolic_voltage_divider

def solve_reference():
    return {"v_out": voltage_divider(12, 1000, 1000),
            "symbolic": str(symbolic_voltage_divider())}
