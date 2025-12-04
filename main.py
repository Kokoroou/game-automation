"""
Simple screenshot utility with a Tkinter button.

This module creates a small GUI window with a single button.
When clicked, it captures the entire screen and saves it as 'screenshot.png'.
"""

import tkinter as tk
from PIL import ImageGrab


def capture_screen():
    """
    Capture the entire screen and save to 'screenshot.png'.
    """
    screenshot = ImageGrab.grab()
    screenshot.save("screenshot.png")


def main():
    """
    Create a Tkinter window containing one button to capture screen.
    """
    window = tk.Tk()
    window.title("Screen Capture")

    btn = tk.Button(window, text="Capture Screen", command_capture=capture_screen)
    btn.pack(padx=20, pady=20)

    window.mainloop()


if __name__ == "__main__":
    main()
