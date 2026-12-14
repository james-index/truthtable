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
