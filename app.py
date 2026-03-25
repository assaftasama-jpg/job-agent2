import streamlit as st
import pandas as pd

data = {
    "Company": ["Amazon", "Maersk", "DHL"],
    "Role": [
        "Supply Chain Manager",
        "Logistics Operations Manager",
        "Warehouse Operations Manager"
    ],
    "Score": [90, 85, 80]
}

df = pd.DataFrame(data)

st.title("Supply Chain Job Agent")

st.dataframe(df)

job = st.selectbox("Select job", df["Role"])

row = df[df["Role"] == job].iloc[0]

st.write("Company:", row["Company"])
st.progress(row["Score"])
