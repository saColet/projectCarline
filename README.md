# Carline Display System - Starter Project

A Python/Tkinter project for displaying carline pickup numbers on a TV screen.

**This is a STARTER PROJECT** - Your job is to understand how it works and then improve it!

---

## 🎯 Project Overview

Your school needs a system to display carline pickup numbers on a TV. Parents text their number to the office, and staff enters it into this system to display on a screen.

**Current Features (What's Already Built):**
- Displays ONE number at a time
- Control panel for staff to enter numbers
- NEXT/PREVIOUS buttons to increment/decrement
- Fullscreen mode for TV display

**Your Challenge:** Modify this code to display MULTIPLE numbers at once!

---

## 🚀 Getting Started

### Requirements
- Python 3.x
- Tkinter (included with Python)
- Raspberry Pi (or any computer for testing)

### Run the Program
```bash
python3 carline_display.py
```

### What You'll See
1. **Control Panel Window** - Where you enter numbers
2. **Display Window** - What shows on the TV

---

## 📁 File Structure

```
carline-display-starter/
├── README.md                 # This file
├── carline_display.py        # The main program (START HERE!)
└── .gitignore               # Git configuration
```

---

## 🔍 Understanding the Code

Open `carline_display.py` and look for these key sections:

### 1. The Class Structure
```python
class CarlineDisplay:
    def __init__(self):
        # This runs when the program starts
        # Creates windows and sets up variables
```

### 2. StringVar - The Magic Variable
```python
self.current_number = tk.StringVar()
self.current_number.set("001")
```
**Why is this special?** When you change a `StringVar`, any widget using it automatically updates! This is called "data binding."

### 3. Creating Windows
```python
self.control_window = tk.Tk()           # Main window
self.display_window = tk.Toplevel()     # Second window (for TV)
```

### 4. Layout with pack()
```python
label.pack(pady=10)           # Adds widget with padding
button.pack(side=tk.LEFT)     # Adds widget to the left side
```

### 5. Button Commands
```python
tk.Button(
    text="NEXT",
    command=self.next_number    # Function to call when clicked
)
```

### 6. Keyboard Shortcuts
```python
self.control_window.bind("<Return>", lambda event: self.set_number())
```

---

## 🎓 Your Assignment

### Level 1: Understand the Code
- [ ] Run the program and test all features
- [ ] Read through the code comments
- [ ] Identify what each function does
- [ ] Answer: What does `zfill(3)` do?

### Level 2: Small Modifications
- [ ] Change the school name at the bottom of the display
- [ ] Change the color of the number (hint: look for `fg="#00FF00"`)
- [ ] Change the font size
- [ ] Add your own keyboard shortcut

### Level 3: The Big Challenge 🏆
Modify the program to display **5 numbers at once** instead of just 1!

**Requirements:**
- Show 5 numbers on the TV display
- When a 6th number is added, the oldest one should disappear
- Numbers should be arranged in 2 columns that line up

**Hints:**
- Research Python's `deque` from the `collections` module
- Look up Tkinter's `grid()` layout manager
- Think about how a queue (line) works: First In, First Out (FIFO)

---

## 🧠 Concepts You'll Learn

| Concept | What It Means |
|---------|---------------|
| **Class** | A blueprint that bundles data and functions together |
| **GUI** | Graphical User Interface - windows, buttons, etc. |
| **Event Handling** | Responding to clicks and key presses |
| **Data Binding** | Automatically updating displays when data changes |
| **Queue (FIFO)** | First In, First Out - like a line at a store |
| **Layout Manager** | How widgets are arranged (pack, grid, place) |

---

## 📚 Helpful Resources

- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [Python deque](https://docs.python.org/3/library/collections.html#collections.deque)
- [Tkinter Grid Layout](https://www.pythontutorial.net/tkinter/tkinter-grid/)

---

## 💡 Tips for Success

1. **Test Often** - Run your code after small changes
2. **Read Errors** - Python error messages tell you what's wrong
3. **Use Print Statements** - Add `print()` to see what's happening
4. **Comment Your Code** - Explain what your changes do
5. **Ask Questions** - If you're stuck, ask!

---

## 🏁 Submission

When you complete Level 3:
1. Make sure your code runs without errors
2. Test all features
3. Add comments explaining your changes
4. Push to your GitHub repository

---

## ✨ Extra Credit Ideas

- Add a sound when a new number is added
- Add a "flash" animation when numbers change
- Create a settings panel to customize colors
- Add a clock to the display
- Save/load the queue when the program restarts

---

Good luck! Remember: Every expert was once a beginner. Take it step by step! 🚀
