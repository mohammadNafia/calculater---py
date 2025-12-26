"""Cosine trigonometric function."""
import math
from src.Models.trigonometric import ITrigonometric
from src.Models.angle_mode import AngleMode


class Cos(ITrigonometric):
    """Cosine trigonometric function.
    
    Returns the ratio of adjacent side to hypotenuse in a right triangle.
    Example: cos 60° → 0.5
    """
    
    @property
    def name(self) -> str:
        return "cos"
    
    @property
    def help(self) -> str:
        return "cos x - Calculates cosine of x (respects current angle mode)"
    
    def evaluate(self, *args: float) -> float:
        """Standard Evaluate throws exception - trigonometric operations must use angle mode."""
        raise NotImplementedError("Trigonometric functions require angle mode. Use evaluate_with_mode.")
    
    def evaluate_with_mode(self, args: list[float], mode: AngleMode) -> float:
        """Implement cosine with angle conversion.
        
        Args:
            args: List containing the angle value
            mode: Whether to interpret angle as degrees or radians
            
        Returns:
            Cosine of the angle
            
        Raises:
            ValueError: If not exactly 1 argument provided
        """
        if len(args) != 1:
            raise ValueError("Cosine requires exactly 1 argument")
        
        angle = args[0]
        
        # Convert degrees to radians if needed
        if mode == AngleMode.DEGREES:
            angle = angle * math.pi / 180.0
        
        return math.cos(angle)

