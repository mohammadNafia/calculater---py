"""Natural logarithm operation (base e)."""
import math
from src.Models.operation import IOperation


class Ln(IOperation):
    """Natural logarithm operation (base e).
    
    Example: ln 2.71828 → ≈1 (because e^1 ≈ 2.71828)
    """
    
    @property
    def name(self) -> str:
        return "ln"
    
    @property
    def help(self) -> str:
        return "ln x - Calculates natural logarithm of x (base e)"
    
    def evaluate(self, *args: float) -> float:
        """Implement natural logarithm with validation.
        
        Returns:
            Natural logarithm of the argument
            
        Raises:
            ValueError: If not exactly 1 argument or if argument is not positive
        """
        if len(args) != 1:
            raise ValueError("Ln requires exactly 1 argument")
        
        if args[0] <= 0:
            raise ValueError("Natural logarithm is only defined for positive numbers")
        
        return math.log(args[0])

