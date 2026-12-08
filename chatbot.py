from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableParallel
from dotenv import load_dotenv
from schemas import RouteQuery, ChatResponse
from prompts import (
    classifier_prompt,
    programming_prompt,
    math_prompt,
    general_prompt,
    summary_prompt,
    final_structured_prompt,
)

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b")
parser = StrOutputParser()

classifier_chain = classifier_prompt | model.with_structured_output(
    RouteQuery, method="json_mode"
)

branch_chain = RunnableBranch(
    (lambda x: x["category"] == "programming", programming_prompt | model | parser),
    (lambda x: x["category"] == "math", math_prompt | model | parser),
    general_prompt | model | parser,
)

parallel_chain = RunnableParallel(
    {
        "category": lambda x: x["category"],
        "main_answer": branch_chain,
        "summary_info": summary_prompt | model | parser,
    }
)

structured_output_chain = final_structured_prompt | model.with_structured_output(
    ChatResponse, method="json_mode"
)
chatbot_chain = (
    RunnableParallel(
        {
            "question": lambda x: x["question"],
            "category": classifier_chain | (lambda x: x.category),
        }
    )
    | parallel_chain
    | structured_output_chain
)
