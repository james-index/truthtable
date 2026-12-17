
from itertools import product
import unittest

from logic import get_operations


class TestTruthTables(unittest.TestCase):

    def setUp(self):
        self.operations = get_operations()
        self.combinations = list(product([True, False], repeat=3))

    def test_operation_count(self):
        self.assertEqual(len(self.operations), 38)

    def test_all_operations_return_boolean_values(self):
        for name, details in self.operations.items():
            function = details[3]

            for p, q, r in self.combinations:
                with self.subTest(operation=name, P=p, Q=q, R=r):
                    result = function(p, q, r)
                    self.assertIsInstance(result, bool)

    def test_original_operations(self):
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

        for name, expected_function in expected.items():
            actual_function = self.operations[name][3]

            for p, q, r in self.combinations:
                with self.subTest(operation=name, P=p, Q=q, R=r):
                    self.assertEqual(
                        actual_function(p, q, r),
                        expected_function(p, q, r)
                    )

    def test_double_negation(self):
        for p, q, r in self.combinations:
            self.assertEqual(
                self.operations["¬¬P"][3](p, q, r), p
            )

    def test_de_morgans_first_law(self):
        left = self.operations["¬(P ∧ Q)"][3]
        right = self.operations["¬P ∨ ¬Q"][3]

        for p, q, r in self.combinations:
            self.assertEqual(left(p, q, r), right(p, q, r))

    def test_de_morgans_second_law(self):
        left = self.operations["¬(P ∨ Q)"][3]
        right = self.operations["¬P ∧ ¬Q"][3]

        for p, q, r in self.combinations:
            self.assertEqual(left(p, q, r), right(p, q, r))

    def test_commutative_laws(self):
        for p, q, r in self.combinations:
            self.assertTrue(
                self.operations["P ∧ Q = Q ∧ P"][3](p, q, r)
            )
            self.assertTrue(
                self.operations["P ∨ Q = Q ∨ P"][3](p, q, r)
            )

    def test_associative_laws(self):
        for p, q, r in self.combinations:
            and_left = self.operations["(P ∧ Q) ∧ R"][3]
            and_right = self.operations["P ∧ (Q ∧ R)"][3]
            or_left = self.operations["(P ∨ Q) ∨ R"][3]
            or_right = self.operations["P ∨ (Q ∨ R)"][3]

            self.assertEqual(and_left(p, q, r), and_right(p, q, r))
            self.assertEqual(or_left(p, q, r), or_right(p, q, r))

    def test_distributive_laws(self):
        for p, q, r in self.combinations:
            and_left = self.operations["P ∧ (Q ∨ R)"][3]
            and_right = self.operations["(P ∧ Q) ∨ (P ∧ R)"][3]
            or_left = self.operations["P ∨ (Q ∧ R)"][3]
            or_right = self.operations["(P ∨ Q) ∧ (P ∨ R)"][3]

            self.assertEqual(and_left(p, q, r), and_right(p, q, r))
            self.assertEqual(or_left(p, q, r), or_right(p, q, r))

    def test_implication_equivalence(self):
        implication = self.operations["P → Q"][3]
        equivalent = self.operations["¬P ∨ Q"][3]

        for p, q, r in self.combinations:
            self.assertEqual(
                implication(p, q, r),
                equivalent(p, q, r)
            )

    def test_biconditional_equivalence(self):
        biconditional = self.operations["P ↔ Q (IFF)"][3]
        equivalent = self.operations["(P → Q) ∧ (Q → P)"][3]

        for p, q, r in self.combinations:
            self.assertEqual(
                biconditional(p, q, r),
                equivalent(p, q, r)
            )


if __name__ == "__main__":
    unittest.main()
