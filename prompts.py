from langchain_core.prompts import PromptTemplate


classifier_prompt = PromptTemplate(
    template="""
    Classify the following user question into exactly one of these categories:
    - programming (coding, debugging, software, algorithms, frameworks)
    - math (equations, calculus, algebra, statistics, word problems)
    - general (everything else: history, science, daily advice, general knowledge)

    User Question: {question}
    """,
    input_variables=["question"],
)


programming_prompt = PromptTemplate(
    template="""
    You are an expert Programming Assistant.
    Provide a clear, accurate answer with clean code examples if helpful.

    Question: {question}
    """,
    input_variables=["question"],
)

math_prompt = PromptTemplate(
    template="""
    You are a patient Math Tutor.
    Solve the problem clearly step-by-step and explain the reasoning.

    Question: {question}
    """,
    input_variables=["question"],
)

general_prompt = PromptTemplate(
    template="""
    You are a helpful General Assistant.
    Provide a clear, well-structured, and easy-to-understand answer.

    Question: {question}
    """,
    input_variables=["question"],
)


summary_prompt = PromptTemplate(
    template="""
    Based on the user's question below, write a very short 1-2 sentence summary
    of the core concept and list 3 to 5 relevant keywords.

    Question: {question}
    """,
    input_variables=["question"],
)


final_structured_prompt = PromptTemplate(
    template="""
    Combine the following information into the required structured format.

    Category: {category}
    Main Answer: {main_answer}
    Summary & Keywords Draft: {summary_info}
    """,
    input_variables=["category", "main_answer", "summary_info"],
)