"""Square root operation - calculates the square root of a number."""
import math
from src.Models.operation import IOperation


class Sqrt(IOperation):
    """Square root operation - calculates the square root of a number.
    
    Example: sqrt 16 → 4
    Domain: x ≥ 0
    """
    
    @property
    def name(self) -> str:
        return "sqrt"
    
    @property
    def help(self) -> str:
        return "sqrt x - Square root of x"
    
    def evaluate(self, *args: float) -> float:
        """Implement square root with domain validation.
        
        Returns:
            Square root of the argument
            
        Raises:
            ValueError: If not exactly 1 argument or if argument is negative
        """
        if len(args) != 1:
            raise ValueError("Square root requires exactly 1 argument")
        
        if args[0] < 0:
            raise ValueError("Square root is only defined for non-negative numbers")
        
        return math.sqrt(args[0])

