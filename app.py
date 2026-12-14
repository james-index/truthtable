import streamlit as st
import matplotlib.pyplot as plt

from logic import get_operations

st.set_page_config(
    page_title="Truth Table Generator",
    page_icon="∧",
    layout="centered"
)

st.title("Truth Table Generator")

st.write("By James Lane and Madel Carinugan")

st.divider()

st.subheader("Select a logical operation")

operations = get_operations()

selected_operation = st.selectbox(
    "Choose an operation:",
    list(operations.keys())
)

st.write("Selected operation:", selected_operation)
details = operations[selected_operation]

python_code = details[0]
lambda_notation = details[1]
lambda_code = details[2]
set_notation = details[5]
function = details[3]
description = details[4]

st.write("Description:", description)

st.subheader("Representations")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Python expression**")
    st.code(python_code, language="python")

    st.markdown("**Lambda calculus**")
    st.write(lambda_notation)

with col2:
    st.markdown("**Python lambda**")
    st.code(lambda_code, language="python")

    st.markdown("**Set theory**")
    st.write(set_notation)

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

results = [function(p, q, r) for p, q, r in combinations]

combinations_display = [
    ["T" if value else "F" for value in row]
    for row in combinations
]

results_display = ["T" if value else "F" for value in results]

import pandas as pd

table_data = {
    "P": [row[0] for row in combinations_display],
    "Q": [row[1] for row in combinations_display],
    "R": [row[2] for row in combinations_display],
    selected_operation: results_display
}

df = pd.DataFrame(table_data)
def colour_truth_value(value):
    if value == "T":
        return "background-color: lightgreen; text-align: center"
    else:
        return "background-color: lightcoral; text-align: center"


styled_df = df.style.map(colour_truth_value)
st.subheader("Truth Table")
st.dataframe(styled_df, hide_index=True, use_container_width=True)