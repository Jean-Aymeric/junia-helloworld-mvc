from common import *


class Controller:
    __model: IModel
    __view: IView

    def __init__(self, model: IModel, view: IView):
        self.__model = model
        self.__view = view

    def start(self) -> None:
        self.__view.display(self.__model.getHello())
