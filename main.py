# This is the "Finishing-Button-Logic" branch in GitBash
import tkinter as tk


button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%", "√"]


row = len(button_values)
column = len(button_values[0])

window = tk.Tk()
window.geometry("300x300")
window.resizable(False,False)
window.title("Calculator.")
window.config(background= "#263212")

for i in range(4):
    window.grid_columnconfigure(i, weight=1)

for i in range(6):
    window.grid_rowconfigure(i, weight = 1)

calc_display = tk.Entry(window, foreground= "#D4D4D2", background= "#1C1C1C", font = ("Arial", 32), justify= "right", width = 1,)
calc_display.insert(0, "0")
calc_display.grid(row = 0, column = 0, sticky = "nsew", ipady = 10, columnspan=4)
calc_display.config(state = "readonly", readonlybackground= "#1C1C1C" )

for row_index, row_values in enumerate(button_values):
    for column_index, value in enumerate(row_values):
        button = tk.Button(window, text=value, font = ("bold"), width = row_index -1, height = 1, background = "#505050", activebackground= "#6e6e6e", foreground= "white", highlightthickness= 3, highlightbackground= "#111806", command = lambda value=value:button_clicked(value))
        button.grid(row=row_index + 1, column=column_index, sticky = "nsew",)
        if value in right_symbols:
            button.config(background= "#FFB246", foreground= "black", activebackground= "#fcc16d")
        elif value in top_symbols:
            button.config(background= "#d3d3d3", foreground= "black", activebackground= "white")
            if value == "√":
                button.config(background = "#505050", activebackground= "#6e6e6e", foreground = "white" )

# A + B, A - B, A * B, A/B
# 2 Operand and 1 operator

A = "0"
B = None
Operator = None

def button_clicked(value):
    global button_values, top_symbols, right_symbols, A, B, Operator
    
    calc_display.config(state = "normal")
    
    if value in top_symbols:
        if value == "AC":
            calc_display.delete(0, tk.END)
            calc_display.insert(0,"0")
            calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
            return
        elif value == "+/-":
            pass
        elif value == "%":
            pass
        elif value == "√":
            pass
            
    elif value in right_symbols:
        if value == "÷":
            pass

        elif value == "×":
            pass
        elif value == "-":
            pass
        elif value == "+":
            pass
        elif value == "=":
            pass

    else:
        if value == ".":
            pass
        elif value in "0123456789":
            if calc_display.get() == "0":
                calc_display.delete(0, tk.END)

     
    calc_display.insert(tk.END,value)
    calc_display.config(state="readonly", readonlybackground= "#1C1C1C",)




window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

window.geometry(f'{window_width}x{window_height}+{window_x}+{window_y}')

window.mainloop()
