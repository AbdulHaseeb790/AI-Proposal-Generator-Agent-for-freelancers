import streamlit as st
from agent import generate_proposal
st.title("Proposal Generator Agent")
requirement=st.text_area("paste client requirements here ")
name=st.text_input("your name")
skills=st.text_input("your skills:")
hourly=st.text_input("your hourly pays?")   
if st.button("Generate Proposal"):
    with st.spinner("Generating proposal..."):
        result = generate_proposal(requirement,name,skills,hourly)
    st.write(result)
    st.download_button("Download Proposal", result, "proposal.txt")
