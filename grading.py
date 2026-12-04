from math import isfinite
from stembench.rubrics import DEFAULT_RUBRIC, validate_rubric

def grade_quantities(expected, submitted, tolerances):
    results = {}
    for key, target in expected.items():
        raw = submitted.get(key)
        tol = float(tolerances.get(key, 0))
        try:
            value = float(raw); valid = isfinite(value)
        except (TypeError, ValueError):
            value = float("nan"); valid = False
        passed = valid and abs(value-float(target)) <= tol
        results[key] = {"expected": target, "submitted": raw, "tolerance": tol,
            "passed": bool(passed),
            "absolute_error": abs(value-float(target)) if valid else None}
    n = len(results)
    passed_n = sum(x["passed"] for x in results.values())
    return {"score": round(100*passed_n/n, 2) if n else 0.0,
            "passed": passed_n, "total": n, "quantities": results}

def grade_response(task, response):
    if response.get("task_id") != task["task_id"]:
        raise ValueError("Response task_id does not match benchmark task")
    rubric = task.get("rubric", DEFAULT_RUBRIC)
    validate_rubric(rubric)
    numeric = grade_quantities(task["expected"], response.get("answer", {}),
                               task.get("tolerances", {}))
    return {"task_id": task["task_id"], "numeric_score": numeric["score"],
        "numeric_results": numeric, "rubric": rubric,
        "reasoning_submitted": bool(response.get("reasoning")),
        "reasoning_review": "Qualitative review required; not automatically scored."}
