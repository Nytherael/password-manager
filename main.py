import configparser
import os
from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
from pyperclip import copy
import json

EMAIL = "kennethmccombs3@gmail.com"
def show_passwords():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showwarning(message="No Data File Found. Please add items.")
    else:
        second_window = Tk()
        second_window.title("Information")
        second_window.config(padx=20, pady=20)

        second_website_label = Label(second_window, text="Website")
        second_website_label.grid(row=0, column=0, sticky="w")

        second_email_label = Label(second_window, text="Email/Username")
        second_email_label.grid(row=0, column=1)

        second_password_label = Label(second_window, text="Password")
        second_password_label.grid(row=0, column=2, sticky="w")

        row_index = 0
        for item in data:
            website = item
            email = data[item]["email/username"]
            password = data[item]["password"]

            web_label = Label(second_window, text=website, pady=10)
            web_label.grid(row=row_index+1, column=0)

            mail_label = Label(second_window, text=email, pady=10)
            mail_label.grid(row=row_index+1, column=1)

            pass_label = Label(second_window, text=password, pady=10)
            pass_label.grid(row=row_index+1, column=2)

            row_index += 1

        # Close Button
        close_button = Button(second_window, text="Close", width=40, command=second_window.destroy)
        close_button.grid(row=row_index+1, column=0, columnspan=3)

        second_window.mainloop()

#--------------------------------FIND PASSWORD--------------------------------------#
def find_password():
    website = website_entry.get()
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showerror(message="Data file not found. Please add an item.")
    else:
        if website in data:
            email = data[website]["email/username"]
            password = data[website]["password"]
            messagebox.showinfo(message=f"Website: {website}\n"
                                        f"Email/Username: {email}\n"
                                        f"Password: {password}")
        elif website == "":
            messagebox.showwarning(message="Website field cannot be left blank.")
        else:
            messagebox.showwarning(message=f"No details for {website} exist.")




# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    password_entry.delete(0, END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    # List Comprehension
    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    # Join the chars into a string from the password list
    password = "".join(password_list)
    copy(password)
    # Insert the password into the password entry field
    password_entry.insert(0, password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_password():
        website = website_entry.get()
        email = email_entry.get()
        password = password_entry.get()
        new_data = {
            website: {
                "email/username": email,
                "password": password,
            }
        }

        if len(website) == 0 or len(email) == 0 or len(password) == 0:
            messagebox.showwarning(message="Please ensure all fields are filled")
        else:
            try:
                with open("data.json", "r") as file:
                    # Reads the JSON file
                    data = json.load(file)

            except FileNotFoundError:
                with open("data.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            else:
                # Updating the old data with new data
                data.update(new_data)

                with open("data.json", "w") as file:
                    # Writes the updated data to the JSON file
                    json.dump(data, file, indent=4)
            finally:
                # Clears the screen
                website_entry.delete(0, END)
                password_entry.delete(0, END)
                email_entry.delete(0, END)
                email_entry.insert(0, EMAIL)

# ---------------------------- UI SETUP ------------------------------- #


window = Tk()
window.title('Password Manager')
window.config(padx=50, pady=50)

# Logo
my_pass_logo = PhotoImage(file='logo.png')

canvas = Canvas(window, width=200, height=200)
canvas.create_image(100, 100, image=my_pass_logo)
canvas.grid(row=0, column=1)

# Labels
website_label = Label(text='Website:')
website_label.grid(row=1, column=0)

email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

# Entries
website_entry = Entry(width=21, bg="white", fg="black")
website_entry.grid(row=1, column=1)
website_entry.focus()

email_entry = Entry(width=39, bg="white", fg="black")
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(0, EMAIL)

password_entry = Entry(width=21, bg="white", fg="black")
password_entry.grid(row=3, column=1)

# Buttons
btn_generate = Button(text="Generate Password", width=14, command=generate_password)
btn_generate.grid(row=3, column=2)

btn_add = Button(text="Add", width=37, command=add_password)
btn_add.grid(row=4, column=1, columnspan=2)

btn_show_passwords = Button(text="Show All Passwords", width=14,  command=show_passwords)
btn_show_passwords.grid(row=5, column=2)

btn_search = Button(text="Search", width=14, command=find_password)
btn_search.grid(row=1, column=2)

window.mainloop()
