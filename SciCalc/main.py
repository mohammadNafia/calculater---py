"""Entry point for the Scientific Calculator application."""
import sys
from pathlib import Path

# Add project root to Python path (must be before any src imports)
project_root = Path(__file__).parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.Services.calculator import Calculator


def main():
    """Entry point for the Scientific Calculator application.
    
    This function initializes and starts the calculator.
    """
    print("=== Scientific Calculator ===")
    print("A console-based calculator with basic and advanced operations")
    print()
    
    # Start the calculator - all logic is in the Calculator class
    calculator = Calculator()
    calculator.run()


if __name__ == "__main__":
    main()

