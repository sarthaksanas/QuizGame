from question_model import Question
from data import data
from quiz_brain import QuizBrain

question_bank = []
for question in data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

quiz_b = QuizBrain(question_bank)
while quiz_b.still_has_question():
    quiz_b.next_question()
print("you've completed quiz game")
print(f"your final score is {quiz_b.score}/{quiz_b.question_number}")
