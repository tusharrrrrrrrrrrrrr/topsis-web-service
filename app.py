import streamlit as st
import pandas as pd
import re
import tempfile

from topsis_logic import run_topsis
from email_utils import send_email


st.title("TOPSIS Web Service")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])
weights_input = st.text_input("Weights (comma separated)", "1,1,1")
impacts_input = st.text_input("Impacts (comma separated)", "+,+,+")
email = st.text_input("Email ID")

submit = st.button("Submit")


def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)


if submit:
    try:
        if uploaded_file is None:
            st.error("Please upload a CSV file")
            st.stop()

        if not is_valid_email(email):
            st.error("Invalid email format")
            st.stop()

        weights = list(map(float, weights_input.split(",")))
        impacts = impacts_input.split(",")

        df = pd.read_csv(uploaded_file)

        result_df = run_topsis(df, weights, impacts)

        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
            result_df.to_csv(tmp.name, index=False)
            send_email(email, tmp.name)

        st.success("Result has been sent to your email!")

    except Exception as e:
        st.error(str(e))
