import streamlit as st
import requests

st.title("Google Drive AI Assistant")

query = st.text_input("Ask something")

if st.button("Search"):

    response = requests.post(
        "http://127.0.0.1:8000/search",
        json={"message": query}
    )

    data = response.json()

    st.subheader("Files Found")

    if data["files"]:

        for file in data["files"]:

            st.write(file["name"])
            st.markdown(f"[Open File]({file['link']})")

    else:
        st.warning("No files found")