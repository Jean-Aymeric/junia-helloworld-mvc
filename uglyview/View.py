from common import *


class View(IView):

    def display(self, message: str) -> None:
        print(message + "prout")
