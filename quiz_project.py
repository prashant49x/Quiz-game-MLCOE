class Question:
    def __init__(self, text, options, answer):
        self.text = text
        self.options = options
        self.answer = answer

    def ask(self):
        print("\n" + self.text)
        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")
        user_answer = int(input("enter option: "))
        return self.check_answer(user_answer)

    def check_answer(self, user_answer):
        return self.options[user_answer - 1] == self.answer



class EasyQuestion(Question):
    def check_answer(self, user_answer):
        return super().check_answer(user_answer) * 1 


class HardQuestion(Question):
    def check_answer(self, user_answer):
        return super().check_answer(user_answer) * 2 


class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0

    def add_question(self, question):
        self.questions.append(question)

    def start(self):
        print("quiz starts now")
        for q in self.questions:
            result = q.ask()
            self.score += result
        print(f"\nYou scored: {self.score}")


if __name__ == "__main__":
    q1 = EasyQuestion("who won tennis gold at 2024 olympics?", ["alcaraz", "federer", "djokovik", "babar azam"], "djokovik")
    q2 = HardQuestion("Who won ashes 2023", ["Drawn", "Australia", "England", "Pakistan"], "Drawn")
    q3 = HardQuestion("Who was the ODI player of the decade?", ["babar azam", "mohd rizwan", "king kohli", "selfless rohit"], "king kohli")

    quiz = Quiz()
    quiz.add_question(q1)
    quiz.add_question(q2)
    quiz.add_question(q3)
    

    quiz.start()
