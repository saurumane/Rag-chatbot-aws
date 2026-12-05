import chainlit as cl 

from langchain_groq import ChatGroq

llm = ChatGroq(api_key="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", model="openai/gpt-oss-20b", temperature=0)

from rag import search_documents

def generate_answer(question,context):
    prompt=f"""
        You are a helpful health insurance policy assistant of suraksha health policy,
        Answer the question using only the policy conext provided, If you do not find the answer in the provided contest jus say
        "sorry this information is not covered under the suraksha health policy"
        question:
        {question}
        Context :
        {context}
        also Please greet users politely when they greet you, 

        Areas to avoid providing answer Strictly:
        Investment tip
        Questions other than health insurance
        mathematical problems
        any general information
    """
    response = llm.invoke(prompt)
    return response.content


@cl.on_chat_start
async def start():
    await cl.Message(content="Hello Ask Me Anything About Suraksha Health Policy").send()

@cl.on_message
async def main(message :cl.Message):
    
    question = message.content
    chunks = search_documents(question)
    answer = generate_answer(question,chunks)
    await cl.Message(content=answer, elements=str(chunks)).send()