"""Extended interface for trigonometric operations that need angle mode."""
from abc import abstractmethod
from .operation import IOperation
from .angle_mode import AngleMode


class ITrigonometric(IOperation):
    """Extended interface for trigonometric operations that need angle mode.
    
    Inherits from IOperation and adds angle-aware evaluation.
    This demonstrates INTERFACE INHERITANCE.
    """
    
    @abstractmethod
    def evaluate_with_mode(self, args: list[float], mode: AngleMode) -> float:
        """Evaluates the trigonometric function with angle mode consideration.
        
        Args:
            args: The angle value(s)
            mode: Whether to interpret angles as degrees or radians
            
        Returns:
            The result of the trigonometric calculation
        """
        pass

