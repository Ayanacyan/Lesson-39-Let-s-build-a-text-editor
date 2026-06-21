from tkinter import*
from tkinter import messagebox

root=Tk()
root.title("Interest Calculator")
root.geometry('400x400')

frame=Frame(master=root, height=200, width=360, bg="white")

lbl1=Label(frame, text='Enter Principle amount', bg="light blue", fg="black",width=18)
lbl2=Label(frame, text='Enter the time', bg="light blue", fg="black",width=18)
lbl3=Label(frame, text='Enter rate of interest', bg="light blue", fg="black",width=18)

principle_entry=Entry(frame)
time_entry=Entry(frame)
rateint_entry=Entry(frame)

def display():
    no1=principle_entry.get()
    no2=time_entry.get()
    no3=rateint_entry.get()
    principle=int(no1)
    time=int(no2)
    rateint=int(no3)
    interest=rateint/100
    simple=principle*time*interest
    amt=principle*(1+interest)**time
    compound=amt-principle
    msg1="Simple interest is: "+str(simple)
    msg2="\nCompound interest is: "+str(compound)
    textbox.insert(END, msg1)
    textbox.insert(END, msg2)

textbox=Text(bg="light green", fg="black")
btn=Button(text="Calculate", command=display, bg="green")

frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
principle_entry.place(x=150, y=20)
lbl2.place(x=20, y=80)
time_entry.place(x=150, y=80)
lbl3.place(x=20, y=140)
rateint_entry.place(x=150, y=140)
btn.place(x=130, y=210)
textbox.place(y=250)

root.mainloop()