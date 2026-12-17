
def get_operations():

    operations = {}

    def add(name, python_expression, lambda_notation, lambda_code,
            function, description, set_notation):

        operations[name] = (
            python_expression,
            lambda_notation,
            lambda_code,
            function,
            description,
            set_notation
        )

    # --------------------------------------------------
    # 1. UNARY OPERATIONS
    # --------------------------------------------------

    add("¬P", "not p", "λp.¬p", "lambda p, q, r: not p",
        lambda p, q, r: not p,
        "True when P is false.", "Pᶜ")

    add("¬Q", "not q", "λq.¬q", "lambda p, q, r: not q",
        lambda p, q, r: not q,
        "True when Q is false.", "Qᶜ")

    add("¬R", "not r", "λr.¬r", "lambda p, q, r: not r",
        lambda p, q, r: not r,
        "True when R is false.", "Rᶜ")

    add("¬¬P", "not (not p)", "λp.¬(¬p)",
        "lambda p, q, r: not (not p)",
        lambda p, q, r: not (not p),
        "Double negation: equivalent to P.", "P")

    # --------------------------------------------------
    # 2. BINARY OPERATIONS
    # --------------------------------------------------

    add("P ∧ Q", "p and q", "λp.λq.p ∧ q",
        "lambda p, q, r: p and q",
        lambda p, q, r: p and q,
        "True only when both P and Q are true.", "P ∩ Q")

    add("P ∨ Q", "p or q", "λp.λq.p ∨ q",
        "lambda p, q, r: p or q",
        lambda p, q, r: p or q,
        "True when at least one of P or Q is true.", "P ∪ Q")

    add("P ⊕ Q (XOR)", "p ^ q", "λp.λq.p ⊕ q",
        "lambda p, q, r: p ^ q",
        lambda p, q, r: p ^ q,
        "True when exactly one of P and Q is true.",
        "(P ∩ Qᶜ) ∪ (Pᶜ ∩ Q)")

    add("P → Q", "(not p) or q", "λp.λq.¬p ∨ q",
        "lambda p, q, r: (not p) or q",
        lambda p, q, r: (not p) or q,
        "False only when P is true and Q is false.",
        "Pᶜ ∪ Q")

    add("Q → P", "(not q) or p", "λq.λp.¬q ∨ p",
        "lambda p, q, r: (not q) or p",
        lambda p, q, r: (not q) or p,
        "False only when Q is true and P is false.",
        "Qᶜ ∪ P")

    add("P ↔ Q (IFF)", "p == q",
        "λp.λq.(p ∧ q) ∨ (¬p ∧ ¬q)",
        "lambda p, q, r: p == q",
        lambda p, q, r: p == q,
        "True when P and Q have the same truth value.",
        "(P ∩ Q) ∪ (Pᶜ ∩ Qᶜ)")

    add("Q ∧ P", "q and p", "λq.λp.q ∧ p",
        "lambda p, q, r: q and p",
        lambda p, q, r: q and p,
        "Conjunction with the operands reversed.",
        "Q ∩ P")

    add("Q ∨ P", "q or p", "λq.λp.q ∨ p",
        "lambda p, q, r: q or p",
        lambda p, q, r: q or p,
        "Disjunction with the operands reversed.",
        "Q ∪ P")

    # --------------------------------------------------
    # 3. TERNARY OPERATIONS
    # --------------------------------------------------

    add("P ∧ Q ∧ R", "p and q and r",
        "λp.λq.λr.p ∧ q ∧ r",
        "lambda p, q, r: p and q and r",
        lambda p, q, r: p and q and r,
        "True only when P, Q and R are all true.",
        "P ∩ Q ∩ R")

    add("P ∨ Q ∨ R", "p or q or r",
        "λp.λq.λr.p ∨ q ∨ r",
        "lambda p, q, r: p or q or r",
        lambda p, q, r: p or q or r,
        "True when at least one of P, Q or R is true.",
        "P ∪ Q ∪ R")

    add("P ⊕ Q ⊕ R (XOR)", "p ^ q ^ r",
        "λp.λq.λr.p ⊕ q ⊕ r",
        "lambda p, q, r: p ^ q ^ r",
        lambda p, q, r: p ^ q ^ r,
        "True when an odd number of P, Q and R are true.",
        "(P ∩ Qᶜ ∩ Rᶜ) ∪ (Pᶜ ∩ Q ∩ Rᶜ) ∪ "
        "(Pᶜ ∩ Qᶜ ∩ R) ∪ (P ∩ Q ∩ R)")

    add("P → (Q → R)", "(not p) or ((not q) or r)",
        "λp.λq.λr.¬p ∨ (¬q ∨ r)",
        "lambda p, q, r: (not p) or (not q) or r",
        lambda p, q, r: (not p) or ((not q) or r),
        "False only when P and Q are true and R is false.",
        "Pᶜ ∪ Qᶜ ∪ R")

    add("P ↔ Q ↔ R", "(p == q) and (q == r)",
        "λp.λq.λr.(p ↔ q) ∧ (q ↔ r)",
        "lambda p, q, r: (p == q) and (q == r)",
        lambda p, q, r: (p == q) and (q == r),
        "True when P, Q and R all have the same truth value.",
        "(P ∩ Q ∩ R) ∪ (Pᶜ ∩ Qᶜ ∩ Rᶜ)")

    # --------------------------------------------------
    # 4. COMPOUND EXPRESSIONS
    # --------------------------------------------------

    add("(P ∧ Q) ∨ R", "(p and q) or r",
        "λp.λq.λr.(p ∧ q) ∨ r",
        "lambda p, q, r: (p and q) or r",
        lambda p, q, r: (p and q) or r,
        "Conjunction of P and Q, followed by disjunction with R.",
        "(P ∩ Q) ∪ R")

    add("P ∧ (Q ∨ R)", "p and (q or r)",
        "λp.λq.λr.p ∧ (q ∨ r)",
        "lambda p, q, r: p and (q or r)",
        lambda p, q, r: p and (q or r),
        "P conjoined with the disjunction of Q and R.",
        "P ∩ (Q ∪ R)")

    add("(P → Q) ∧ (Q → R)",
        "((not p) or q) and ((not q) or r)",
        "λp.λq.λr.(¬p ∨ q) ∧ (¬q ∨ r)",
        "lambda p, q, r: ((not p) or q) and ((not q) or r)",
        lambda p, q, r: ((not p) or q) and ((not q) or r),
        "Both implications must be true.",
        "(Pᶜ ∪ Q) ∩ (Qᶜ ∪ R)")

    add("¬(P ∧ Q) ∨ R", "not (p and q) or r",
        "λp.λq.λr.¬(p ∧ q) ∨ r",
        "lambda p, q, r: not (p and q) or r",
        lambda p, q, r: not (p and q) or r,
        "Negated conjunction of P and Q, disjoined with R.",
        "(P ∩ Q)ᶜ ∪ R")

    add("P ∧ (Q → R)", "p and ((not q) or r)",
        "λp.λq.λr.p ∧ (¬q ∨ r)",
        "lambda p, q, r: p and ((not q) or r)",
        lambda p, q, r: p and ((not q) or r),
        "P is true and Q implies R.",
        "P ∩ (Qᶜ ∪ R)")

    add("(P ∨ Q) ∧ R", "(p or q) and r",
        "λp.λq.λr.(p ∨ q) ∧ r",
        "lambda p, q, r: (p or q) and r",
        lambda p, q, r: (p or q) and r,
        "Disjunction of P and Q, conjoined with R.",
        "(P ∪ Q) ∩ R")

    # --------------------------------------------------
    # 5. DE MORGAN'S LAWS
    # --------------------------------------------------

    add("¬(P ∧ Q)", "not (p and q)",
        "λp.λq.¬(p ∧ q)",
        "lambda p, q, r: not (p and q)",
        lambda p, q, r: not (p and q),
        "Negation of a conjunction.",
        "(P ∩ Q)ᶜ")

    add("¬P ∨ ¬Q", "(not p) or (not q)",
        "λp.λq.¬p ∨ ¬q",
        "lambda p, q, r: (not p) or (not q)",
        lambda p, q, r: (not p) or (not q),
        "First De Morgan equivalent: ¬(P ∧ Q).",
        "Pᶜ ∪ Qᶜ")

    add("¬(P ∨ Q)", "not (p or q)",
        "λp.λq.¬(p ∨ q)",
        "lambda p, q, r: not (p or q)",
        lambda p, q, r: not (p or q),
        "Negation of a disjunction.",
        "(P ∪ Q)ᶜ")

    add("¬P ∧ ¬Q", "(not p) and (not q)",
        "λp.λq.¬p ∧ ¬q",
        "lambda p, q, r: (not p) and (not q)",
        lambda p, q, r: (not p) and (not q),
        "Second De Morgan equivalent: ¬(P ∨ Q).",
        "Pᶜ ∩ Qᶜ")

    # --------------------------------------------------
    # 6. COMMUTATIVE LAWS
    # --------------------------------------------------

    add("P ∧ Q = Q ∧ P", "p and q == q and p",
        "p ∧ q ≡ q ∧ p",
        "lambda p, q, r: (p and q) == (q and p)",
        lambda p, q, r: (p and q) == (q and p),
        "Tests the commutative law of conjunction.",
        "P ∩ Q = Q ∩ P")

    add("P ∨ Q = Q ∨ P", "p or q == q or p",
        "p ∨ q ≡ q ∨ p",
        "lambda p, q, r: (p or q) == (q or p)",
        lambda p, q, r: (p or q) == (q or p),
        "Tests the commutative law of disjunction.",
        "P ∪ Q = Q ∪ P")

    # --------------------------------------------------
    # 7. ASSOCIATIVE LAWS
    # --------------------------------------------------

    add("(P ∧ Q) ∧ R", "(p and q) and r",
        "(p ∧ q) ∧ r",
        "lambda p, q, r: (p and q) and r",
        lambda p, q, r: (p and q) and r,
        "Left-associated conjunction.",
        "(P ∩ Q) ∩ R")

    add("P ∧ (Q ∧ R)", "p and (q and r)",
        "p ∧ (q ∧ r)",
        "lambda p, q, r: p and (q and r)",
        lambda p, q, r: p and (q and r),
        "Right-associated conjunction.",
        "P ∩ (Q ∩ R)")

    add("(P ∨ Q) ∨ R", "(p or q) or r",
        "(p ∨ q) ∨ r",
        "lambda p, q, r: (p or q) or r",
        lambda p, q, r: (p or q) or r,
        "Left-associated disjunction.",
        "(P ∪ Q) ∪ R")

    add("P ∨ (Q ∨ R)", "p or (q or r)",
        "p ∨ (q ∨ r)",
        "lambda p, q, r: p or (q or r)",
        lambda p, q, r: p or (q or r),
        "Right-associated disjunction.",
        "P ∪ (Q ∪ R)")

    # --------------------------------------------------
    # 8. DISTRIBUTIVE LAWS
    # --------------------------------------------------

    add("P ∧ (Q ∨ R)", "p and (q or r)",
        "p ∧ (q ∨ r)",
        "lambda p, q, r: p and (q or r)",
        lambda p, q, r: p and (q or r),
        "Conjunction distributes over disjunction.",
        "P ∩ (Q ∪ R)")

    add("(P ∧ Q) ∨ (P ∧ R)",
        "(p and q) or (p and r)",
        "(p ∧ q) ∨ (p ∧ r)",
        "lambda p, q, r: (p and q) or (p and r)",
        lambda p, q, r: (p and q) or (p and r),
        "Distributive expansion of P ∧ (Q ∨ R).",
        "(P ∩ Q) ∪ (P ∩ R)")

    add("P ∨ (Q ∧ R)", "p or (q and r)",
        "p ∨ (q ∧ r)",
        "lambda p, q, r: p or (q and r)",
        lambda p, q, r: p or (q and r),
        "Disjunction distributes over conjunction.",
        "P ∪ (Q ∩ R)")

    add("(P ∨ Q) ∧ (P ∨ R)",
        "(p or q) and (p or r)",
        "(p ∨ q) ∧ (p ∨ r)",
        "lambda p, q, r: (p or q) and (p or r)",
        lambda p, q, r: (p or q) and (p or r),
        "Distributive expansion of P ∨ (Q ∧ R).",
        "(P ∪ Q) ∩ (P ∪ R)")

    # --------------------------------------------------
    # 9. IMPLICATION EQUIVALENCE
    # --------------------------------------------------

    add("¬P ∨ Q", "(not p) or q",
        "¬p ∨ q",
        "lambda p, q, r: (not p) or q",
        lambda p, q, r: (not p) or q,
        "Equivalent expression for P → Q.",
        "Pᶜ ∪ Q")

    # --------------------------------------------------
    # 10. BICONDITIONAL EQUIVALENCE
    # --------------------------------------------------

    add("(P → Q) ∧ (Q → P)",
        "((not p) or q) and ((not q) or p)",
        "(¬p ∨ q) ∧ (¬q ∨ p)",
        "lambda p, q, r: ((not p) or q) and ((not q) or p)",
        lambda p, q, r: ((not p) or q) and ((not q) or p),
        "Equivalent expression for P ↔ Q.",
        "(Pᶜ ∪ Q) ∩ (Qᶜ ∪ P)")

    return operations
