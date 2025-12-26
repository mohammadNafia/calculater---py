"""Tangent trigonometric function."""
import math
from src.Models.trigonometric import ITrigonometric
from src.Models.angle_mode import AngleMode


class Tan(ITrigonometric):
    """Tangent trigonometric function.
    
    Returns the ratio of opposite to adjacent sides (or sin/cos).
    Example: tan 45° → 1
    """
    
    @property
    def name(self) -> str:
        return "tan"
    
    @property
    def help(self) -> str:
        return "tan x - Calculates tangent of x (respects current angle mode)"
    
    def evaluate(self, *args: float) -> float:
        """Standard Evaluate throws exception - trigonometric operations must use angle mode."""
        raise NotImplementedError("Trigonometric functions require angle mode. Use evaluate_with_mode.")
    
    def evaluate_with_mode(self, args: list[float], mode: AngleMode) -> float:
        """Implement tangent with angle conversion.
        
        Args:
            args: List containing the angle value
            mode: Whether to interpret angle as degrees or radians
            
        Returns:
            Tangent of the angle
            
        Raises:
            ValueError: If not exactly 1 argument provided
        """
        if len(args) != 1:
            raise ValueError("Tangent requires exactly 1 argument")
        
        angle = args[0]
        
        # Convert degrees to radians if needed
        if mode == AngleMode.DEGREES:
            angle = angle * math.pi / 180.0
        
        return math.tan(angle)

