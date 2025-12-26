"""Main calculator engine that processes user input and executes operations."""
from typing import Dict
from src.Models.operation import IOperation
from src.Models.trigonometric import ITrigonometric
from src.Models.angle_mode import AngleMode
from src.Services.operation_factory import OperationFactory


class Calculator:
    """Main calculator engine that processes user input and executes operations.
    
    This class demonstrates:
    - ENCAPSULATION: Internal state (_angle_mode) is private
    - COMPOSITION: Uses OperationFactory to manage operations
    - SINGLE RESPONSIBILITY: Only handles user interaction and operation dispatch
    """
    
    def __init__(self):
        """Initialize the calculator with all available operations."""
        # Dictionary holds all available operations - created once using the Factory pattern
        self._ops: Dict[str, IOperation] = OperationFactory.create_all()
        
        # Current angle mode setting (can be changed by user with 'mode' command)
        self._angle_mode = AngleMode.RADIANS
    
    def run(self) -> None:
        """Main calculator loop - reads commands and executes them until user types 'exit'."""
        while True:
            try:
                # Read user input
                line = input("> ").strip()
                
                if not line:
                    continue
                
                # If the user typed a raw expression ending with '=' evaluate it
                # Example: 1+2+3+4*2/1-22=
                if line.rstrip().endswith("="):
                    expr = line.rstrip().rstrip("=").strip()
                    if not expr:
                        print("Error: empty expression")
                        continue
                    try:
                        result = self._evaluate_expression(expr)
                        print(f"{result:.17g}".rstrip('0').rstrip('.'))
                    except Exception as e:
                        print(f"Error: {e}")
                    continue

                # Parse command and arguments
                parts = line.split()
                cmd = parts[0].lower()
                args_str = parts[1:] if len(parts) > 1 else []
                
                # Handle special commands
                if cmd == "exit":
                    print("Goodbye!")
                    break
                elif cmd == "help":
                    self._print_help()
                    continue
                elif cmd == "mode":
                    self._handle_mode_command(args_str)
                    continue
                
                # Look up operation
                if cmd not in self._ops:
                    print(f"Unknown command: '{cmd}'. Type 'help' for available commands.")
                    continue
                
                op = self._ops[cmd]
                
                # Parse arguments
                try:
                    args = [self._parse_number(s) for s in args_str]
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                
                # Execute operation
                try:
                    # Check if it's a trigonometric operation
                    if isinstance(op, ITrigonometric):
                        result = op.evaluate_with_mode(args, self._angle_mode)
                    else:
                        result = op.evaluate(*args)
                    
                    # Print result with invariant formatting (no locale-specific formatting)
                    print(f"{result:.17g}".rstrip('0').rstrip('.'))
                except (ValueError, ZeroDivisionError, ArithmeticError) as e:
                    print(f"Error: {e}")
                except Exception as e:
                    print(f"Unexpected error: {e}")
            
            except EOFError:
                # Handle Ctrl+D / Ctrl+Z
                print("\nGoodbye!")
                break
            except KeyboardInterrupt:
                # Handle Ctrl+C
                print("\nGoodbye!")
                break
    
    def _parse_number(self, s: str) -> float:
        """Parses a string to a float number.
        
        Uses invariant parsing to ensure '.' is always the decimal separator.
        
        Args:
            s: String to parse
            
        Returns:
            Parsed float value
            
        Raises:
            ValueError: If string cannot be parsed as a number
        """
        try:
            return float(s)
        except ValueError:
            raise ValueError(f"Not a number: '{s}'")

    def _evaluate_expression(self, expr: str) -> float:
        """Safely evaluate a mathematical expression string.

        Supported operators: +, -, *, /, %, //, ** and parentheses. Unary + and - are supported.
        Only numeric literals are allowed (no names, calls, attributes).

        Args:
            expr: expression string, e.g. "1+2*3"

        Returns:
            numeric result as float (or int when exact)

        Raises:
            ValueError if the expression contains unsupported constructs or is invalid.
        """
        import ast
        import operator as op

        # Supported binary operators mapping
        BIN_OPS = {
            ast.Add: op.add,
            ast.Sub: op.sub,
            ast.Mult: op.mul,
            ast.Div: op.truediv,
            ast.Mod: op.mod,
            ast.Pow: op.pow,
            ast.FloorDiv: op.floordiv,
        }

        # Supported unary operators
        UNARY_OPS = {
            ast.UAdd: lambda x: x,
            ast.USub: lambda x: -x,
        }

        def _eval(node):
            if isinstance(node, ast.Expression):
                return _eval(node.body)
            if isinstance(node, ast.BinOp):
                left = _eval(node.left)
                right = _eval(node.right)
                op_type = type(node.op)
                if op_type in BIN_OPS:
                    # Protect division by zero
                    if op_type in (ast.Div, ast.FloorDiv) and right == 0:
                        raise ZeroDivisionError("division by zero")
                    return BIN_OPS[op_type](left, right)
                raise ValueError(f"Unsupported binary operator: {op_type.__name__}")
            if isinstance(node, ast.UnaryOp):
                operand = _eval(node.operand)
                op_type = type(node.op)
                if op_type in UNARY_OPS:
                    return UNARY_OPS[op_type](operand)
                raise ValueError(f"Unsupported unary operator: {op_type.__name__}")
            # Numbers are represented as ast.Constant in modern Python ASTs
            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise ValueError(f"Unsupported constant: {node.value}")
            if isinstance(node, ast.Call):
                raise ValueError("Function calls are not allowed in expressions")
            # Disallow names, attributes, comprehensions, etc.
            raise ValueError(f"Unsupported expression element: {type(node).__name__}")

        try:
            parsed = ast.parse(expr, mode="eval")
        except SyntaxError as e:
            raise ValueError(f"Invalid expression: {e}")

        value = _eval(parsed)

        # Normalize ints to int type when exact
        if isinstance(value, float) and value.is_integer():
            return int(value)
        return value
    
    def _handle_mode_command(self, args: list[str]) -> None:
        """Handle the 'mode' command to change angle mode.
        
        Args:
            args: Command arguments (should be 'deg' or 'rad')
        """
        if not args:
            print(f"Current angle mode: {self._angle_mode.value}")
            return
        
        mode_str = args[0].lower()
        if mode_str == "deg" or mode_str == "degrees":
            self._angle_mode = AngleMode.DEGREES
            print("Angle mode set to degrees")
        elif mode_str == "rad" or mode_str == "radians":
            self._angle_mode = AngleMode.RADIANS
            print("Angle mode set to radians")
        else:
            print(f"Invalid mode: '{mode_str}'. Use 'deg' or 'rad'")
    
    def _print_help(self) -> None:
        """Displays all available commands and help information."""
        print("\n=== Available Operations ===")
        
        # Group operations by category for better readability
        basic = ["add", "sub", "mul", "div"]
        trig = ["sin", "cos", "tan"]
        advanced = ["sqrt", "pow", "log10", "ln", "mod", "idiv", "fact"]
        
        print("\nBasic Arithmetic:")
        for name in basic:
            if name in self._ops:
                op = self._ops[name]
                print(f"  {op.name:<10} : {op.help}")
        
        print("\nTrigonometric (respects angle mode):")
        for name in trig:
            if name in self._ops:
                op = self._ops[name]
                print(f"  {op.name:<10} : {op.help}")
        
        print("\nAdvanced Operations:")
        for name in advanced:
            if name in self._ops:
                op = self._ops[name]
                print(f"  {op.name:<10} : {op.help}")
        
        print("\n=== System Commands ===")
        print("  mode       : mode deg|rad (change angle unit)")
        print("  help       : Show this message")
        print("  exit       : Quit calculator")
        
        print("\n=== Examples ===")
        print("  add 2.5 1 -2 24.5125 0.33")
        print("  mode deg")
        print("  sin 30")
        print("  pow 2 8")
        print()

