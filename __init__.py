from dataclasses import dataclass

@dataclass
class CaseResult:
    passed: bool
    expected: object
    actual: object = None
    error: str = ""

@dataclass
class TestReport:
    results: list

    @property
    def passed(self):
        return sum(result.passed for result in self.results)

    @property
    def failed(self):
        return len(self.results) - self.passed

def check(function, cases):
    """Run cases of (args_tuple, expected) against function."""
    results = []
    for args, expected in cases:
        try:
            actual = function(*args)
            results.append(CaseResult(actual == expected, expected, actual))
        except Exception as exc:
            results.append(CaseResult(False, expected, error=f"{type(exc).__name__}: {exc}"))
    return TestReport(results)
