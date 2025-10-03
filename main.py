def statimer():
    global stime, flag
    flag = 0
    start_time = time()
    stime = start_time
    sec = 0
    milsec = 0
    for sec in range(0, 60):  
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))
        sleep(0.1)
        milsec += 1
        lbl1.config(text="{}:{}" .format(sec, milsec))

def stotimer():
    global etime, stime, flag
    stop_time = time()
    etime = stop_time
    actual_time = etime - stime
    lbl1.config(text="{:.3f}" .format(actual_time))
    flag = 1

def restimer():
    global flag
    flag = 0
    lbl1.config(text="0.000")

from tkinter import *
from time import *
import itertools

root = Tk()
root.title("ETU Timer")
root.geometry("800x500")

lbl1 = Label(master=root, text="0.000", foreground="dark green", font=("Century", 27))
lbl1.place(x=340, y=80)

btn1 = Button(master=root, text="Start", command=statimer, background="green2", foreground="snow", font=("Yu Gothic Medium", 14), relief="groove")
btn1.place(x=250, y=160)

btn2 = Button(master=root, text="Stop", command=stotimer, background="red2", foreground="snow", font=("Yu Gothic Medium", 14), relief="groove")
btn2.place(x=360, y=160)

btn3 = Button(master=root, text="Reset", command=restimer, background="navy", foreground="snow", font=("Yu Gothic Medium", 14), relief="groove")
btn3.place(x=460, y=160)

root.mainloop()