from abc import ABC, abstractmethod


class IModel(ABC):
    @abstractmethod
    def getHello(self) -> str:
        pass
