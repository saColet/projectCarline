"""
Carline Display System
A simple "Now Serving" style display for school carline numbers.
Designed to run fullscreen on a TV display.

Author: Your Name
Purpose: Display carline pickup numbers for parents
"""

import tkinter as tk
from tkinter import font as tkfont

class CarlineDisplay:
    """
    Main application class that handles both the display and controls.
    
    Why use a class? 
    - Keeps all our variables and functions organized together
    - Makes it easier to manage the state (current number, settings, etc.)
    - Allows us to create multiple windows that share data
    """
    
    def __init__(self):
        # ============================================================
        # STEP 1: Create the main control window
        # This is the small window where staff enters numbers
        # ============================================================
        self.control_window = tk.Tk()
        self.control_window.title("Carline Control Panel")
        self.control_window.geometry("400x300")
        
        # ============================================================
        # STEP 2: Create a variable to track the current number
        # StringVar is special - when it changes, any widget using it
        # automatically updates. This is called "data binding"
        # ============================================================
        self.current_number = tk.StringVar()
        self.current_number.set("001")  # Starting number
        
        # ============================================================
        # STEP 3: Build the control panel interface
        # ============================================================
        self.setup_control_panel()
        
        # ============================================================
        # STEP 4: Create the display window (for the TV)
        # Toplevel creates a second window that's connected to our main app
        # ============================================================
        self.display_window = tk.Toplevel(self.control_window)
        self.display_window.title("Carline Display - Move to TV")
        self.setup_display_window()
        
        # ============================================================
        # STEP 5: Bind keyboard shortcuts for quick operation
        # ============================================================
        self.setup_keyboard_shortcuts()
    
    def setup_control_panel(self):
        """
        Creates all the controls for the staff to use.
        
        Layout explanation:
        - We use frames to group related widgets together
        - pack() is the simplest way to arrange widgets (top to bottom)
        - padx/pady adds spacing around widgets for readability
        """
        
        # Title label
        title_label = tk.Label(
            self.control_window,
            text="Carline Control Panel",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)
        
        # ------------------------------
        # Current number display (so staff can see what's showing)
        # ------------------------------
        current_frame = tk.Frame(self.control_window)
        current_frame.pack(pady=10)
        
        tk.Label(current_frame, text="Currently Displaying:", font=("Arial", 12)).pack()
        
        # This label uses textvariable - it automatically updates when
        # self.current_number changes. No manual refresh needed!
        self.current_label = tk.Label(
            current_frame,
            textvariable=self.current_number,
            font=("Arial", 24, "bold"),
            fg="blue"
        )
        self.current_label.pack()
        
        # ------------------------------
        # Number entry section
        # ------------------------------
        entry_frame = tk.Frame(self.control_window)
        entry_frame.pack(pady=10)
        
        tk.Label(entry_frame, text="Enter Number:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
        
        # Entry widget for typing in a specific number
        self.number_entry = tk.Entry(
            entry_frame,
            font=("Arial", 14),
            width=8,
            justify="center"
        )
        self.number_entry.pack(side=tk.LEFT, padx=5)
        
        # Button to set the entered number
        set_button = tk.Button(
            entry_frame,
            text="Set Number",
            font=("Arial", 12),
            command=self.set_number,  # This connects the button to our function
            bg="#4CAF50",
            fg="white"
        )
        set_button.pack(side=tk.LEFT, padx=5)
        
        # ------------------------------
        # Quick action buttons
        # ------------------------------
        button_frame = tk.Frame(self.control_window)
        button_frame.pack(pady=20)
        
        # NEXT button - most commonly used
        next_button = tk.Button(
            button_frame,
            text="NEXT\n(↑ or Enter)",
            font=("Arial", 14, "bold"),
            command=self.next_number,
            bg="#2196F3",
            fg="white",
            width=12,
            height=2
        )
        next_button.pack(side=tk.LEFT, padx=10)
        
        # PREVIOUS button - in case of mistakes
        prev_button = tk.Button(
            button_frame,
            text="PREVIOUS\n(↓)",
            font=("Arial", 14, "bold"),
            command=self.prev_number,
            bg="#FF9800",
            fg="white",
            width=12,
            height=2
        )
        prev_button.pack(side=tk.LEFT, padx=10)
        
        # ------------------------------
        # Fullscreen toggle button
        # ------------------------------
        self.fullscreen_button = tk.Button(
            self.control_window,
            text="Toggle Fullscreen (F11)",
            font=("Arial", 10),
            command=self.toggle_fullscreen
        )
        self.fullscreen_button.pack(pady=10)
        
        # Instructions
        instructions = tk.Label(
            self.control_window,
            text="Tip: Drag the Display window to your TV,\nthen press F11 for fullscreen",
            font=("Arial", 9),
            fg="gray"
        )
        instructions.pack(pady=5)
    
    def setup_display_window(self):
        """
        Creates the large display that shows on the TV.
        
        Design choices:
        - Black background for high contrast on TV
        - Very large font so it's readable from a distance
        - Simple layout so it's not distracting
        """
        
        # Set window background to black
        self.display_window.configure(bg="black")
        
        # Start with a reasonable size (will go fullscreen on TV)
        self.display_window.geometry("800x600")
        
        # Track fullscreen state
        self.is_fullscreen = False
        
        # ------------------------------
        # "Now Calling" header text
        # ------------------------------
        header_label = tk.Label(
            self.display_window,
            text="NOW CALLING",
            font=("Arial", 48, "bold"),
            fg="white",
            bg="black"
        )
        header_label.pack(pady=(50, 20))
        
        # ------------------------------
        # The big number display
        # This is the star of the show!
        # ------------------------------
        self.big_number_label = tk.Label(
            self.display_window,
            textvariable=self.current_number,  # Linked to our StringVar
            font=("Arial", 200, "bold"),
            fg="#00FF00",  # Bright green - very visible
            bg="black"
        )
        self.big_number_label.pack(expand=True)
        
        # ------------------------------
        # School name at the bottom (customize this!)
        # ------------------------------
        school_label = tk.Label(
            self.display_window,
            text="Your School Name - Carline Pickup",
            font=("Arial", 24),
            fg="white",
            bg="black"
        )
        school_label.pack(pady=(20, 50))
    
    def setup_keyboard_shortcuts(self):
        """
        Keyboard shortcuts make the system much faster to use.
        
        bind() connects a keyboard event to a function.
        The <Key> syntax is Tkinter's way of identifying keys.
        """
        
        # Up arrow or Enter = Next number
        self.control_window.bind("<Up>", lambda event: self.next_number())
        self.control_window.bind("<Return>", lambda event: self.set_number())
        
        # Down arrow = Previous number
        self.control_window.bind("<Down>", lambda event: self.prev_number())
        
        # F11 = Toggle fullscreen on display window
        self.display_window.bind("<F11>", lambda event: self.toggle_fullscreen())
        
        # Escape = Exit fullscreen
        self.display_window.bind("<Escape>", lambda event: self.exit_fullscreen())
    
    def set_number(self):
        """
        Sets the display to whatever number is typed in the entry box.
        
        Includes validation to make sure it's actually a number,
        and formats it with leading zeros for consistency.
        """
        entered = self.number_entry.get().strip()
        
        # Validate: make sure it's a number
        if entered.isdigit():
            # Format with leading zeros (e.g., "5" becomes "005")
            formatted = entered.zfill(3)
            self.current_number.set(formatted)
            
            # Clear the entry box for the next input
            self.number_entry.delete(0, tk.END)
        else:
            # If not a valid number, show an error briefly
            self.current_label.config(fg="red")
            self.control_window.after(500, lambda: self.current_label.config(fg="blue"))
    
    def next_number(self):
        """
        Increments the current number by 1.
        
        This is the most common operation - staff just clicks NEXT
        when the current car has been served.
        """
        try:
            current = int(self.current_number.get())
            next_num = current + 1
            
            # Keep it within reasonable bounds (1-999)
            if next_num > 999:
                next_num = 1
            
            self.current_number.set(str(next_num).zfill(3))
        except ValueError:
            # If something goes wrong, reset to 001
            self.current_number.set("001")
    
    def prev_number(self):
        """
        Decrements the current number by 1.
        
        Useful if someone accidentally hit NEXT too many times.
        """
        try:
            current = int(self.current_number.get())
            prev_num = current - 1
            
            # Don't go below 1
            if prev_num < 1:
                prev_num = 999
            
            self.current_number.set(str(prev_num).zfill(3))
        except ValueError:
            self.current_number.set("001")
    
    def toggle_fullscreen(self):
        """
        Toggles the display window between fullscreen and windowed mode.
        
        attributes("-fullscreen", True) is the Tkinter way to go fullscreen.
        This is cross-platform and works on Windows, Mac, and Linux.
        """
        self.is_fullscreen = not self.is_fullscreen
        self.display_window.attributes("-fullscreen", self.is_fullscreen)
    
    def exit_fullscreen(self):
        """Exits fullscreen mode (bound to Escape key)."""
        self.is_fullscreen = False
        self.display_window.attributes("-fullscreen", False)
    
    def run(self):
        """
        Starts the application.
        
        mainloop() is what keeps the window open and responsive.
        It continuously checks for events (clicks, key presses, etc.)
        and handles them. The program stays here until you close the window.
        """
        self.control_window.mainloop()


# ============================================================
# MAIN ENTRY POINT
# This is where the program starts when you run it
# ============================================================
if __name__ == "__main__":
    """
    The 'if __name__ == "__main__":' pattern is a Python best practice.
    
    It means: "Only run this code if this file is being run directly"
    (as opposed to being imported by another file)
    
    This allows you to import this file's classes elsewhere without
    automatically starting the application.
    """
    
    print("Starting Carline Display System...")
    print("- Control window: Enter numbers and control the display")
    print("- Display window: Drag to your TV and press F11 for fullscreen")
    print("")
    
    app = CarlineDisplay()
    app.run()
