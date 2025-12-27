import tkinter


button_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["/", "*", "-", "+", "="]
top_symbols_list = ["AC", "+/-", "%"]

color_light_grey = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_grey = "#505050"
color_orange = "#ff9500"
color_white = "white"

expression = ""



def button_clicked(value):
    global expression

    try:
        if value == "AC":
            expression = ""
            label.config(text="0")

        elif value == "=":

            result = str(eval(expression))
            label.config(text=result)
            expression = result

        elif value == "√":
            import math
            result = str(math.sqrt(float(expression)))
            label.config(text=result)
            expression = result

        elif value == "+/-":
            if expression.startswith("-"):
                expression = expression[1:]
            else:
                expression = "-" + expression
            label.config(text=expression)

        elif value == "%":
            expression = str(float(expression) / 100)
            label.config(text=expression)

        else:

            expression += str(value)
            label.config(text=expression)

    except Exception:

        label.config(text="Error")
        expression = ""



window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)
window.configure(background=color_black)

frame = tkinter.Frame(window, bg=color_black)
frame.pack()

label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_black,
                      foreground=color_white, anchor="e", padx=10, width=10)
label.grid(row=0, column=0, columnspan=4, sticky="we")

for row_idx, row_content in enumerate(button_values):
    for col_idx, value in enumerate(row_content):
        # Determine colors
        if value in top_symbols_list:
            bg_color, fg_color = color_light_grey, color_black
        elif value in right_symbols:
            bg_color, fg_color = color_orange, color_white
        else:
            bg_color, fg_color = color_dark_grey, color_white

        button = tkinter.Button(frame, text=value, font=("Arial", 25),
                                width=4, height=1,
                                background=bg_color, foreground=fg_color,
                                activebackground=color_white,
                                command=lambda v=value: button_clicked(v))
        button.grid(row=row_idx + 1, column=col_idx, padx=1, pady=1)

window.mainloop()