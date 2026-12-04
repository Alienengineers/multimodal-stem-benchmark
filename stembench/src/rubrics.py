DEFAULT_RUBRIC = {
    "physical_model": {"weight": .25, "description": "Selects the governing physical model."},
    "derivation": {"weight": .25, "description": "Shows a coherent equation-based derivation."},
    "numerical_accuracy": {"weight": .35, "description": "Produces values within declared tolerances."},
    "units_and_assumptions": {"weight": .15, "description": "Uses units and states assumptions."},
}

def validate_rubric(rubric):
    total = sum(item["weight"] for item in rubric.values())
    if abs(total-1.0) > 1e-9: raise ValueError(f"Rubric weights must sum to 1.0, got {total}")
    if any(item["weight"] < 0 for item in rubric.values()):
        raise ValueError("Rubric weights cannot be negative")
