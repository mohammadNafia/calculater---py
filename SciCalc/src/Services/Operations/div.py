"""Division operation - divides the first number by all subsequent numbers."""
from src.Models.operation import IOperation


class Div(IOperation):
    """Division operation - divides the first number by all subsequent numbers.
    
    Example: div 100 2 5 → 100 / 2 / 5 = 10
    Demonstrates: Error handling for division by zero
    """
    
    @property
    def name(self) -> str:
        return "div"
    
    @property
    def help(self) -> str:
        return "div a b [c ...] - Divides a by b, then by c, etc. (a/b/c/...)"
    
    def evaluate(self, *args: float) -> float:
        """Implement division with validation.
        
        Returns:
            Result of dividing first number by all subsequent numbers
            
        Raises:
            ValueError: If less than 2 arguments provided
            ZeroDivisionError: If any divisor is zero
        """
        if len(args) < 2:
            raise ValueError("Division requires at least 2 arguments")
        
        # Check for division by zero
        for divisor in args[1:]:
            if divisor == 0:
                raise ZeroDivisionError("Division by zero is not allowed")
        
        result = args[0]
        for divisor in args[1:]:
            result /= divisor
        return result

