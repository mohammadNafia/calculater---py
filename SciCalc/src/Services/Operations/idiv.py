"""Integer division operation - divides and truncates to whole number."""
import math
from src.Models.operation import IOperation


class IDiv(IOperation):
    """Integer division operation - divides and truncates to whole number.
    
    Example: idiv 7 2 → 3 (not 3.5, truncates decimal part)
    Different from regular division which returns 3.5
    """
    
    @property
    def name(self) -> str:
        return "idiv"
    
    @property
    def help(self) -> str:
        return "idiv a b - Integer division (discards remainder)"
    
    def evaluate(self, *args: float) -> float:
        """Implement integer division.
        
        Returns:
            Integer division result (truncated toward zero)
            
        Raises:
            ValueError: If not exactly 2 arguments provided
            ZeroDivisionError: If divisor is zero
        """
        if len(args) != 2:
            raise ValueError("Integer division requires exactly 2 arguments")
        
        if args[1] == 0:
            raise ZeroDivisionError("Integer division by zero is not allowed")
        
        return math.trunc(args[0] / args[1])

