from services.source_router import select_source

history = []

questions = [
    "What is OpenRTB?",
    "Which campaign has the highest CTR?",
    "Explain why Campaign C performed better using the CTR formula."
]

for question in questions:

    source = select_source(question, history)

    print("Question:", question)
    print("Selected source:", source)
    print()

    history.append({
        "role": "user",
        "content": question
    })