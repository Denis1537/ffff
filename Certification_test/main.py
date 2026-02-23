import tkinter as tk
from gui.main_window import MainWindow


def main():
    root = tk.Tk()
    root.title("Сертификация знаний учеников")
    root.geometry("1000x700")

    # Минимальный размер окна
    root.minsize(900, 600)

    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()