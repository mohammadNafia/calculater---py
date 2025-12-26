"""Sine trigonometric function."""
import math
from src.Models.trigonometric import ITrigonometric
from src.Models.angle_mode import AngleMode


class Sin(ITrigonometric):
    """Sine trigonometric function.
    
    Returns the ratio of opposite side to hypotenuse in a right triangle.
    Example: sin 30° → 0.5
    """
    
    @property
    def name(self) -> str:
        return "sin"
    
    @property
    def help(self) -> str:
        return "sin x - Calculates sine of x (respects current angle mode)"
    
    def evaluate(self, *args: float) -> float:
        """Standard Evaluate throws exception - trigonometric operations must use angle mode."""
        raise NotImplementedError("Trigonometric functions require angle mode. Use evaluate_with_mode.")
    
    def evaluate_with_mode(self, args: list[float], mode: AngleMode) -> float:
        """Implement sine with angle conversion.
        
        Args:
            args: List containing the angle value
            mode: Whether to interpret angle as degrees or radians
            
        Returns:
            Sine of the angle
            
        Raises:
            ValueError: If not exactly 1 argument provided
        """
        if len(args) != 1:
            raise ValueError("Sine requires exactly 1 argument")
        
        angle = args[0]
        
        # Convert degrees to radians if needed
        if mode == AngleMode.DEGREES:
            angle = angle * math.pi / 180.0
        
        return math.sin(angle)

