from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for item in question_data:
    new_q = Question(item["text"], item["answer"])
    question_bank.append(new_q)

quiz = QuizBrain(question_bank)
while True:
    if 
    quiz.next_question()