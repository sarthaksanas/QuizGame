class Question:
    def __init__(self, text, answer):
        self.text = text
        self.answer = answer


new_q = Question("capital", "mumbai")
print(new_q.answer)
