import streamlit as st
import pandas as pd

st.set_page_config(page_title="Concept Learning Demo", layout="wide")

st.title("🧠 Concept Learning using Sales Dataset (Find-S Algorithm)")

# -----------------------------
# Sample Dataset
# -----------------------------
data = {
    "Age": ["Young", "Young", "Middle", "Senior", "Senior", "Middle"],
    "Income": ["High", "High", "Medium", "Low", "Low", "High"],
    "Student": ["No", "Yes", "Yes", "Yes", "No", "Yes"],
    "Previous Purchase": ["No", "Yes", "Yes", "No", "Yes", "Yes"],
    "Buy": ["No", "Yes", "Yes", "Yes", "No", "Yes"]
}

df = pd.DataFrame(data)

st.subheader("Sales Dataset")
st.dataframe(df, use_container_width=True)

# -----------------------------
# Positive and Negative Examples
# -----------------------------
positive = df[df["Buy"] == "Yes"]
negative = df[df["Buy"] == "No"]

col1, col2 = st.columns(2)

with col1:
    st.success("Positive Examples")
    st.dataframe(positive)

with col2:
    st.error("Negative Examples")
    st.dataframe(negative)

# -----------------------------
# Find-S Algorithm
# -----------------------------
st.header("Find-S Algorithm")

attributes = list(df.columns[:-1])

positive_examples = positive[attributes].values.tolist()

hypothesis = positive_examples[0].copy()

steps = []

steps.append({
    "Step": 1,
    "Example": positive_examples[0],
    "Hypothesis": hypothesis.copy()
})

step = 2

for example in positive_examples[1:]:

    for i in range(len(hypothesis)):
        if hypothesis[i] != example[i]:
            hypothesis[i] = "?"

    steps.append({
        "Step": step,
        "Example": example,
        "Hypothesis": hypothesis.copy()
    })

    step += 1

step_df = pd.DataFrame(steps)

st.subheader("Hypothesis Evolution")
st.dataframe(step_df)

st.success(f"Final Hypothesis: {hypothesis}")

# -----------------------------
# Predict New Customer
# -----------------------------
st.header("Predict New Customer")

age = st.selectbox("Age", sorted(df["Age"].unique()))
income = st.selectbox("Income", sorted(df["Income"].unique()))
student = st.selectbox("Student", sorted(df["Student"].unique()))
purchase = st.selectbox("Previous Purchase", sorted(df["Previous Purchase"].unique()))

new_customer = [age, income, student, purchase]

st.write("New Customer:", new_customer)

match = True

for i in range(len(hypothesis)):
    if hypothesis[i] != "?" and hypothesis[i] != new_customer[i]:
        match = False
        break

if st.button("Predict"):
    if match:
        st.success("Prediction: Customer will BUY the product.")
    else:
        st.error("Prediction: Customer will NOT BUY the product.")

# -----------------------------
# Explanation
# -----------------------------
st.header("How Find-S Works")

st.markdown("""
1. Ignore all negative examples.
2. Start with the first positive example.
3. Compare each new positive example.
4. If attribute values differ, replace with '?'.
5. Continue until all positive examples are processed.
6. The final hypothesis is the most specific hypothesis consistent with all positive examples.
""")