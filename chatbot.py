import os
import chainlit as cl
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from chainlit.data.sql_alchemy import SQLAlchemyDataLayer
from langchain_community.document_loaders import PDFPlumberLoader
load_dotenv()
import json
import sqlite3

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-20b",
    temperature=0,
)

from rag import search_documents

# store list in db 

sqlite3.register_adapter(list,json.dumps)

#### Document reader ############# PDF

def pdf_reader(file_path):
    documents = PDFPlumberLoader(file_path).load()
    documents = [d for d in documents if not d.page_content.startswith("Contents")]
    return documents







# Save chats in database
@cl.data_layer
def get_data_layer():
    return SQLAlchemyDataLayer(conninfo="sqlite+aiosqlite:///chat_history.db")


# Left panel login
@cl.password_auth_callback
def auth_callback(username: str, password: str):
    if (username, password) == ("admin", "admin123"):
        return cl.User(identifier="admin", metadata={"role": "admin"})
    return None


########## Dropdown code ###########
@cl.set_chat_profiles
async def chat_profiles():
    return[
        cl.ChatProfile(
            name = "Suraksha Health Policy Assistant",
            markdown_description = "Anwer Questions from the Suraksha Health Policy Document"
        ),
        cl.ChatProfile(
            name = "General Chat",
            markdown_description = "Ask Any general question it will answer"
        ),
    ]


def RAG_generate_answer(question):
    chunks = search_documents(question)
    context = "\n\n".join(chunks)
    prompt = f"""
        You are a helpful health insurance policy assistant of Suraksha Health Policy.
        Answer the question using only the policy context provided.
        If you do not find the answer in the provided context, say:
        "Sorry, this information is not covered under the Suraksha Health Policy."

        Question:
        {question}

        Context:
        {context}

        Also please greet users politely when they greet you.

        Strictly avoid answering:
        - Investment tips
        - Questions unrelated to health insurance
        - Mathematical problems
        - General knowledge questions
    """
    response = llm.invoke(prompt)
    return response.content

def general_answer(question,document_text = None):
    if document_text:
        prompt = f"""
                You are a helpful Ai assistant , answer the user's question using this document context

                Document context : 
                {document_text}
                
                question : {question}
                """
        print(document_text)
    else:
        prompt = f"""
        You are a friendly and helpgul AI assistant.answer the user's question clearly and simply

        question : {question}
        """
    print(f"this is the prompt",prompt)
    print("this is text",document_text)
    response = llm.invoke(prompt)
    return response.content

@cl.on_chat_resume
async def resume(thread):
    pass


@cl.on_chat_start
async def start():
    profile = cl.user_session.get("chat_profile")
    if profile == "General Chat":
        await cl.Message(content="Hello!I am your general chat assistane, Ask me anything.").send()
    else:
        await cl.Message(content="Hello! I am your suraksha health Insurance chat assistane, Ask me anything about policy.").send()


@cl.on_message
async def main(message: cl.Message):
    question = message.content
    profile = cl.user_session.get("chat_profile")
    if profile == "General Chat":
        for file in message.elements:
            if file.name.lower().endswith('.pdf'):
                document_text = pdf_reader(file.path)
                print(document_text)
                cl.user_session.set("document_text",document_text)
                await cl.Message(content = f"I have read **{file.name}**.").send()
        document_text = cl.user_session.get("document_text")
        answer = general_answer(question,document_text)
    else:
        answer = RAG_generate_answer(question)
    await cl.Message(content=answer).send()
