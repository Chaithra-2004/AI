import streamlit as st
import json
import os

USER_FILE = "users.json"


# Load users
def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as f:
        return json.load(f)


# Save users
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)


def login_page():

    st.title("🔐 Login to Energy Optimization System")

    option = st.selectbox("Choose Option", ["Login", "Sign Up"])

    users = load_users()

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    # LOGIN
    if option == "Login":

        if st.button("Login"):

            if username in users and users[username] == password:

                st.success("Login Successful ✅")

                st.session_state["logged_in"] = True
                st.session_state["username"] = username

                st.rerun()

            else:
                st.error("Invalid Username or Password")

    # SIGNUP
    if option == "Sign Up":

        if st.button("Create Account"):

            if username in users:
                st.error("Username already exists")

            else:
                users[username] = password
                save_users(users)

                st.success("Account Created Successfully 🎉")

                st.session_state["logged_in"] = True
                st.session_state["username"] = username

                st.rerun()