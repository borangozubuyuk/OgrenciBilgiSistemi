import tkinter as tk
from src.ui.app import StudentInformationSystemApp


def main():
    root = tk.Tk()
    app = StudentInformationSystemApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()