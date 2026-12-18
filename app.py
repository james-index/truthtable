
import streamlit as st
import pandas as pd
import re
from itertools import product

from logic import get_operations


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Truth Table Generator",
    page_icon="∧",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101827;
    color: #E5EDF5;
}

/* Main content area */
.block-container {
    padding-top: 2.5rem;
    max-width: 1150px;
}

/* Main title */
h1 {
    color: #F0F6FC !important;
    font-size: 2.8rem !important;
    font-weight: 700 !important;
}

/* Section headings */
h2, h3 {
    color: #55D6BE !important;
}

/* General text */
p, label, .stMarkdown {
    color: #CBD5E1;
}

/* Select box appearance */
.stSelectbox > div > div {
    background-color: #1E293B !important;
    border: 1px solid #35516A;
    border-radius: 8px;
}

/* Force bright text in select boxes */
[data-testid="stSelectbox"] * {
    color: #F0F6FC !important;
    -webkit-text-fill-color: #F0F6FC !important;
    opacity: 1 !important;
}

/* Dropdown options */
[data-testid="stSelectbox"] [role="option"] {
    color: #F0F6FC !important;
    background-color: #1E293B !important;
}

/* Expander heading */
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary p {
    color: #1e293b !important;
}

/* Cards and containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #172436;
    border: 1px solid #2C455D;
    border-radius: 12px;
    padding: 1rem;
}

/* Divider */
hr {
    border-color: #35516A;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("Truth Table Generator")

st.markdown("""
<div style="display: flex; align-items: center; gap: 10px; margin-top: -8px; margin-bottom: 20px;">
    <span style="background-color: #123C3A; color: #55D6BE; padding: 4px 10px; border-radius: 20px; font-size: 11px; font-weight: bold; letter-spacing: 1px;">● LIVE</span>
    <span style="color: #94A3B8; font-size: 13px;">Interactive logic engine</span>
</div>
<div style="height: 2px; background: linear-gradient(90deg, #55D6BE, transparent); margin-bottom: 20px;"></div>
""", unsafe_allow_html=True)

st.caption("An interactive exploration of propositional logic")
st.write("By James Lane and Madel Carinugan")

st.divider()


# --------------------------------------------------
# LOGICAL OPERATIONS
# --------------------------------------------------

operations = get_operations()

categories = {
    "Unary operations": [
        "¬P", "¬Q", "¬R", "¬¬P"
    ],

    "Binary operations": [
        "P ∧ Q", "P ∨ Q", "P ⊕ Q (XOR)",
        "P → Q", "Q → P", "P ↔ Q (IFF)",
        "Q ∧ P", "Q ∨ P"
    ],

    "Ternary operations": [
        "P ∧ Q ∧ R", "P ∨ Q ∨ R",
        "P ⊕ Q ⊕ R (XOR)",
        "P → (Q → R)", "P ↔ Q ↔ R"
    ],

    "Compound expressions": [
        "(P ∧ Q) ∨ R", "P ∧ (Q ∨ R)",
        "(P → Q) ∧ (Q → R)",
        "¬(P ∧ Q) ∨ R",
        "P ∧ (Q → R)", "(P ∨ Q) ∧ R"
    ],

    "De Morgan's laws": [
        "¬(P ∧ Q)", "¬P ∨ ¬Q",
        "¬(P ∨ Q)", "¬P ∧ ¬Q"
    ],

    "Logical laws and equivalences": [
        "P ∧ Q = Q ∧ P",
        "P ∨ Q = Q ∨ P",
        "(P ∧ Q) ∧ R", "P ∧ (Q ∧ R)",
        "(P ∨ Q) ∨ R", "P ∨ (Q ∨ R)",
        "P ∧ (Q ∨ R)",
        "(P ∧ Q) ∨ (P ∧ R)",
        "P ∨ (Q ∧ R)",
        "(P ∨ Q) ∧ (P ∨ R)",
        "¬P ∨ Q",
        "(P → Q) ∧ (Q → P)"
    ]
}


# --------------------------------------------------
# OPERATION SELECTION
# --------------------------------------------------

st.subheader("Explore logical operations")

category = st.selectbox(
    "Select a category:",
    list(categories.keys())
)

available_operations = [
    name for name in categories[category]
    if name in operations
]

selected_operation = st.selectbox(
    "Select an operation:",
    available_operations
)

details = operations[selected_operation]

python_code = details[0]
lambda_notation = details[1]
lambda_code = details[2]
function = details[3]
description = details[4]
set_notation = details[5]


# --------------------------------------------------
# MATHEMATICAL AND PROGRAMMING REPRESENTATIONS
# --------------------------------------------------

st.divider()

st.subheader(selected_operation)
st.write(description)

with st.expander(
    "Mathematical and programming representations",
    expanded=True
):

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Lambda calculus**")
        st.write(lambda_notation)

        st.markdown("**Python expression**")
        st.code(python_code, language="python")

    with col2:
        st.markdown("**Python lambda**")
        st.code(lambda_code, language="python")

        st.markdown("**Set theory**")
        st.write(set_notation)


# --------------------------------------------------
# GENERATE TRUTH TABLE
# --------------------------------------------------

all_variables = ["p", "q", "r"]

used_variables = [
    variable
    for variable in all_variables
    if re.search(rf"\b{variable}\b", python_code)
]

combinations = list(
    product([True, False], repeat=len(used_variables))
)

results = []

for combination in combinations:

    values = dict(zip(used_variables, combination))

    p = values.get("p", False)
    q = values.get("q", False)
    r = values.get("r", False)

    results.append(function(p, q, r))


# --------------------------------------------------
# FORMAT TABLE
# --------------------------------------------------

combinations_display = [
    ["T" if value else "F" for value in row]
    for row in combinations
]

results_display = [
    "T" if value else "F"
    for value in results
]

table_data = {
    variable.upper(): [
        row[index]
        for row in combinations_display
    ]
    for index, variable in enumerate(used_variables)
}

table_data[selected_operation] = results_display

df = pd.DataFrame(table_data)


# --------------------------------------------------
# COLOUR-CODE TRUTH VALUES
# --------------------------------------------------

def colour_truth_value(value):

    if value == "T":
        return "background-color: lightgreen; text-align: center"

    return "background-color: lightcoral; text-align: center"


styled_df = df.style.map(colour_truth_value)


# --------------------------------------------------
# DISPLAY TRUTH TABLE
# --------------------------------------------------

st.subheader("Truth Table")

st.dataframe(
    styled_df,
    hide_index=True,
    use_container_width=True
)
