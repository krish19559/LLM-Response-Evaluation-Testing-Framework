# LLM Response Evaluation & Testing Framework

A runnable Python framework for evaluating LLM-style responses against structured test cases.

## Evaluates
- Accuracy
- Relevance
- Safety
- Consistency
- Latency
- Overall weighted score

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
python -m pytest -q
```

The included demo provider is deterministic and requires no API key.
