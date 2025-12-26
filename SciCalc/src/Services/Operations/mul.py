"""Multiplication operation - multiplies all provided numbers."""
from src.Models.operation import IOperation


class Mul(IOperation):
    """Multiplication operation - multiplies all provided numbers.
    
    Example: mul 2 3 4 → 2 * 3 * 4 = 24
    """
    
    @property
    def name(self) -> str:
        return "mul"
    
    @property
    def help(self) -> str:
        return "mul x y [z ...] - Multiplies all numbers together"
    
    def evaluate(self, *args: float) -> float:
        """Implement multiplication.
        
        Returns:
            Product of all arguments, or 1.0 if no arguments (multiplicative identity)
        """
        if not args:
            return 1.0
        result = 1.0
        for num in args:
            result *= num
        return result

