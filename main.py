# This is the "Finishing-Button-Logic" branch in GitBash
import tkinter as tk
import math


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

# A and B start as floats so calculator math always uses numbers, not strings.
A = 0.0
B = 0.0
Operator = None
waiting_for_new_number = False

def button_clicked(value):
    # waiting_for_new_number must be global because the button logic changes it after √ and =.
    global button_values, top_symbols, right_symbols, A, B, Operator, waiting_for_new_number
    
    calc_display.config(state = "normal")
    
    if value in top_symbols:
        if value == "AC":
            # AC resets the saved numbers, operator, and fresh-input flag.
            A = 0.0
            Operator = None
            B = 0.0
            waiting_for_new_number = False
            calc_display.delete(0, tk.END)
            calc_display.insert(0,"0")
            calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
            return
        elif value == "+/-":
            current_number = calc_display.get()

            # Do not try to flip signs on empty, error, zero, or bare square-root displays.
            if current_number in ["0", "", "√", "Error"]:
             calc_display.config(state = "readonly")
             return
            elif current_number.startswith("√"):
                # For values like √9, flip the sign of the number after the √ symbol.
                number_part = current_number.replace("√", "", 1)
                calc_display.delete(0, tk.END)
                if number_part.startswith("-"):
                    calc_display.insert(0, "√" + number_part[1:])
                else:
                    calc_display.insert(0, "√-" + number_part)
            elif current_number.startswith("-"):
                calc_display.delete(0)
            else:
                calc_display.insert(0, "-")

             

        elif value == "%":
            # Remove a leading √ before converting, so √9 can be treated as the number 9.
            current_number = calc_display.get().replace("√", "", 1)
            # These values cannot be converted to floats, so show Error instead of crashing.
            if current_number in ["", "-", "Error"]:
                calc_display.delete(0, tk.END)
                calc_display.insert(0, "Error")
                calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
                return
            new_percent = float(current_number)

            new_percent = (new_percent/100)
            calc_display.delete(0, tk.END)
            calc_display.insert(0, new_percent)

        elif value == "√":
            # √ is stored as the pending operator and shown in the display before the number.
            Operator = "√"

            calc_display.delete(0, tk.END)
            calc_display.insert(0,value)
            # The next digit belongs after √ instead of continuing the old display value.
            waiting_for_new_number = True


             
             
    elif value in right_symbols:
        if value in ["÷", "×", "-", "+"]:
            current_number = calc_display.get()
            # If the calculator is showing Error, ignore operators until the user enters a number or AC.
            if current_number == "Error":
                calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
                return
            # Empty display means the user is changing the pending operator.
            if current_number not in ["", "√"]:
                if current_number.startswith("√"):
                    # If a normal operator is pressed after √9, first solve √9 and save that as A.
                    current_number = current_number.replace("√", "", 1)
                    # A bare √ or √- is not a complete number, so it cannot become A.
                    if current_number in ["", "-"]:
                        calc_display.delete(0, tk.END)
                        calc_display.insert(0, "Error")
                        calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
                        return
                    current_number = float(current_number)
                    # Square root of a negative number is not supported by this simple calculator.
                    if current_number < 0:
                        calc_display.delete(0, tk.END)
                        calc_display.insert(0, "Error")
                        calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
                        return
                    A = math.sqrt(current_number)
                else:
                    # Normal operator case: save the current display as the first operand.
                    A = float(current_number)
                calc_display.delete(0, tk.END)
            elif current_number == "√":
                # If the user presses √ then an operator, clear the incomplete √ display.
                calc_display.delete(0, tk.END)
            Operator = value
            # A normal operator should make the next typed number become B.
            waiting_for_new_number = False

        elif value == "=":
            if Operator == "√":
                # For √9, remove the √ before converting the remaining text to a float.
                current_number = calc_display.get().replace("√", "", 1)

                # √, √-, empty display, and Error cannot be square-rooted.
                if current_number in ["", "-", "Error"]:
                    calc_display.delete(0, tk.END)
                    calc_display.insert(0, "Error")
                    calc_display.config(state = "readonly", readonlybackground="#1C1C1C")
                    return
                A = float(current_number)

                # Negative square roots are shown as Error in this simple calculator.
                if A < 0:
                    calc_display.delete(0, tk.END)
                    calc_display.insert(0, "Error")
                    
                else:
                    result = math.sqrt(A)
                    calc_display.delete(0, tk.END)
                    calc_display.insert(0, result)
                    # Save the result so it can be used by the next operation.
                    A = result
                    # After =, the next digit should start a brand-new number.
                    waiting_for_new_number = True
                # Clear the operator because the pending square-root calculation is done.
                Operator = None
            elif Operator == "+":
                # Pressing "=" right after an operator reuses A as B.
                B = A if calc_display.get() == "" else float(calc_display.get())
                calc_display.delete(0,tk.END)
                result = A + B
                calc_display.insert(0,result)
                # Save the result and make the next digit start fresh after =.
                A = result
                Operator = None
                waiting_for_new_number = True
            elif Operator == "-":
                # Pressing "=" right after an operator reuses A as B.
                B = A if calc_display.get() == "" else float(calc_display.get())
                calc_display.delete(0, tk.END)
                result = A - B
                calc_display.insert(0, result)
                # Save the result and make the next digit start fresh after =.
                A = result
                Operator = None
                waiting_for_new_number = True
            elif Operator == "×":
                # Pressing "=" right after an operator reuses A as B.
                B = A if calc_display.get() == "" else float(calc_display.get())
                calc_display.delete(0,tk.END)
                result = A*B
                calc_display.insert(0,result)
                # Save the result and make the next digit start fresh after =.
                A = result
                Operator = None
                waiting_for_new_number = True
            elif Operator == "÷":
                # Pressing "=" right after an operator reuses A as B.
                B = A if calc_display.get() == "" else float(calc_display.get())
                calc_display.delete(0, tk.END)
                # Dividing by zero would crash, so show Error instead.
                if B == 0:
                    calc_display.insert(0, "Error")
                else:
                    result = A/B
                    calc_display.insert(0,result)
                    # Save the result and make the next digit start fresh after =.
                    A = result
                    waiting_for_new_number = True
                # Clear the operator because the pending division calculation is done.
                Operator = None
    else:
        if value == ".":
            C = calc_display.get()
            if waiting_for_new_number is True:
                # Keep the square-root symbol visible for input like "√9".
                if C == "√":
                    # Typing "." after √ starts a decimal square root number: √0.
                    calc_display.insert(tk.END,"0.")
                else:
                    # After = or an operator, "." starts a fresh decimal number.
                    calc_display.delete(0, tk.END)
                    calc_display.insert(0,"0.")
                waiting_for_new_number = False
            elif C == "Error":
                # Typing "." after Error starts a fresh decimal number.
                calc_display.delete(0, tk.END)
                calc_display.insert(0,"0.")
            elif C == "√":
                # A bare √ followed by "." should become √0.
                calc_display.insert(tk.END,"0.")
            elif "." not in C:
                # Only allow one decimal point in the current number.
                calc_display.insert(tk.END,".")
        elif value in "0123456789":
            if waiting_for_new_number is True:
                # Do not erase "√" when the user is typing a square-root number.
                if calc_display.get() != "√":
                    # After = or a normal operator, the next digit starts a fresh number.
                    calc_display.delete(0, tk.END)
                waiting_for_new_number = False

            if calc_display.get() in ["0", "Error"]:
                # Replace leading 0 or Error with the new digit.
                calc_display.delete(0, tk.END)
            calc_display.insert(tk.END, value)

            

     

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
