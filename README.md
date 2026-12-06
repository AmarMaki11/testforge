# TestForge

A tiny, dependency-free test runner for simple Python functions. It helps learners explore test cases and failure reporting.

## Example
```python
from testforge import check

def add(a, b):
    return a + b

report = check(add, [((2, 3), 5), ((-1, 1), 0)])
print(report.passed, report.failed)
```
Each case is `(arguments_tuple, expected_value)`. Exceptions are captured as failed cases.

## Test
```bash
python -m unittest discover -s tests -v
```

For production projects, use Python's `unittest` or `pytest`. TestForge intentionally has a small feature set.
