

from langchain_groq import  ChatGroq 
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()



def generate_summary(topic,api_key, temperature):
    os.environ["GROQ_API_KEY"] = api_key

    llm = ChatGroq(
        model = "llama-3.3-70b-versatile",
        temperature= temperature,

    )

    prompts = ChatPromptTemplate.from_messages([
        ("system","you are helfull support assistance,you are a expert and intellatual poet. "),
        ("human", "write on  {topic} .  donot preamble")
    ])

    chain = prompts | llm 

    res= chain.invoke({"topic":topic})
    return res.content 

