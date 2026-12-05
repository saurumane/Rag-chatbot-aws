import chainlit as cl
from langchain_groq import ChatGroq

llm = ChatGroq(api_key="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", model="openai/gpt-oss-20b", temperature=0)
import os
from rag import search_documents

def generate_answer(question, context):
    prompt = f"""You are a helpful health insurance policy assistant.
    Answer the question using only the policy context below.
    If the answer is not in the context, say "I could not find this in the policy."
    Context:
    {context}
    Question: {question}
    Answer:"""
    response = llm.invoke(prompt)
    return response.content

def chat_profiles():
    return [
        cl.ChatProfile(
            name="Health Policy Assistant",
            markdown_description="Ask questions about your health insurance policy.",
        )
    ]
@cl.on_chat_start
async def start():
    await cl.Message(content="Hello! Ask me anything about your health policy.").send()


@cl.on_message
async def main(message: cl.Message):
    question = message.content
    chunks = search_documents(question)
    context = "\n\n".join(chunks)
    answer = generate_answer(question, context)
    sources = []
    for i, chunk in enumerate(chunks):
        sources.append(cl.Text(name=f"Source {i + 1}", content=chunk, display="side"))

    await cl.Message(content=answer, elements=sources).send()
