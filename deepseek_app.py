import streamlit as st  #  ✅ Import Streamlit library
from ollama import Client # ✅ Import Ollama Client

# ✅ Create client instance (VERY IMPORTANT)
client = Client(host="http://localhost:11434") # Connect to local Ollama server

st.set_page_config(
    page_title="Custom LLM model by Munna - Ollama",
    layout="centered"
)

st.title("Mr.Munna - Ollama App")

prompt = st.text_area("Enter your prompt:", height=200)

if st.button("Generate Response"):
    if prompt.strip() == "":
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Thinking..."):
            response = client.chat(
                model="deepseek-r1:1.5b",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            st.success("Response Generated!")
            st.write(response["message"]["content"])