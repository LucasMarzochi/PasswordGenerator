from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
def password_generator():
    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    letters_list = [random.choice(letters) for _ in range(nr_letters)]
    numbers_list = [random.choice(numbers) for _ in range(nr_numbers)]
    symbols_list = [random.choice(symbols) for _ in range(nr_symbols)]

    password_list = letters_list + numbers_list + symbols_list

    random.shuffle(password_list)

    password = "".join(password_list)
    pyperclip.copy(password)
    password_input.insert(0, password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_input.get()
    email = email_username_input.get()
    password = password_input.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Missing input", message="Fill all the blank fields")
    else:
        try:
            with open("passwords.json", "r") as file:
                # Reading data
                data = json.load(file)
        except FileNotFoundError:
            with open("passwords.json", "w") as file:
                json.dump(new_data, file, indent=4)
        else:
                # Updating old data with new data
                data.update(new_data)
                with open("passwords.json", "w") as file:
                # Saving updated data
                    json.dump(data, file, indent = 4)
        finally:
            website_input.delete(0, END)
            password_input.delete(0, END)
# --------------------------- FIND PASSWORD --------------------------#
def find_password():
    website = website_input.get()
    with open("passwords.json") as file:
        find_data = json.load(file)
        
        if website in find_data:
            email = find_data[website]["email"]
            password = find_data[website]["password"]
            messagebox.showinfo(title="Info", message=f"Here is the info: \nWebsite: {website} \nEmail: {email} \nPassword: {password}")



# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200)
logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo)
canvas.grid(column=1, row=0)

# Labels
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
email_username_label = Label(text="Email/Username:")
email_username_label.grid(column=0, row=2)
password_label = Label(text= "Password:")
password_label.grid(column=0, row=3)

# Entries
website_input = Entry(width= 18)
website_input.grid(column=1, row=1)
email_username_input = Entry(width=35)
email_username_input.grid(column=1, row=2, columnspan=2)
email_username_input.insert(0, "example@gmail.com")
password_input = Entry(width=18)
password_input.grid(columnspan=1, column=1, row=3)

# Buttons
generate_password_button = Button(text="Generate Password", command=password_generator)
generate_password_button.grid(column=2, row=3)
add_button = Button(text="Add", width=36, command= save)
add_button.grid(column=1, row=4, columnspan=2)
search_button = Button(text="Search", width= 12, command=find_password)
search_button.grid(column=2, row=1)
window.mainloop()