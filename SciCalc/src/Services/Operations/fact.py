"""Factorial operation - multiplies all positive integers up to n."""
from src.Models.operation import IOperation


class Fact(IOperation):
    """Factorial operation - multiplies all positive integers up to n.
    
    Example: fact 5 → 5! = 5 × 4 × 3 × 2 × 1 = 120
    Used in combinatorics, probability, and series calculations.
    """
    
    @property
    def name(self) -> str:
        return "fact"
    
    @property
    def help(self) -> str:
        return "fact n - Calculates factorial (n!) for non-negative integers"
    
    def evaluate(self, *args: float) -> float:
        """Implement factorial with validation.
        
        Returns:
            Factorial of the argument (n!)
            
        Raises:
            ValueError: If not exactly 1 argument, if argument is negative,
                       or if argument is not a whole number
        """
        if len(args) != 1:
            raise ValueError("Factorial requires exactly 1 argument")
        
        n = args[0]
        
        if n < 0:
            raise ValueError("Factorial is only defined for non-negative integers")
        
        # Check if n is a whole number (no decimal part)
        if n != int(n):
            raise ValueError("Factorial requires a whole number (integer)")
        
        n_int = int(n)
        
        # Special case: 0! = 1 (by definition in math)
        if n_int == 0:
            return 1.0
        
        # Calculate factorial
        result = 1
        for i in range(1, n_int + 1):
            result *= i
        
        return float(result)

