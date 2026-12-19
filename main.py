from tkinter import * #import * means bring everything from that module into this file

root=Tk()#creates main window
root.geometry("600x600")#sets size of window
root.title("Tic Tac Toe")#sets title of window


frame1=Frame(root)#creates frame inside main window
frame1.pack()#adds frame to the main window
titlelabel=Label(frame1,text="Tic Tac Toe",font="Verdana 30 italic bold underline",bg="light green")
titlelabel.pack()#adds label to frame1

#frame 2 is for the buttons
frame2=Frame(root)
frame2.pack()


board={1:" " ,2:" " ,3:" " ,
       4:" " ,5:" " ,6:" " ,
       7:" " ,8:" " ,9:" " }


turn="X" #global variable to keep track of whose turn it is
def play_x(event):
    global turn
    button=event.widget
    if turn=="X":
        button["text"]="X"
        turn="O"
    else:
        button["text"]="O"
        turn="X"

while turn not in ["X","O"]:
    turn="X"

#main board
#da first row
button1=Button(frame2,text=" ", width=15, height=10,bg="pink")
button1.grid(row=0,column=0)
button1.bind("<Button-1>", play_x)

button2=Button(frame2,text=" " ,width=15, height=10,bg="light blue")
button2.grid(row=0,column=1) 
button2.bind("<Button-1>", play_x)

button3=Button(frame2,text=" ", width=15, height=10, bg="pink")
button3.grid(row=0,column=2)
button3.bind("<Button-1>", play_x)

#da second row
button4=Button(frame2,text=" ", width=15, height=10,bg="light blue")
button4.grid(row=1,column=0)
button4.bind("<Button-1>", play_x)

button5=Button(frame2,text=" " ,width=15, height=10,bg="pink")
button5.grid(row=1,column=1)
button5.bind("<Button-1>", play_x)

button6=Button(frame2,text=" ", width=15, height=10,bg="light blue")
button6.grid(row=1,column=2)
button6.bind("<Button-1>", play_x)

#da third row
button7=Button(frame2,text=" ", width=15, height=10, bg="pink")
button7.grid(row=2,column=0)
button7.bind("<Button-1>", play_x)

button8=Button(frame2,text=" " ,width=15, height=10,bg="light blue")
button8.grid(row=2,column=1)
button8.bind("<Button-1>", play_x)

button9=Button(frame2,text=" ", width=15, height=10,bg="pink")
button9.grid(row=2,column=2)
button9.bind("<Button-1>", play_x)

root.mainloop()#keeps window open until closed by user