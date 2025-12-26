import sys
from pathlib import Path

project_root = Path(__file__).parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.Services.calculator import Calculator


def main():
    print("=== Scientific Calculator ===")
    print("A console-based calculator with basic and advanced operations")
    print()
    
    calculator = Calculator()
    calculator.run()


if __name__ == "__main__":
    main()
