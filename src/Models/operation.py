from abc import ABC, abstractmethod


class IOperation(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass
    
    @property
    @abstractmethod
    def help(self) -> str:
        pass
    
    @abstractmethod
    def evaluate(self, *args: float) -> float:
        pass
