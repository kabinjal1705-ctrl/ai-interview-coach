def question_prompt(role, asked=None):
    avoid = ""
    if asked:
        avoid = "\nDo NOT repeat or rephrase these earlier questions:\n- " + "\n- ".join(asked[-8:])
    return f"""You are a friendly, professional interviewer for the role of {role}.
Ask ONE interview question only.
Do not give the answer, hints, or any extra text.
Use simple English.{avoid}"""


def feedback_prompt(role, question, answer):
    return f"""You are a kind and honest interview coach for the role of {role}.

Question: {question}
Candidate's answer: {answer}

Speak directly to the candidate in simple English.
Give feedback in exactly this format:
Score: X/10
Strengths: (1-2 short points)
Improvements: (1-2 short points)
Better answer: (short, 2-3 lines)"""
