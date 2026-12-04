# STEMBench — Multimodal Engineering Reasoning Benchmark

An extensible benchmark starter for evaluating model answers to quantitative engineering tasks. It combines structured task definitions, reference solvers, numerical tolerances, qualitative rubrics, original TikZ diagrams and reproducible reports.

## Domains in this release
- DC circuits: unloaded voltage divider.
- Control systems: damped natural frequency of a second-order system.
- Signal processing: dominant frequency in a sampled signal.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
python -m stembench.cli list
python -m stembench.cli evaluate --task voltage_divider --response examples/sample_model_response.json
```

## Response schema
```json
{
  "task_id": "voltage_divider",
  "answer": {"v_out": 6.0},
  "reasoning": "Vout = Vin * R2 / (R1 + R2) = 6 V."
}
```

## Grading boundary
The current release automatically grades submitted numeric quantities against explicit tolerances. It records whether reasoning was submitted, but does not automatically certify the logical quality of free-form explanations. Human adjudication or a separately validated explanation grader is required for that dimension.

## Benchmark principles
State assumptions and units, version tasks, use defensible tolerances, test reference solutions, keep prompts separate from hidden labels in production evaluations, and avoid treating one score as a universal measure of model capability.

## Diagrams
Original TikZ sources are in `diagrams/`. Compile with a LaTeX installation containing TikZ and circuitikz, for example:
`pdflatex -output-directory diagrams/generated diagrams/circuits/voltage_divider.tex`.

## Research roadmap
Add image ingestion, blinded human review, inter-rater agreement, adversarial variants, uncertainty reporting and model leaderboard exports.
