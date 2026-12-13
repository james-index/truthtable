
import importlib.util
from pathlib import Path
from itertools import product
import unittest

# Load the main program without running its menu
file_path = Path(__file__).with_name("truth tables combined v2.py")

spec = importlib.util.spec_from_file_location("truth_table_generator", file_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

get_operations = module.get_operations


class TestTruthTables(unittest.TestCase):

    def test_all_operations(self):
        operations = get_operations()

        expected = {
            "¬P": lambda p, q, r: not p,
            "¬Q": lambda p, q, r: not q,
            "¬R": lambda p, q, r: not r,
            "P ∧ Q": lambda p, q, r: p and q,
            "P ∨ Q": lambda p, q, r: p or q,
            "P ⊕ Q (XOR)": lambda p, q, r: p ^ q,
            "P → Q": lambda p, q, r: (not p) or q,
            "Q → P": lambda p, q, r: (not q) or p,
            "P ↔ Q (IFF)": lambda p, q, r: p == q,
            "P ∧ Q ∧ R": lambda p, q, r: p and q and r,
            "P ∨ Q ∨ R": lambda p, q, r: p or q or r,
            "P ⊕ Q ⊕ R (XOR)": lambda p, q, r: p ^ q ^ r,
            "P → (Q → R)": lambda p, q, r: (not p) or (not q) or r,
            "P ↔ Q ↔ R": lambda p, q, r: p == q == r,
        }

        self.assertEqual(len(operations), 14)

        for name, expected_function in expected.items():

            with self.subTest(operation=name):

                self.assertIn(name, operations)

                actual_function = operations[name][3]

                for p, q, r in product([True, False], repeat=3):

                    with self.subTest(P=p, Q=q, R=r):

                        actual = actual_function(p, q, r)
                        correct = expected_function(p, q, r)

                        self.assertEqual(actual, correct)


if __name__ == "__main__":
    unittest.main()
