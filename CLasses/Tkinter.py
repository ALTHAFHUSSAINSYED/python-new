import tkinter as tk
'''
root = tk.Tk()
label = tk.Label(root, text= "HELLO, TKINTER !")
label.place()
root.mainloop()
'''

def on_click():
    label.config(text=f"{entry.get()}")

root = tk.Tk()
root.title("Simple GUI")

frame1 = tk.Frame(root)
frame1.pack(pady=10)

label = tk.Label(frame1,text ="Welcome")
label.pack()

entry = tk.Entry(frame1)
entry.pack()

frame2 = tk.Frame(root)
frame2.pack(pady=10)

button = tk.Button(frame2,text="Greet", command=on_click)
button.pack()

root.mainloop()

