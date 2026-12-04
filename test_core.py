import unittest
from core import plan_execution_waves

class TestDagRunner(unittest.TestCase):
    def test_waves_and_cycles(self):
        plan = plan_execution_waves({"app": ["lib"], "lib": ["core"], "core": []})
        self.assertEqual(plan["parallel_waves"], [["core"], ["lib"], ["app"]])
        with self.assertRaises(ValueError):
            plan_execution_waves({"a": ["b"], "b": ["a"]})

if __name__ == "__main__":
    unittest.main()
