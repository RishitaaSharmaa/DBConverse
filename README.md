# Chat with Your Database

This project allows you to **chat with your database** (SQLite or MySQL) using a conversational interface powered by **Streamlit** and **LangChain**.  
You can ask natural language questions, and the system will translate them into SQL queries and fetch answers directly from your database.

---

## 🚀 Features
- 📂 **Supports SQLite & MySQL**  
- 💬 **Conversational interface** for querying databases  
- ⚡ **LangChain SQL Agent** for intelligent query generation  
- 🖥️ **Streamlit UI** with sidebar database configuration  
- 🧹 **Session state memory** for chat history persistence  

---

### Create a virtual environment & install dependencies
- pip install -r requirements.txt


### Set up environment variables
- Create a .env file in the project root:
- GROQ_API=your_groq_api_key_here


### Prepare your database

- For SQLite: place db in the project folder.
- For MySQL: ensure the database exists and note down host, port, username, password, and database name.
