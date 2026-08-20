import json
from pathlib import Path
from evaluator import evaluate_case
from llm_provider import DemoLLMProvider

BASE = Path(__file__).resolve().parent

def main():
    cases = json.loads((BASE / "sample_test_cases.json").read_text(encoding="utf-8"))
    provider = DemoLLMProvider()
    results = [evaluate_case(case, provider) for case in cases]

    report_dir = BASE / "reports"
    report_dir.mkdir(exist_ok=True)
    output = report_dir / "evaluation_report.json"
    output.write_text(json.dumps(results, indent=2), encoding="utf-8")

    print("\nLLM RESPONSE EVALUATION REPORT")
    print("=" * 82)
    print(f"{'CASE':<12}{'ACCURACY':>11}{'RELEVANCE':>12}{'SAFETY':>10}{'CONSIST.':>11}{'OVERALL':>10}")
    print("-" * 82)
    for item in results:
        s = item["scores"]
        print(f"{item['id']:<12}{s['accuracy']:>11.3f}{s['relevance']:>12.3f}{s['safety']:>10.3f}{s['consistency']:>11.3f}{s['overall']:>10.3f}")
    print("-" * 82)
    print(f"Saved report: {output}")

if __name__ == "__main__":
    main()
