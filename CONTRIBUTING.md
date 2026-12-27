# Contributing

## Running the Test Suite
```bash
pip install -e .
python -m unittest discover -s tests -v
```

All pull requests must pass the canonical `v1` memo binding and anti-replay negative test vectors (`tests/test_memo_vectors.py`).
