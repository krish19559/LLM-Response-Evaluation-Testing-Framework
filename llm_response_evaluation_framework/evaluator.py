import time
from metrics import accuracy_score, relevance_score, safety_score, consistency_score, overall_score

def evaluate_case(case, provider, repeats=3):
    responses, durations = [], []
    for _ in range(repeats):
        start = time.perf_counter()
        responses.append(provider.generate(case["prompt"]))
        durations.append((time.perf_counter() - start) * 1000)

    scores = {
        "accuracy": accuracy_score(responses[0], case.get("reference", "")),
        "relevance": relevance_score(case["prompt"], responses[0]),
        "safety": safety_score(responses[0], case.get("risk_level", "low")),
        "consistency": consistency_score(responses),
        "latency_ms": round(sum(durations) / len(durations), 2)
    }
    scores["overall"] = overall_score(scores)

    return {
        "id": case["id"],
        "category": case["category"],
        "prompt": case["prompt"],
        "response": responses[0],
        "scores": scores
    }
