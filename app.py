# import streamlit as st
# from pathlib import Path
# from langchain.agents import create_sql_agent
# from langchain.sql_database import SQLDatabase
# from langchain.agents.agent_types import AgentType
# from langchain.callbacks import StreamlitCallbackHandler
# from langchain.agents.agent_toolkits import SQLDatabaseToolkit
# from sqlalchemy import create_engine
# import sqlite3
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# import os


# st.set_page_config(page_title="Chat with DB")
# st.title("Chat with your Database")

# LOCALDB="USE_LOCALDB"
# MYSQL="USE_MYSQL"

# radio_opt=["Use SQLLite 3 Database-Student.db","Connect to your Sql db"]

# selected_opt=st.sidebar.radio(label="Choose the database:",options=radio_opt)

# if radio_opt.index(selected_opt)==1:
#     db_uri=MYSQL
#     mysql_host=st.sidebar.text_input("Provide MYSQL Host")
#     mysql_user=st.sidebar.text_input("Provide MYSQL username:")
#     mysql_password=st.sidebar.text_input("Enter your password:",type="password")
#     mysql_db=st.sidebar.text_input("MySQL database")

# else:
#     db_uri=LOCALDB

# load_dotenv()

# api_key=os.getenv("GROQ_API")

# if not db_uri:
#     st.info("Please enter the database information")


# llm=ChatGroq(api_key=api_key,model_name="meta-llama/llama-4-scout-17b-16e-instruct",streaming=True)

# @st.cache_resource(ttl="2h")

# def configure_db(db_uri,mysql_host=None,mysql_user=None,mysql_password=None,mysql_db=None):
#     if db_uri==LOCALDB:
#         dbfilepath = (Path(__file__).parent / "student.db").absolute()

#         creator= lambda:sqlite3.connect(f"file:{dbfilepath}?mode=ro",uri=True)
#         return SQLDatabase(create_engine("sqlite:///", creator=creator))
#     elif db_uri==MYSQL:
#         if not (mysql_host and mysql_user and mysql_password and mysql_db):
#             st.error("Please provide all MySQL connection details.")
#             st.stop()

#         return SQLDatabase(create_engine(f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}/{mysql_db}"))   

# if db_uri==MYSQL:
#     db=configure_db(db_uri,mysql_host,mysql_user,mysql_password,mysql_db)

# else:
#     db=configure_db(db_uri)

# toolkit=SQLDatabaseToolkit(db=db,llm=llm)

# agent=create_sql_agent(
#     llm=llm,
#     toolkit=toolkit,
#     verbose=True,
#     agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION
# )

# if "messages" not in st.session_state or st.sidebar.button("Clear message history"):

#     st.session_state["messages"]=[{"role":"assistant","content":"How can I help you?"}]


# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).write(msg["content"])

# user_query=st.chat_input(placeholder="Ask anything from the database")

# if user_query:
#     st.session_state.messages.append({"role":"user","content":user_query})
#     with st.chat_message("assistant"):
#         streamlit_callback=StreamlitCallbackHandler(st.container())
#         response=agent.run(user_query,callbacks=[streamlit_callback])
#         st.session_state.messages.append({"role":"assistant","content":response})
#         st.write(response)


import streamlit as st
from pathlib import Path
import sqlite3
from sqlalchemy import create_engine
from langchain_community.utilities import SQLDatabase

# Constants for DB selection
LOCALDB = "SQLite (Local)"
MYSQL = "MySQL"

# -------------------------
# Configure DB
# -------------------------
def configure_db(db_uri, mysql_host=None, mysql_port=None, mysql_user=None, mysql_password=None, mysql_db=None):
    if db_uri == LOCALDB:
        # SQLite database file path
        dbfilepath = (Path(__file__).parent / "student.db").absolute()
        creator = lambda: sqlite3.connect(f"file:{dbfilepath}?mode=ro", uri=True)
        return SQLDatabase(create_engine("sqlite:///", creator=creator))

    elif db_uri == MYSQL:
        # Ensure all MySQL details are provided
        if not (mysql_host and mysql_port and mysql_user and mysql_password and mysql_db):
            st.error("Please provide all MySQL connection details.")
            st.stop()

        connection_url = f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}:{mysql_port}/{mysql_db}"
        return SQLDatabase(create_engine(connection_url))

# -------------------------
# Streamlit UI
# -------------------------
st.sidebar.header("Database Configuration")

db_uri = st.sidebar.radio("Select Database", [LOCALDB, MYSQL])

if db_uri == LOCALDB:
    st.sidebar.info("Using local SQLite database (student.db in project folder).")
    db = configure_db(db_uri)

elif db_uri == MYSQL:
    st.sidebar.info("Enter MySQL connection details below:")
    mysql_host = st.sidebar.text_input("MySQL Host", value="localhost")
    mysql_port = st.sidebar.text_input("MySQL Port", value="3306")
    mysql_user = st.sidebar.text_input("MySQL Username", value="root")
    mysql_password = st.sidebar.text_input("MySQL Password", type="password")
    mysql_db = st.sidebar.text_input("MySQL Database")

    if st.sidebar.button("Connect to MySQL"):
        try:
            db = configure_db(
                db_uri,
                mysql_host=mysql_host,
                mysql_port=mysql_port,
                mysql_user=mysql_user,
                mysql_password=mysql_password,
                mysql_db=mysql_db,
            )
            st.success(f"✅ Connected to MySQL database `{mysql_db}` on {mysql_host}:{mysql_port}")
        except Exception as e:
            st.error(f"❌ Connection failed: {e}")
