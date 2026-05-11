# ============================================================
#  SIMPLE GUI CALCULATOR  –  Beginner-Friendly Python Project
#  Uses: tkinter  (built into Python, no install needed!)
# ============================================================

# tkinter is Python's built-in library for creating windows
# and GUI (Graphical User Interface) applications.
import tkinter as tk


# ──────────────────────────────────────────────────────────
#  GLOBAL VARIABLE
#  We use one string variable to hold whatever the user
#  has typed so far (e.g. "12+5").  When they press "=",
#  we evaluate that string as a math expression.
# ──────────────────────────────────────────────────────────
expression = ""   # starts empty when the program opens


# ──────────────────────────────────────────────────────────
#  FUNCTION: press(char)
#  Called every time the user clicks a number or operator
#  button (+, -, *, /).
#  It adds the clicked character to the expression and
#  updates the display label so the user can see what
#  they've typed.
# ──────────────────────────────────────────────────────────
def press(char):
    global expression          # we need to modify the global variable

    expression += str(char)    # append the new character (e.g. "1" or "+")

    # Update the text shown in the input box at the top
    display_var.set(expression)


# ──────────────────────────────────────────────────────────
#  FUNCTION: calculate()
#  Called when the user clicks the "=" button.
#  eval() takes a string like "12+5*2" and computes it,
#  returning the numeric result.
#  If something goes wrong (e.g. user typed "5//0"),
#  we catch the error and show a friendly message.
# ──────────────────────────────────────────────────────────
def calculate():
    global expression

    try:
        # eval() evaluates the math string and returns the answer
        result = eval(expression)

        # Show the result in the display
        display_var.set(result)

        # Replace the expression with the result so the user
        # can keep chaining calculations (e.g. "15 + ...")
        expression = str(result)

    except ZeroDivisionError:
        # Special case: division by zero
        display_var.set("Can't divide by 0")
        expression = ""          # reset so the user can start fresh

    except Exception:
        # Any other invalid input (e.g. clicking "+" twice)
        display_var.set("Error")
        expression = ""


# ──────────────────────────────────────────────────────────
#  FUNCTION: clear()
#  Called when the user clicks the "C" (Clear) button.
#  Resets everything back to a blank state.
# ──────────────────────────────────────────────────────────
def clear():
    global expression

    expression = ""          # wipe the stored expression
    display_var.set("")      # wipe the display


# ──────────────────────────────────────────────────────────
#  FUNCTION: backspace()
#  Called when the user clicks "⌫".
#  Removes only the last character typed – like the
#  Backspace key on a keyboard.
# ──────────────────────────────────────────────────────────
def backspace():
    global expression

    expression = expression[:-1]   # slice off the last character
    display_var.set(expression)


# ══════════════════════════════════════════════════════════
#  BUILD THE WINDOW
# ══════════════════════════════════════════════════════════

# Create the main application window
window = tk.Tk()
window.title("Simple Calculator")   # title shown in the title bar
window.resizable(False, False)       # prevent resizing (keeps layout tidy)
window.configure(bg="#1e1e2e")       # dark background colour


# ──────────────────────────────────────────────────────────
#  DISPLAY  (the text box at the top that shows input/output)
# ──────────────────────────────────────────────────────────

# StringVar is a special tkinter variable that automatically
# updates any widget linked to it when its value changes.
display_var = tk.StringVar()

# Entry widget = single-line text box
# We set it to read-only (state="readonly") so the user
# can only input via our buttons, not the keyboard.
display = tk.Entry(
    window,
    textvariable=display_var,   # link to our StringVar
    font=("Courier New", 28, "bold"),
    bg="#313244",               # slightly lighter than window background
    fg="#cdd6f4",               # light text colour
    insertbackground="white",   # cursor colour
    bd=0,                       # no border
    relief="flat",
    justify="right",            # numbers align to the right (like a real calc)
    state="readonly",           # user cannot type directly
    readonlybackground="#313244",
)
# Place the display spanning all 4 columns, with some padding
display.grid(row=0, column=0, columnspan=4, padx=15, pady=(15, 5), ipady=12, sticky="ew")


# ──────────────────────────────────────────────────────────
#  HELPER FUNCTION: make_button()
#  Instead of writing 20+ identical tk.Button(...) lines,
#  we create one reusable function.
#  Parameters:
#    text    – label shown on the button
#    row/col – where to place it in the grid
#    cmd     – the function to run when clicked
#    color   – background colour (defaults to dark blue-grey)
#    colspan – how many columns the button spans (default 1)
# ──────────────────────────────────────────────────────────
def make_button(text, row, col, cmd, color="#45475a", colspan=1):
    btn = tk.Button(
        window,
        text=text,
        font=("Courier New", 18, "bold"),
        bg=color,
        fg="#cdd6f4",
        activebackground="#585b70",   # colour when the button is clicked
        activeforeground="#ffffff",
        bd=0,
        relief="flat",
        cursor="hand2",              # mouse pointer changes to a hand on hover
        width=4,
        height=2,
        command=cmd,                 # function called on click
    )
    btn.grid(
        row=row, column=col,
        columnspan=colspan,
        padx=5, pady=5,
        sticky="nsew",               # stretch to fill the cell
    )
    return btn


# ──────────────────────────────────────────────────────────
#  BUTTON LAYOUT
#
#  Grid positions (row, column):
#
#     Col:  0      1      2      3
#  Row 1:  [C]   [⌫]   [%]    [÷]
#  Row 2:  [7]   [8]   [9]    [×]
#  Row 3:  [4]   [5]   [6]    [−]
#  Row 4:  [1]   [2]   [3]    [+]
#  Row 5:  [0 ──────]  [.]    [=]
# ──────────────────────────────────────────────────────────

#  ── Row 1: utility buttons ──
make_button("C",  1, 0, clear,                    color="#f38ba8")  # red – dangerous action
make_button("⌫",  1, 1, backspace,                color="#fab387")  # orange – undo
make_button("%",  1, 2, lambda: press("%"),        color="#a6e3a1")  # green
make_button("÷",  1, 3, lambda: press("/"),        color="#89b4fa")  # blue for operators

#  ── Row 2: 7 8 9 × ──
make_button("7",  2, 0, lambda: press("7"))
make_button("8",  2, 1, lambda: press("8"))
make_button("9",  2, 2, lambda: press("9"))
make_button("×",  2, 3, lambda: press("*"),        color="#89b4fa")

#  ── Row 3: 4 5 6 − ──
make_button("4",  3, 0, lambda: press("4"))
make_button("5",  3, 1, lambda: press("5"))
make_button("6",  3, 2, lambda: press("6"))
make_button("−",  3, 3, lambda: press("-"),        color="#89b4fa")

#  ── Row 4: 1 2 3 + ──
make_button("1",  4, 0, lambda: press("1"))
make_button("2",  4, 1, lambda: press("2"))
make_button("3",  4, 2, lambda: press("3"))
make_button("+",  4, 3, lambda: press("+"),        color="#89b4fa")

#  ── Row 5: 0 (wide) . = ──
make_button("0",  5, 0, lambda: press("0"),        colspan=2)  # spans 2 columns
make_button(".",  5, 2, lambda: press("."))
make_button("=",  5, 3, calculate,                 color="#a6e3a1")  # green – confirm


# ──────────────────────────────────────────────────────────
#  MAKE COLUMNS AND ROWS RESIZE EVENLY
#  This tells tkinter that each column/row should expand
#  equally when the window is resized (weight=1 means equal).
# ──────────────────────────────────────────────────────────
for i in range(4):
    window.columnconfigure(i, weight=1)
for i in range(1, 6):
    window.rowconfigure(i, weight=1)


# ──────────────────────────────────────────────────────────
#  KEYBOARD SUPPORT  (bonus feature!)
#  Bind common keyboard keys so the calculator also works
#  without clicking buttons.
# ──────────────────────────────────────────────────────────
def key_press(event):
    """Called automatically whenever the user presses a key."""
    key = event.char   # the character of the pressed key

    if key in "0123456789.+-*/%":
        press(key)
    elif key == "\r":   # Enter key → calculate
        calculate()
    elif key == "\x08": # Backspace key → delete last char
        backspace()

# Bind ALL key presses on the window to our key_press function
window.bind("<Key>", key_press)


# ──────────────────────────────────────────────────────────
#  START THE APPLICATION
#  mainloop() hands control to tkinter.
#  It waits for user events (clicks, key presses) and
#  calls the right functions.  The program runs until
#  the user closes the window.
# ──────────────────────────────────────────────────────────
window.mainloop()