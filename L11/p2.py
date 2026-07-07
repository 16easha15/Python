#motivation msg using dict 
from tkinter import *
from random import choice

def show():
	messages = {
    	"The future depends on what you do today.": "Mahatma Gandhi",
    	"Success is not final, failure is not fatal: it is the courage to continue that counts.": "Winston Churchill",
    	"Believe you can and you're halfway there.": "Theodore Roosevelt",
    	"Do not wait for opportunity. Create it.": "George Bernard Shaw",
    	"Dream big and dare to fail.": "Norman Vaughan",
    	"Hard work beats talent when talent doesn't work hard.": "Tim Notke",
    	"Stay hungry, stay foolish.": "Steve Jobs",
    	"The only way to do great work is to love what you do.": "Steve Jobs",
    	"It always seems impossible until it's done.": "Nelson Mandela",
    	"Push yourself, because no one else is going to do it for you.": "Unknown"
}

	message,author = choice(list(messages.items()))
	lab_msg.configure(text=message)
	lab_aut.configure(text=author)

root = Tk()
root.title("Motivational Msg App 2 by Easha Kadganve")
root.geometry("900x500+300+50")
root.resizable(False,False)
root.configure(bg="skyblue")
f = ("Times New Roman",30,"bold")

btn_show = Button(root,text="Show Message",font=f,command=show)
btn_show.pack(pady=30)
lab_msg = Label(root,font=f,wraplength=600,bg="skyblue",bd="5",relief="solid",padx=10,pady=10)
lab_msg.pack(pady=30)
lab_aut = Label(root,font=f,wraplength=600,bg="skyblue",bd="5",relief="solid",padx=10,pady=10)
lab_aut.pack(pady=30)
root.mainloop()

