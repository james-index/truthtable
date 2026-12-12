# Version controlled with GitHub
def get_operations():
    operations = {
        # Unary operations
        "¬P": ("not p", "λp.¬p", "lambda p, q, r: not p", lambda p, q, r: not p),
        "¬Q": ("not q", "λq.¬q", "lambda p, q, r: not q", lambda p, q, r: not q),
        "¬R": ("not r", "λr.¬r", "lambda p, q, r: not r", lambda p, q, r: not r),

        # Binary operations
        "P ∧ Q": ("p and q", "λp.λq.p ∧ q", "lambda p, q, r: p and q", lambda p, q, r: p and q),
        "P ∨ Q": ("p or q", "λp.λq.p ∨ q", "lambda p, q, r: p or q", lambda p, q, r: p or q),
        "P ⊕ Q (XOR)": ("p ^ q", "λp.λq.p ⊕ q", "lambda p, q, r: p ^ q", lambda p, q, r: p ^ q),
        "P → Q": ("(not p) or q", "λp.λq.¬p ∨ q", "lambda p, q, r: (not p) or q", lambda p, q, r: (not p) or q),
        "Q → P": ("(not q) or p", "λq.λp.¬q ∨ p", "lambda p, q, r: (not q) or p", lambda p, q, r: (not q) or p),
        "P ↔ Q (IFF)": ("p == q", "λp.λq.(p ∧ q) ∨ (¬p ∧ ¬q)", "lambda p, q, r: p == q", lambda p, q, r: p == q),

        # Ternary operations
        "P ∧ Q ∧ R": ("p and q and r", "λp.λq.λr.p ∧ q ∧ r", "lambda p, q, r: p and q and r", lambda p, q, r: p and q and r),
        "P ∨ Q ∨ R": ("p or q or r", "λp.λq.λr.p ∨ q ∨ r", "lambda p, q, r: p or q or r", lambda p, q, r: p or q or r),
        "P ⊕ Q ⊕ R (XOR)": ("p ^ q ^ r", "λp.λq.λr.p ⊕ q ⊕ r", "lambda p, q, r: p ^ q ^ r", lambda p, q, r: p ^ q ^ r),
        "P → (Q → R)": ("(not p) or ((not q) or r)", "λp.λq.λr.¬p ∨ (¬q ∨ r)", "lambda p, q, r: (not p) or ((not q) or r)", lambda p, q, r: (not p) or ((not q) or r)),
        "P ↔ Q ↔ R": ("(p == q) and (q == r)", "λp.λq.λr.(p ↔ q) ∧ (q ↔ r)", "lambda p, q, r: (p == q) and (q == r)", lambda p, q, r: (p == q) and (q == r))
    }

    return operations


def main():
    operations = get_operations()

    print("\nChoose a logical operation:\n")

    for number, operation in enumerate(operations, start=1):
        print(f"{number}. {operation}")

    while True:
        try:
            choice = int(input("\nEnter your choice: "))

            if 1 <= choice <= len(operations):
                break
            else:
                print(f"Please enter a number between 1 and {len(operations)}.")

        except ValueError:
            print("Invalid input. Please enter a number.")

    operation, details = list(operations.items())[choice - 1]
    python_code, lambda_notation, lambda_code, function = details

    print(f"\nSelected operation: {operation}")
    print(f"Python: {python_code}")
    print(f"Lambda: {lambda_notation}")
    print(f"Python lambda: {lambda_code}\n")

    combinations = [
        (True, True, True),
        (True, True, False),
        (True, False, True),
        (True, False, False),
        (False, True, True),
        (False, True, False),
        (False, False, True),
        (False, False, False)
    ]

    print(f"{'P':<10}{'Q':<10}{'R':<10}{'Result':<10}")
    print("-" * 40)

    odd_colour = "\033[36m"   # Cyan
    even_colour = "\033[35m"  # Magenta
    reset_colour = "\033[0m"

    true_count = 0

    for row_number, (p, q, r) in enumerate(combinations):
        result = function(p, q, r)

        if result:
            true_count += 1

        colour = odd_colour if row_number % 2 == 0 else even_colour

        print(
            f"{colour}"
            f"{str(p):<10}{str(q):<10}{str(r):<10}{str(result):<10}"
            f"{reset_colour}"
        )

    print("-" * 40)
    print(f"\nTotal True results: {true_count} out of {len(combinations)}")


main()
