import unittest
from testforge import check

class TestForgeTests(unittest.TestCase):
    def test_success(self):
        report = check(lambda a, b: a + b, [((1, 2), 3), ((2, 2), 4)])
        self.assertEqual((report.passed, report.failed), (2, 0))
    def test_failure(self):
        self.assertEqual(check(lambda x: x * 2, [((3,), 5)]).failed, 1)
    def test_exception(self):
        def broken():
            raise ValueError("bad input")
        report = check(broken, [((), None)])
        self.assertEqual(report.failed, 1)
        self.assertIn("ValueError", report.results[0].error)

if __name__ == "__main__":
    unittest.main()
