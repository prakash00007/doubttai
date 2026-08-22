from app.rag.generation.llm import generate_answer


context = """
Electric charge is a property of matter.
There are two kinds of electric charges: positive and negative.
Like charges repel each other, while unlike charges attract each other.
"""

question = "What is electric charge?"

answer = generate_answer(question, context)

print(answer)