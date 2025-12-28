from tkinter import *
from tkinter import messagebox
from random import choice,shuffle,randint
import pyperclip
import json
# ---------------------------- SEARCH WEBSITE ------------------------------- #
def search_pass():
    website= website_input.get().lower()
    try:
        with open("data.json","r") as f:
            data=json.load(f)
    except FileNotFoundError:
        messagebox.showwarning(title="Oops!",message="No Data File Found.")
    else:
        if website in data:
            details=data[website]
            messagebox.showinfo(title=website,message=f"Email:{details["email"]}\nPasssword:{details["password"]}")
        else:
            messagebox.showerror(message=f"No details for {website} exists.",title="Oops")



# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def gen_pass():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    l=[]
    l+=[choice(letters) for i in range(randint(8,10))]
    l+=[choice(symbols) for i in range(randint(2,4))]
    l+=[choice(numbers) for i in range(randint(2,4))]

    shuffle(l)
    l="".join(l)
    pass_input.insert(string=l,index=0)

    pyperclip.copy(l)
# ---------------------------- SAVE PASSWORD ------------------------------- #

def add():
    website=website_input.get().lower()
    email=email_input.get()
    password=pass_input.get()
    new_data={
         website:{
              "email":email,
              "password":password,
         }
    }

    if len(website)==0 or len(password)==0:
        messagebox.showerror(title="Oops",message="please don't leave any of the feilds empty")
    else:
        try:
            with open("data.json") as f:
                data= json.load(f)
        except FileNotFoundError:
            with open("data.json","w") as f:
                json.dump(new_data,f,indent=4)
        else:
            data.update(new_data)
            with open("data.json","w") as f:
                json.dump(data,f,indent=4)

        finally:   
            website_input.delete(0,END)
            pass_input.delete(0,END)
    
# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)

canvas=Canvas(height=200,width=200)
mypass=PhotoImage(file="logo.png")
canvas.create_image(100,100,image=mypass)
canvas.grid(column=1,row=0)


website=Label(text="Website :")
website.grid(row=1,column=0)

website_input=Entry(width=35)
website_input.grid(row=1,column=1)
website_input.focus()

search=Button(text="Search",width=15,command=search_pass)
search.grid(row=1,column=2)

email=Label(text="Email/Username :")
email.grid(row=2,column=0)

email_input=Entry(width=50)
email_input.grid(row=2,column=1,columnspan=2)
# email_input.insert(END,"unnatiagarwal1313@gmail.com")

password=Label(text="Password :")
password.grid(row=3,column=0)

pass_input=Entry(width=35)
pass_input.grid(row=3,column=1)

generate_pass=Button(text="Generate Password",width=15,command=gen_pass)
generate_pass.grid(row=3,column=2)

add=Button(text="Add",width=46,command=add)
add.grid(row=4,column=1,columnspan=2)

window.mainloop()