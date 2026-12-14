import matplotlib.pyplot as plt
def get_operations():
    operations = {
        # Unary operations
        "¬P": ("not p", "λp.¬p", "lambda p, q, r: not p", lambda p, q, r: not p, "True when P is false.", "Pᶜ"),
        "¬Q": ("not q", "λq.¬q", "lambda p, q, r: not q", lambda p, q, r: not q, "True when Q is false.", "Qᶜ"),
        "¬R": ("not r", "λr.¬r", "lambda p, q, r: not r", lambda p, q, r: not r, "True when R is false.", "Rᶜ"),

        # Binary operations
        "P ∧ Q": ("p and q", "λp.λq.p ∧ q", "lambda p, q, r: p and q", lambda p, q, r: p and q, "True only when both P and Q are true.", "P ∩ Q"),
        "P ∨ Q": ("p or q", "λp.λq.p ∨ q", "lambda p, q, r: p or q", lambda p, q, r: p or q, "True when at least one of P or Q is true.", "P ∪ Q"),
        "P ⊕ Q (XOR)": ("p ^ q", "λp.λq.p ⊕ q", "lambda p, q, r: p ^ q", lambda p, q, r: p ^ q, "True when exactly one of P and Q is true.", "(P ∩ Qᶜ) ∪ (Pᶜ ∩ Q)"),
        "P → Q": ("(not p) or q", "λp.λq.¬p ∨ q", "lambda p, q, r: (not p) or q", lambda p, q, r: (not p) or q, "False only when P is true and Q is false.", "Pᶜ ∪ Q"),
        "Q → P": ("(not q) or p", "λq.λp.¬q ∨ p", "lambda p, q, r: (not q) or p", lambda p, q, r: (not q) or p, "False only when Q is true and P is false.", "Qᶜ ∪ P"),
        "P ↔ Q (IFF)": ("p == q", "λp.λq.(p ∧ q) ∨ (¬p ∧ ¬q)", "lambda p, q, r: p == q", lambda p, q, r: p == q, "True when P and Q have the same truth value.", "(P ∩ Q) ∪ (Pᶜ ∩ Qᶜ)"),

        # Ternary operations
        "P ∧ Q ∧ R": ("p and q and r", "λp.λq.λr.p ∧ q ∧ r", "lambda p, q, r: p and q and r", lambda p, q, r: p and q and r, "True only when P, Q and R are all true.", "P ∩ Q ∩ R"),
        "P ∨ Q ∨ R": ("p or q or r", "λp.λq.λr.p ∨ q ∨ r", "lambda p, q, r: p or q or r", lambda p, q, r: p or q or r, "True when at least one of P, Q or R is true.", "P ∪ Q ∪ R"),
        "P ⊕ Q ⊕ R (XOR)": ("p ^ q ^ r", "λp.λq.λr.p ⊕ q ⊕ r", "lambda p, q, r: p ^ q ^ r", lambda p, q, r: p ^ q ^ r, "True when an odd number of P, Q and R are true.", "(P ∩ Qᶜ ∩ Rᶜ) ∪ (Pᶜ ∩ Q ∩ Rᶜ) ∪ (Pᶜ ∩ Qᶜ ∩ R) ∪ (P ∩ Q ∩ R)"),
        "P → (Q → R)": ("(not p) or ((not q) or r)", "λp.λq.λr.¬p ∨ (¬q ∨ r)", "lambda p, q, r: (not p) or ((not q) or r)", lambda p, q, r: (not p) or ((not q) or r), "False only when P and Q are true and R is false.", "Pᶜ ∪ Qᶜ ∪ R"),
        "P ↔ Q ↔ R": ("(p == q) and (q == r)", "λp.λq.λr.(p ↔ q) ∧ (q ↔ r)", "lambda p, q, r: (p == q) and (q == r)", lambda p, q, r: (p == q) and (q == r), "True when P, Q and R all have the same truth value.", "(P ∩ Q ∩ R) ∪ (Pᶜ ∩ Qᶜ ∩ Rᶜ)")
    }

    return operations

def plot_truth_table(combinations, function, operation):

    results = [function(p, q, r) for p, q, r in combinations]

    rows = [
        [str(p), str(q), str(r), str(result)]
        for (p, q, r), result in zip(combinations, results)
    ]

    cell_colours = [
        [
            "mediumseagreen" if value else "lightcoral"
            for value in (p, q, r, result)
        ]
        for (p, q, r), result in zip(combinations, results)
    ]

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.axis("off")

    table = ax.table(
        cellText=rows,
        colLabels=["P", "Q", "R", operation],
        cellColours=cell_colours,
        cellLoc="center",
        loc="center"
    )

    table.auto_set_font_size(False)
    table.set_fontsize(13)
    table.scale(1, 1.8)

    for cell in table.get_celld().values():
        cell.set_edgecolor("white")

    ax.set_title(f"Truth Table: {operation}", fontsize=16, pad=20)

    plt.tight_layout()
    plt.show()

def run_once():
    operations = get_operations()

    # Colour-coded notation families for the terminal.
    logical_colour = "\033[94m"  # Blue
    set_colour = "\033[92m"      # Green
    lambda_colour = "\033[95m"   # Magenta
    reset_colour = "\033[0m"

    print("\nNOTATION FAMILIES")
    print(f"{logical_colour}LOGICAL:  ∧  ∨  ¬  →  ↔{reset_colour}")
    print(f"{set_colour}SET:      ∩  ∪  ᶜ{reset_colour}")
    print(f"{set_colour}          Complements are relative to U (all truth-table rows).{reset_colour}")
    print(f"{lambda_colour}LAMBDA:   λ{reset_colour}")
    print("\nChoose a logical operation:\n")

    for number, (operation, details) in enumerate(operations.items(), start=1):
        description = details[4]
        print(f"{number:>2}. {operation:<22} - {description}")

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
    python_code, lambda_notation, lambda_code, function, description, set_notation = details

    print(f"\nSelected operation: {operation}")
    print(f"Description: {description}")
    print(f"Python: {python_code}")
    # Give each representation its own colour.
    lambda_output_colour = "\033[96m"        # Cyan
    python_lambda_output_colour = "\033[93m" # Yellow
    set_output_colour = "\033[92m"           # Green

    print(f"Lambda: {lambda_output_colour}{lambda_notation}{reset_colour}")
    print(f"Python lambda: {python_lambda_output_colour}{lambda_code}{reset_colour}")
    print(f"Set theory: {set_output_colour}{set_notation}{reset_colour}\n")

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

    plot_truth_table(combinations, function, operation)

def main():
    while True:
        run_once()

        while True:
            again = input("\nWould you like to try another operation? (y/n): ").strip().lower()

            if again in ("y", "yes"):
                break
            elif again in ("n", "no"):
                print("\nThanks for using the Truth Table Generator!")
                return
            else:
                print("Please enter y or n.")
if __name__ == "__main__":
    main()

