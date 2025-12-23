from tkinter import  *
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        self.score = Label(text=f"Score: {self.quiz.score}", background=THEME_COLOR, foreground="white")
        self.score.grid(row=0, column=1)

        self.canvas = Canvas(width=300, height=250)
        self.screen_text = self.canvas.create_text(
            150,
            125,
            text="this is where the questions should be.",
            fill=THEME_COLOR,
            font=("Arial", 20, "italic"),
            anchor="center",
            width=300
        )
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        true_img = PhotoImage(file="images/true.png")
        self.true_button = Button(image=true_img, highlightthickness=0, borderwidth=0, command=self.true)
        self.true_button.grid(row=2, column=0)

        false_img = PhotoImage(file="images/false.png")
        self.false_button = Button(image=false_img, highlightthickness=0, borderwidth=0, command=self.false)
        self.false_button.grid(row=2, column=1)

        self.change_question()
        self.window.mainloop()

    def change_question(self):
        q_text = self.quiz.next_question()
        self.canvas.itemconfig(self.screen_text, text=q_text)

    def true(self):
        self.change_question()
        self.score.config(text=f"Score: {self.quiz.check_answer("true")}")

    def false(self):
        self.change_question()
        self.score.config(text=f"Score: {self.quiz.check_answer("false")}")