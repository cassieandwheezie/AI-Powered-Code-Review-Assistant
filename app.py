import streamlit as st
import ast 

st.title("AI Code Review Assistant")

uploaded_file = st.file_uploader(
    "Upload your Python file",
    type=["py"]
)

if uploaded_file is not None:
    contents = uploaded_file.read().decode("utf-8")
    st.code(contents, language="python")

if st.button("Review Code"):
    st.success("Code submitted for review")
    try:
        ast.parse(contents)
        st.success("No syntax errors")
    except SyntaxError as e:
            st.error(f"Syntax Error: {e}")
