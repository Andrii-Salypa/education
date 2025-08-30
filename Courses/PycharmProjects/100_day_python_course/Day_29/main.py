from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
def generate_password():
    password_input.delete(0, END)

    password_letters = [choice(letters) for char in range(randint(8, 10))]
    password_symbols = [choice(symbols) for symbol in range(randint(2, 4))]
    password_numbers = [choice(numbers) for num in range(randint(2, 4))]

    password_list = password_letters + password_numbers + password_symbols

    shuffle(password_list)

    password = "".join(password_list)
    password_input.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def login_save():
    website = website_input_field.get()
    email = username_email_input.get()
    password = password_input.get()

    if 0 in (len(website), len(email), len(password)):
        messagebox.showinfo(title="warning", message="Please don`t leave any fields empty!")
    else:
        is_ok = messagebox.askquestion(title=website, message=f"Do you want to proceed?\n"
                                                      f"Email: {email}\n"
                                                      f"Password: {password}\n")
        if is_ok == "yes":
            with open("saved_logins.txt", mode="a") as file:
                file.write(f"{website} | {email} | {password}\n")
                website_input_field.delete(0, END)
                password_input.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.config(padx=50, pady=50)
window.title("Password Manager")

canvas = Canvas(width=200, height=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=lock_img)
canvas.grid(column=1, row=0)
#---------------------------------------------------------
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
website_label.focus()

website_input_field = Entry(width=55)
website_input_field.grid(column=1, row=1, columnspan=2)
#---------------------------------------------------------
email_username_label = Label(text="Email/Username:")
email_username_label.grid(column=0, row=2)

username_email_input = Entry(width=55)
username_email_input.grid(column=1, row=2, columnspan=2)

username_email_input.insert(0, "angela@gmail.com")
#---------------------------------------------------------
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

password_input = Entry(width=35)
password_input.grid(column=1, row=3)
#---------------------------------------------------------

generate_button = Button(text="Generate Password", width=16, command=generate_password)
generate_button.grid(column=2, row=3, columnspan=2)

add_button = Button(text="Save Password", width=47, command=login_save)
add_button.grid(column=1, row=4, columnspan=2)
#---------------------------------------------------------



window.mainloop()