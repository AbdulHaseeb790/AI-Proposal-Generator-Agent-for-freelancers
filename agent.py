import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
load_dotenv(dotenv_path='D:\proposal_agent\.env')
llm=ChatGroq(model='llama-3.3-70b-versatile')
prompt=ChatPromptTemplate.from_template("""
You are {name}, a professional freelancer with expertise in {skills}.
Your hourly rate is {rate} per hour.

A client has sent you the following project requirement. Write a detailed and professional proposal to win this project.

The proposal must include:
1. Project Understanding
2. Proposed Approach
3. Tech Stack
4. Timeline
5. Deliverables
6. Estimated Cost (based on your hourly rate of {rate})

Client Requirement:
{requirement}

Write the proposal in first person as {name}.
""")
def generate_proposal(requirement: str, name: str, skills: str, rate: str):
    chain=prompt|llm
    response=chain.invoke({"requirement": requirement, "name": name, "skills": skills, "rate": rate})
    return response.content
