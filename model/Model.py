from common.IModel import IModel


class Model(IModel):
    def getHello(self) -> str:
        return "Hello World!"
