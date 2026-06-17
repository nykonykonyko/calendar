from tkinter import *
import calendar
screen = Tk()
screen.geometry("500x500")
screen.config(background="red",border=10,borderwidth=10,relief="raised")
screen.title("Calendar")
def getcalendar():
    y = int(year.get())
    print(y)
    output = calendar.calendar(y)
    print(output)
    t.delete("1.0",END)
    t.insert(END,output)

Label(screen,text="Enter the year").pack()
year = Entry(screen)
year.pack()
Button(screen,text="Show calendar",command=getcalendar).pack()
t = Text()
t.pack()


screen.mainloop()