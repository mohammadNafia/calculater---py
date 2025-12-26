"""Base interface for all calculator operations."""
from abc import ABC, abstractmethod


class IOperation(ABC):
    """Base interface for all calculator operations.
    
    Each operation (add, subtract, sin, etc.) implements this interface.
    This is an example of the STRATEGY PATTERN - each operation is a different strategy.
    """
    
    @property
    @abstractmethod
    def name(self) -> str:
        """The command name used to invoke this operation (e.g., 'add', 'sin')."""
        pass
    
    @property
    @abstractmethod
    def help(self) -> str:
        """Help text showing how to use this operation."""
        pass
    
    @abstractmethod
    def evaluate(self, *args: float) -> float:
        """Executes the operation with the given arguments.
        
        Args:
            *args: Variable number of numeric arguments for the operation
            
        Returns:
            The result of the calculation
        """
        pass

