from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# 1. Create model
model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# 2. Create prompt
prompt = ChatPromptTemplate.from_template(
    "{question}"
)

# Output Parser
output_parser = StrOutputParser()

# 3. Create chain: Prompt | Model | Output
chain = prompt | model | output_parser

# 4. Send 3 different prompts
questions = [
    "What is LangChain? Explain in simple words.",
    "What is the difference between AI and Generative AI in simple words?",
    "Explain Python in 3 simple sentences."
]

# 5. Execute chain
for question in questions:

    response = chain.invoke({
        "question": question
    })

    print("\nQuestion:", question)
    print("Answer:", response)
    print("-" * 50)
