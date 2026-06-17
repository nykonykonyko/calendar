from tkinter import *
import calendar
screen = Tk()
screen.geometry("500x500")
screen.config(background="blue",border=10,borderwidth=10,relief="raised")
screen.title("Calendar")
def getcalendar():
    y = int(year.get())
    print(y)
    output = calendar.calendar(y)
    print(output)
    newindow = Tk()
    newindow.config(background="cyan")
    newindow.geometry("600x600")
    Label(newindow,font="Courier 10 bold",text=output).grid(row=5,column=1,padx=20)
    newindow.mainloop()



Label(screen,text="Enter the year").pack()
year = Entry(screen)
year.pack()
Button(screen,text="Show calendar",command=getcalendar).pack()



screen.mainloop()