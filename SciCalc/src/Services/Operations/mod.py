"""Modulo operation - calculates remainder after division."""
from src.Models.operation import IOperation


class Mod(IOperation):
    """Modulo operation - calculates remainder after division.
    
    Example: mod 7 3 → 1 (because 7 ÷ 3 = 2 remainder 1)
    """
    
    @property
    def name(self) -> str:
        return "mod"
    
    @property
    def help(self) -> str:
        return "mod a b - Calculates remainder when a is divided by b (a % b)"
    
    def evaluate(self, *args: float) -> float:
        """Implement modulo operation.
        
        Returns:
            Remainder when first argument is divided by second argument
            
        Raises:
            ValueError: If not exactly 2 arguments provided
        """
        if len(args) != 2:
            raise ValueError("Modulo operation requires exactly 2 arguments")
        
        return args[0] % args[1]

