# main.py
import tkinter as tk
from app import ImageProcessingApp

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessingApp(root)
    root.mainloop()
