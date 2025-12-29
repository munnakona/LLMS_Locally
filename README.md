🚀 LLMs Running Locally with Streamlit & Ollama

Run Large Language Models (LLMs) locally using Ollama and build an interactive Streamlit web app to chat with models like Gemma 3 — no cloud APIs required.

This project demonstrates how to connect Streamlit with a locally running Ollama model using Python.

✨ Features

✅ Run LLMs 100% locally

✅ Streamlit-based clean UI

✅ Ollama Python client integration

✅ Supports models like Gemma 3, DeepSeek, etc.

✅ No API keys required

🧠 Model Used

Gemma 3 (270M)

gemma3:270m


You can easily swap this with any other Ollama-supported model.

🛠️ Tech Stack

Python 3.9+

Streamlit

Ollama

Local LLMs

📂 Project Structure
LLMS_Locally/
│
├── app.py              # Main Streamlit app
├── gemma3_app.py       # Gemma 3 specific app
├── deepseek_app.py     # DeepSeek model app
└── README.md

⚙️ Prerequisites

Make sure you have the following installed:

1️⃣ Install Ollama

👉 https://ollama.com

Verify installation:

ollama --version

2️⃣ Pull the Gemma 3 Model
ollama pull gemma3:270m

3️⃣ Start Ollama Server
ollama serve


Ollama runs at:

http://localhost:11434

📦 Install Python Dependencies
pip install streamlit ollama


(Optional but recommended)

pip install -r requirements.txt

▶️ Run the Streamlit App
streamlit run app.py


Then open:

http://localhost:8501

🧪 Example Code (Core Logic)
from ollama import Client
import streamlit as st

client = Client(host="http://localhost:11434")

response = client.chat(
    model="gemma3:270m",
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print(response["message"]["content"])

🖥️ App UI Preview

Enter your prompt

Click Generate Response

Get instant answers from your local LLM

🔄 Change Model Easily

Just update this line in the code:

model="gemma3:270m"


Examples:

model="llama3"
model="deepseek-r1"
model="mistral"

⚠️ Common Issues
❌ Connection refused

➡️ Make sure Ollama is running:

ollama serve

❌ Model not found

➡️ Pull the model first:

ollama pull gemma3:270m

📌 Use Cases

Local AI chatbots

Privacy-first LLM apps

Learning & experimenting with open-source LLMs

Offline AI applications

👨‍💻 Author

Munna Kona
🔗 GitHub: https://github.com/munnakona

⭐ Support

If you find this useful:

⭐ Star the repo

🍴 Fork it

🧠 Experiment with more models
