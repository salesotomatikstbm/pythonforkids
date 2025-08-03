from tkinter import *
from tkinter import messagebox

tasks_list = []
counter = 1

def inputError():
    if enterTaskField.get() == "":
        messagebox.showerror("Input Error")
        return 0
    return 1

def clear_taskNumberField():
    taskNumberField.delete(0.0, END)

def clear_taskField():
    enterTaskField.delete(0, END)

def insertTask():
    global counter
    if inputError() == 0:
        return
    content = enterTaskField.get() + "\n"
    tasks_list.append(content)
    TextArea.insert('end -1 chars', "[ " + str(counter) + " ] " + content)
    counter += 1
    clear_taskField()

def delete():
    global counter
    if len(tasks_list) == 0:
        messagebox.showerror("No task")
        return
    number = taskNumberField.get(1.0, END)
    if number == "\n":
        messagebox.showerror("Input Error")
        return
    task_no = int(number)
    clear_taskNumberField()
    tasks_list.pop(task_no - 1)
    counter -= 1
    TextArea.delete(1.0, END)
    for i, task in enumerate(tasks_list):
        TextArea.insert('end -1 chars', "[ " + str(i + 1) + " ] " + task)

if __name__ == "__main__":
    gui = Tk()
    gui.configure(background="light green")
    gui.title("ToDo App")
    gui.geometry("250x300")

    enterTask = Label(gui, text="Enter Your Task", bg="light green")
    enterTaskField = Entry(gui)

    Submit = Button(gui, text="Submit", fg="Black", bg="Red", command=insertTask)
    TextArea = Text(gui, height=5, width=25, font="lucida 13")

    taskNumber = Label(gui, text="Delete Task Number", bg="blue")
    taskNumberField = Text(gui, height=1, width=2, font="lucida 13")

    delete = Button(gui, text="Delete", fg="Black", bg="Red", command=delete)
    Exit = Button(gui, text="Exit", fg="Black", bg="Red", command=exit)


    gui.mainloop()
