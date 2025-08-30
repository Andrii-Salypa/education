from tkinter import *

#Button

def miles_to_km():
    miles = float(input.get())
    km = round(miles * 1.609)
    result_label.config(text=f"{km}")

window = Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

miles_label = Label(text="Miles", font=("Arial", 10))
miles_label.grid(column=2, row=0)

equal_label = Label(text="is equal to", font=("Arial", 10))
equal_label.grid(column=0, row=1)

result_label = Label(text="0", font=("Arial", 10))
result_label.grid(column=1, row=1)

km_label = Label(text="Km", font=("Arial", 10))
km_label.grid(column=2, row=1)

button = Button(text="Calculate", command=miles_to_km)
button.grid(column=1, row=2)

#Entry
input = Entry(width=8) #textbox
input.grid(column=1, row=0)





window.mainloop()