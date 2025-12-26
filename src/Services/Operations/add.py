"""Addition operation - adds all provided numbers together."""
from src.Models.operation import IOperation


class Add(IOperation):
    """Addition operation - adds all provided numbers together.
    
    Demonstrates: Variable arity (accepts any number of arguments)
    Example: add 1 2 3 4 → 10
    """
    
    @property
    def name(self) -> str:
        return "add"
    
    @property
    def help(self) -> str:
        return "add x y [z ...] - Adds all numbers together"
    
    def evaluate(self, *args: float) -> float:
        """Implement addition.
        
        Returns:
            Sum of all arguments, or 0 if no arguments provided
        """
        return sum(args) if args else 0.0

