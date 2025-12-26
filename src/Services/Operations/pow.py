"""Power/exponentiation operation (x^y)."""
import math
from src.Models.operation import IOperation


class Pow(IOperation):
    """Power/exponentiation operation (x^y).
    
    Example: pow 2 8 → 2^8 = 256
    """
    
    @property
    def name(self) -> str:
        return "pow"
    
    @property
    def help(self) -> str:
        return "pow x y - Calculates x raised to the power of y (x^y)"
    
    def evaluate(self, *args: float) -> float:
        """Implement exponentiation.
        
        Returns:
            Base raised to the power of exponent
            
        Raises:
            ValueError: If not exactly 2 arguments provided
        """
        if len(args) != 2:
            raise ValueError("Power operation requires exactly 2 arguments (base and exponent)")
        
        return math.pow(args[0], args[1])

