import argparse, json
from pathlib import Path
from stembench.loader import load_task
from stembench.grading import grade_response
from stembench.reporting import write_result

def main():
    parser = argparse.ArgumentParser(prog="stembench")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    ev = sub.add_parser("evaluate")
    ev.add_argument("--task", required=True); ev.add_argument("--response", required=True)
    ev.add_argument("--output", default="benchmark/results/evaluation.json")
    args = parser.parse_args()
    if args.command == "list":
        print("Tasks: voltage_divider, second_order_system, fft_peak"); return
    task = load_task(args.task)
    response = json.loads(Path(args.response).read_text(encoding="utf-8"))
    result = grade_response(task, response)
    path = write_result(result, args.output)
    print(f"Numeric score: {result['numeric_score']}/100; saved {path}")

if __name__ == "__main__":
    main()
