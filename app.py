import pandas as pd
import streamlit as st

st.title("Password Security Risk Analyzer")

data = pd.read_csv("common_passwords.csv")

st.subheader("Dataset Preview")
st.write(data.head())

password_column = data.iloc[:,0]

data["length"] = password_column.astype(str).apply(len)

st.subheader("Password Length Distribution")
st.bar_chart(data["length"].value_counts())

data["has_numbers"] = password_column.astype(str).str.contains(r"\d")

st.subheader("Passwords Containing Numbers")
st.bar_chart(data["has_numbers"].value_counts())

st.write("Insight")
st.write("Many commonly used passwords are short and predictable, making them vulnerable to brute force and dictionary attacks.")

st.subheader("Check Your Password Risk")

user_password = st.text_input("Enter a password to evaluate")

if user_password:
    length = len(user_password)
    has_number = any(char.isdigit() for char in user_password)

    st.write("Password Length:", length)
    st.write("Contains Number:", has_number)

    if length < 8:
        st.error("Weak password: too short")
    elif not has_number:
        st.warning("Medium strength: consider adding numbers")
    else:
        st.success("Stronger password pattern detected")