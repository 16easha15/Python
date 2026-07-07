#motivation msg using list 
from tkinter import *
from random import choice

def show():
	messages = [
	"Success is built through small efforts repeated every day. Keep moving forward.",
	"Challenges are not roadblocks; they are opportunities to grow stronger and wiser.",
	"Believe in your abilities and trust the process, even when progress feels slow.",
	"Every new day gives you another chance to work toward your dreams.",
	"Mistakes are lessons in disguise. Learn from them and continue with confidence.",
	"Stay focused on your goals, and do not let temporary setbacks define your journey.",
	"Great achievements begin with the courage to take the first step.",
	"Your dedication today creates the opportunities you will enjoy tomorrow.",
	"Progress matters more than perfection. Keep improving one step at a time.",
	"Never underestimate the power of consistency, patience, and a positive mindset."
	] 
	m = choice(messages)
	lab_msg.configure(text=m)

root = Tk()
root.title("Motivational Msg App by Easha Kadganve")
root.geometry("800x400+300+50")
root.resizable(False,False)
root.configure(bg="skyblue")
f = ("Times New Roman",30,"bold")

btn_show = Button(root,text="Show Message",font=f,command=show)
btn_show.pack(pady=30)
lab_msg = Label(root,font=f,wraplength=600,bg="skyblue")
lab_msg.pack(pady=30)
root.mainloop()

