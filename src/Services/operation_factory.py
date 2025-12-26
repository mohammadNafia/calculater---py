"""Factory class that creates and registers all calculator operations."""
from typing import Dict
from src.Models.operation import IOperation
from src.Services.Operations.add import Add
from src.Services.Operations.sub import Sub
from src.Services.Operations.mul import Mul
from src.Services.Operations.div import Div
from src.Services.Operations.sqrt import Sqrt
from src.Services.Operations.pow import Pow
from src.Services.Operations.log10 import Log10
from src.Services.Operations.ln import Ln
from src.Services.Operations.mod import Mod
from src.Services.Operations.idiv import IDiv
from src.Services.Operations.fact import Fact
from src.Services.Operations.sin import Sin
from src.Services.Operations.cos import Cos
from src.Services.Operations.tan import Tan


class OperationFactory:
    """Factory class that creates and registers all calculator operations.
    
    This is the FACTORY PATTERN - centralizes object creation.
    
    Benefits:
    - Single place to add new operations
    - Easy to see all available operations
    - Separates operation creation from usage
    """
    
    @staticmethod
    def create_all() -> Dict[str, IOperation]:
        """Creates and returns a dictionary of all available operations.
        
        The key is the command name, the value is the operation object.
        
        Returns:
            Dictionary mapping command names to operation instances
        """
        return {
            # Basic arithmetic operations
            "add": Add(),
            "sub": Sub(),
            "mul": Mul(),
            "div": Div(),
            
            # Advanced mathematical operations
            "sqrt": Sqrt(),
            "pow": Pow(),
            "log10": Log10(),
            "ln": Ln(),
            "mod": Mod(),
            "idiv": IDiv(),
            "fact": Fact(),
            
            # Trigonometric operations
            "sin": Sin(),
            "cos": Cos(),
            "tan": Tan(),
        }
