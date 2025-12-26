"""Base-10 logarithm operation."""
import math
from src.Models.operation import IOperation


class Log10(IOperation):
    """Base-10 logarithm operation.
    
    Example: log10 1000 → 3 (because 10^3 = 1000)
    Demonstrates: Domain validation for logarithms
    """
    
    @property
    def name(self) -> str:
        return "log10"
    
    @property
    def help(self) -> str:
        return "log10 x - Calculates base-10 logarithm of x"
    
    def evaluate(self, *args: float) -> float:
        """Implement base-10 logarithm with validation.
        
        Returns:
            Base-10 logarithm of the argument
            
        Raises:
            ValueError: If not exactly 1 argument or if argument is not positive
        """
        if len(args) != 1:
            raise ValueError("Log10 requires exactly 1 argument")
        
        if args[0] <= 0:
            raise ValueError("Logarithm is only defined for positive numbers")
        
        return math.log10(args[0])

