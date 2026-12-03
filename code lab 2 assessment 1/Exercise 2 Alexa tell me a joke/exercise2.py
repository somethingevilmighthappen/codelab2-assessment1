import random
import tkinter as tk
from pathlib import Path
#THIS WAS ADDED SO IT WOULD LOOK NICER THANK YOU
import customtkinter as ctk

#i also made this read the text file that was provided woohoo
#formatting so it tells you the joke, then you click punchline to reveal the punchline
def load_jokes():
    path = Path(__file__).with_name("randomJokes.txt")
    jokes = []

    with path.open(encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            setup, separator, punchline = line.partition("?")
            if separator and punchline.strip():
                jokes.append((setup.strip() + "?", punchline.strip()))

    return jokes


#this is where the jokes are loaded. if it somehow manages to load nothing it will throw an error
try:
    jokes = load_jokes()
except FileNotFoundError:
    jokes = []

#keeps track of the current joke
current_joke = None


#randomly picks a joke then sets it up
def choose_joke():
    global current_joke

    if not jokes:
        setup_label.config(text="Couldn't find any jokes.\nCheck randomJokes.txt.")
        punchline_label.config(text="")
        return

    current_joke = random.choice(jokes)
    setup_label.config(text=current_joke[0])
    punchline_label.config(text="")


#this is the punchline button used to show the punchline of the joke
def show_punchline():
    if current_joke:
        punchline_label.config(text=current_joke[1])


#ok now heres where i started designing this like an iphone because the math quiz one sucked the soul out of me and i felt bad
BG = "#111216"
PHONE = "#202127"
CARD = "#2B2D35"
WHITE = "#F7F7FA"
MUTED = "#A8A9B3"
BLUE = "#013E7A"

#windows and such
root = tk.Tk()
root.title("Joke Time")
root.geometry("390x780")
root.resizable(False, False)
root.configure(bg=BG)

#stuff below just shapes the window to look like an iphone
phone = ctk.CTkFrame(
    root,
    fg_color=PHONE,
    corner_radius=36,
    border_color="#41434B",
    border_width=2,
    width=360,
    height=740
)
phone.place(relx=0.5, rely=0.5, anchor="center")

#status bar wow
status = tk.Frame(phone, bg=PHONE)
status.pack(fill="x", padx=22, pady=(16, 8))

tk.Label(status, text="9:41", bg=PHONE, fg=WHITE,
         font=("Roboto", 11, "bold")).pack(side="left")
tk.Label(status, text="●  Wi-Fi  ▰", bg=PHONE, fg=WHITE,
         font=("Roboto", 10)).pack(side="right")

#when i watched a video i was wondering this did (this is literally just decoration upon finishing the video)
island = tk.Frame(phone, bg="#050506", height=28, width=110)
island.place(relx=0.5, y=14, anchor="n")

#this is for the app title
tk.Label(
    phone,
    text="Alexa, can you tell me a joke?",
    bg=PHONE,
    fg=WHITE,
    font=("Roboto", 16, "bold")
).pack(pady=(36, 4))
#subtitle....
tk.Label(
    phone,
    text="i took a look at these jokes in the text file aaaaaand i instantly closed it",
    bg=PHONE,
    fg=MUTED,
    font=("Roboto", 7)
).pack(pady=(0, 24))

#display the joke in this box
card = ctk.CTkFrame(
    phone,
    fg_color=CARD,
    corner_radius=20
)
card.pack(fill="x", padx=20, pady=8)

tk.Label(
    card,
    text="are you ready to hear a joke?",
    bg=CARD,
    fg=BLUE,
    font=("Roboto", 9, "bold")
).pack(anchor="w", padx=22, pady=(24, 18))

#this right here shows the joke setup. when you first run the app, it just tells you to click the button for the setup
setup_label = tk.Label(
    card,
    text='click the button below for a joke!',
    bg=CARD,
    fg=WHITE,
    font=("Roboto", 17, "bold"),
    wraplength=270,
    justify="left",
    height=4,
    anchor="nw"
)
setup_label.pack(fill="x", padx=22)

#shows the punchline after clicking the button that says punchline on it
punchline_label = tk.Label(
    card,
    text="",
    bg=CARD,
    fg="#D6D6DC",
    font=("Roboto", 14),
    wraplength=270,
    justify="left"
)
punchline_label.pack(fill="x", padx=22, pady=(14, 0))


#keeps the buttons consistent
def make_button(parent, text, command, bg, fg="white"):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=bg,
        text_color=fg,
        corner_radius=16,
        height=48,
        font=("Arial", 12, "bold")
    )


#buttons for the app, the joke, the punchline, then quitting the app
make_button(
    phone, "Alexa tell me a Joke", choose_joke, BLUE
).pack(fill="x", padx=20, pady=(24, 8))

make_button(
    phone, "Show Punchline", show_punchline, "#3A3C44"
).pack(fill="x", padx=20, pady=8)

make_button(
    phone, "Next Joke", choose_joke, "#3A3C44"
).pack(fill="x", padx=20, pady=8)

make_button(
    phone, "Quit", root.destroy, "#3A3C44", fg="#FF6B6B"
).pack(fill="x", padx=20, pady=8)


root.mainloop()

#references and links again
#a good amount of lines were used from the resources that the tutor provided (pretty awesome!)
#https://youtu.be/n6EcLv7ICtI
#https://youtu.be/lYvm-m-MzGI

#explanation time again
#ok so this one i actually put more effort, especially with the design since i decided to make it like a phone app
#of course i made sure that the code would read randomJokes.txt (which is where all of the jokes come from)
#buttons added with functionality so you can click to generate jokes
#and then you can press the punchline to see the result of the joke
#these jokes stink but i guess thats pretty funny in its own right
#you may have noticed but i didnt really try to change the icons on these apps
#the math quiz one man
#it was working for a bit then it stopped so i just removed it entirely (pretty sure i did this)
