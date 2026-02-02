from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
TOP_FONT = ("Ariel", 40, "italic")
BOTTOM_FONT = ("Ariel", 60, "bold")
current_card = {}
to_learn = {}


try:
    data = pandas.read_csv("./data/Words to learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("./data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
    print(to_learn)
else:
    to_learn = data.to_dict(orient="records")



# --------------------------------- Functions --------------------------------------------------- #


def next_card():

    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(top_text, text="French", fill="black")
    canvas.itemconfig(bottom_text, text=current_card["French"], fill="black")
    canvas.itemconfig(canvas_image, image=card_front)
    flip_timer = window.after(3000, func=flip_card)


def flip_card():

    canvas.itemconfig(top_text, text="English", fill="white")
    canvas.itemconfig(bottom_text, text=current_card["English"], fill="white")
    canvas.itemconfig(canvas_image, image=card_back)


def is_known():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    data.to_csv("data/Words to learn.csv", index=False)
    next_card()


# --------------------------------- UI --------------------------------------------------- #

window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, func=flip_card)

# Flash cards
card_front = PhotoImage(file="./images/card_front.png")
card_back = PhotoImage(file="./images/card_back.png")
canvas = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
canvas_image = canvas.create_image(400, 263, image=card_front)
canvas.grid(row=0, column=0, columnspan=2)
top_text = canvas.create_text(400, 150, text="", font=TOP_FONT)
bottom_text = canvas.create_text(400, 263, text="", font=BOTTOM_FONT)

# Buttons
tick_image = PhotoImage(file="./images/right.png")
tick_button = Button(image=tick_image, highlightthickness=0, command=is_known)
tick_button.grid(row=1, column=1)

cross_image = PhotoImage(file="./images/wrong.png")
cross_button = Button(image=cross_image, highlightthickness=0, command=next_card)
cross_button.grid(row=1, column=0)

next_card()
window.mainloop()
