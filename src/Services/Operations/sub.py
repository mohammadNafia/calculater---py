"""Subtraction operation - subtracts numbers sequentially."""
from src.Models.operation import IOperation


class Sub(IOperation):
    """Subtraction operation - subtracts numbers sequentially.
    
    Example: sub 10 3 2 → 5 (10 - 3 - 2)
    """
    
    @property
    def name(self) -> str:
        return "sub"
    
    @property
    def help(self) -> str:
        return "sub x y [z ...] - Subtracts numbers from first"
    
    def evaluate(self, *args: float) -> float:
        """Implement subtraction.
        
        Returns:
            Result of subtracting all subsequent numbers from the first,
            or 0 if no arguments, or the number itself if only one argument
        """
        if not args:
            return 0.0
        if len(args) == 1:
            return args[0]
        result = args[0]
        for num in args[1:]:
            result -= num
        return result

