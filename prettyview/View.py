from tkinter import messagebox

from common import *


class View(IView):

    def display(self, message: str) -> None:
        messagebox.showinfo("ma super fenêtre a moi", message)
