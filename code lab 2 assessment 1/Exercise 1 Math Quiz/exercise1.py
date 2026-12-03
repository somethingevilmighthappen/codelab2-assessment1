from tkinter import *
from random import randint, choice


#raises the selected screen so it appears above the other screens
def switch_to_frame(frame):
    frame.tkraise()


#saves the selected difficulty and displays the instructions
def choose_difficulty(level):
    global max_number

    # this controls the biggest values for each difficulty
    max_number = {"Easy": 10, "Medium": 100, "Hard": 1000}[level]

    label2.config(text=f"You picked the {level.lower()} difficulty.")
    switch_to_frame(frame2)


#resets the score so you can start a new quiz
def start_quiz():
    global question_number, score

    question_number = 0
    score = 0
    score_label.config(text="Score: 0")

    switch_to_frame(frame3)
    next_question()

def retry_quiz():
    retry_button.pack_forget()
    entry1.pack(pady=15)
    submit_button.pack()
    start_quiz()


#creates next questions for the quiz and also picks where the question is adding or subtracting
def decideOperation():
    return choice(["+", "-"])
def next_question():
    global question_number, answer, time_left, timer_id

    #ends the quiz after any number i set the question number to, also handles the ranks for the score
    if question_number >= 10:
        rank = get_rank(score)
        question_label.config(text=f"Quiz finished! Final score: {score}\nRank: {rank}")
        feedback_label.config(text="")
        entry1.pack_forget()
        submit_button.pack_forget()
        retry_button.pack(pady=5)
        timer_label.config(text="")
        if timer_id is not None:
            root.after_cancel(timer_id)
            timer_id = None
        return

    question_number += 1

    #this just picks random numbers based on the max number of the difficulty and also adds subtraction to the mix
    first = randint(1, max_number)
    second = randint(1, max_number)
    operation = choice(["+", "-"])

    if operation == "+":
        answer = first + second
    else:
    #keeps subtraction non-negative because i like it that way
        first, second = max(first, second), min(first, second)
        answer = first - second

    ##displays the questions, the amount of questions and the entry box for answering
    question_label.config(
        text=f"Question {question_number}/10: {first} {operation} {second} = ?"
    )
    feedback_label.config(text="")
    entry1.delete(0, END)
    entry1.focus_set()

    #10 seconds for a question
    time_left = 10
    update_timer()


#kills the timer if the player decides to go back to the main menu
def back_to_main_menu():
    global timer_id

    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None

    #this just keeps the entry and submission button visible at all times during the quiz
    entry1.pack()
    submit_button.pack()

    feedback_label.config(text="")
    timer_label.config(text="")
    switch_to_frame(frame1)


#updates the countdown per second lol
def update_timer():
    global time_left, timer_id

    timer_label.config(text=f"Time left: {time_left} seconds")

    #marks the question as a fail/time out if you dont answer on time
    if time_left <= 0:
        check_answer(timed_out=True)
    else:
        time_left -= 1
        timer_id = root.after(1000, update_timer)


#checks the answer or if the player is out of time
def check_answer(timed_out=False):
    global score, timer_id

    #stops the timer if theres nothing to answer
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None

    if timed_out:
        feedback_label.config(text=f"Time's up! The answer was {answer}.")
    else:
        #ensures the answer being entered is a whole number and not some random decimal/blank
        try:
            player_answer = int(entry1.get())
        except ValueError:
            feedback_label.config(text="Enter a whole number.")

            #this basically pauses the timer if you are entering an invalid number to give you a chance
            timer_id = root.after(1000, update_timer)
            return

        #gives 10 points to the player for a correct answer!
        if player_answer == answer:
            score += 10
            feedback_label.config(text="Correct!")
        else:
            feedback_label.config(text=f"Incorrect. The answer was {answer}.")

    score_label.config(text=f"Score: {score}")

    #this is just a pause before the next question shows up
    root.after(1200, next_question)

def get_rank(final_score):
    #ranks are given based on the score you got from the quiz
    if final_score == 100:
        return "Perfect!"
    elif final_score >= 80:
        return "A"
    elif final_score >= 60:
        return "B"
    elif final_score >= 40:
        return "C"
    else:
        return "Failed!"


#windooooooooows
root = Tk()
root.config(bg="#FFFFFF")
root.title("Math Quiz")
root.geometry("500x500")

#variables for the quiz
question_number = 0
score = 0
answer = 0
time_left = 10
timer_id = None
max_number = 10


#this just keeps the title of the game on each frame
label_title = Label(
    root,
    text="Math Quiz!",
    font=("Roboto", 18),
    bg="#FFFFFF",
    fg="#000000"
)
label_title.place(x=185, y=10)


#frame 1 with the selectable difficulties of the quiz

frame1 = Frame(root, bg="#234567")

Label(
    frame1,
    text="Select a difficulty.",
    font=("Roboto", 16),
    bg="#234567",
    fg="#ffffff"
).pack(pady=5)

#a button for each difficulty
for level, color in [
    ("Easy", "#00ff1a"),
    ("Medium", "#eeff03"),
    ("Hard", "#fb0707")
]:
    Button(
        frame1,
        text=level,
        fg=color,
        bg="#000000",
        command=lambda level=level: choose_difficulty(level),
        width=20,
        font=("Roboto", 12)
    ).pack(pady=10)

frame1.place(x=0, y=50, width=500, height=450)


#instructions screen before you start the quiz

frame2 = Frame(root, bg="green")

label2 = Label(
    frame2,
    text="Choose a difficulty.",
    font=("Roboto", 16),
    bg="green",
    fg="#ffffff"
)
label2.pack(pady=10)

Label(
    frame2,
    text="You have 10 seconds to answer each question.",
    font=("Roboto", 14),
    bg="green",
    fg="#ffffff"
).pack(pady=10)

Label(
    frame2,
    text="There are 10 questions total. Are you ready?",
    font=("Roboto", 14),
    bg="green",
    fg="#ffffff"
).pack(pady=10)

Button(
    frame2,
    text="Proceed",
    font=("Roboto", 32),
    fg="#ffffff",
    bg="#000000",
    command=start_quiz
).pack(pady=20)

frame2.place(x=0, y=50, width=500, height=450)


#quiz screen and its "design"

frame3 = Frame(root, bg="green")

question_label = Label(
    frame3,
    text="Solve the questions!",
    font=("Roboto", 16),
    bg="green",
    fg="#ffffff"
)
question_label.pack(pady=10)

timer_label = Label(
    frame3,
    text="",
    font=("Roboto", 14),
    bg="green",
    fg="white"
)
timer_label.pack()

score_label = Label(
    frame3,
    text="Score: 0",
    font=("Roboto", 14),
    bg="green",
    fg="white"
)
score_label.pack(pady=5)

entry1 = Entry(
    frame3,
    font=("Roboto", 16),
    bg="#000000",
    fg="#ffffff",
    width=20
)
entry1.pack(pady=15)

submit_button = Button(
    frame3,
    text="Submit",
    command=check_answer,
    font=("Roboto", 12)
)
submit_button.pack()

feedback_label = Label(
    frame3,
    text="",
    font=("Roboto", 14),
    bg="green",
    fg="white"
)
feedback_label.pack(pady=10)

retry_button = Button(
    frame3,
    text="Retry?",
    command=retry_quiz,
    font=("Roboto", 12)
)

#button that takes you back to the first frame using a command
Button(
    frame3,
    text="Back to main menu",
    command=back_to_main_menu,
    font=("Roboto", 12)
).pack(pady=5)

frame3.place(x=0, y=50, width=500, height=450)


#frame 1 wowowowwo yeah
switch_to_frame(frame1)
root.mainloop()

#links and references used for help
#most of these are from the tutor but there are some videos and w3school ones aswell
#https://youtu.be/83qnO7c12Do
#https://www.w3schools.com/python/ref_random_randint.asp
#https://www.w3schools.com/python/python_tkinter_entry.asp
#https://www.w3schools.com/python/python_tkinter_after.asp

#explanation time!!
# so the very first question was to make a math quiz and it started off pretty easy actually
# i got the multiple frames down pretty quickly then i got pretty frustrated with the rest of it
# man i sure enjoyed replaying the app over and over for changes that didnt even work 
# obviously i started watching videos and guide on how to overcome or make these features work
# as for the design choices i honestly just wanted to get out of the math quiz as quickly as possible because it was the first question
# spending alot of time on it felt pretty bad so thats the reason why the design of the quiz is so simple and unintresting
# atleast all of the features work so thats great like the entry boxes, the random questions and the ranges depending on the difficulty
# also the timer which was really tricky
# adding commands like the operator so i could add subtraction to the quiz

