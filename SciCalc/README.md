## Project Structure

```
SciCalc/
├── main.py                          # Entry point
├── requirements.txt                 # Python dependencies (none required)
├── src/
│   ├── models/                      # Data models and interfaces
│   │   ├── __init__.py
│   │   ├── angle_mode.py           # AngleMode enum
│   │   ├── operation.py            # IOperation interface
│   │   └── trigonometric.py        # ITrigonometric interface
│   └── services/                    # Business logic
│       ├── __init__.py
│       ├── calculator.py           # Main calculator REPL
│       ├── operation_factory.py   # Factory for operations
│       └── operations/             # Individual operation classes
│           ├── __init__.py
│           ├── add.py
│           ├── sub.py
│           ├── mul.py
│           ├── div.py
│           ├── sqrt.py
│           ├── pow.py
│           ├── log10.py
│           ├── ln.py
│           ├── mod.py
│           ├── idiv.py
│           ├── fact.py
│           ├── sin.py
│           ├── cos.py
│           └── tan.py
└── data/                            # Example data files
    ├── examples.txt
    └── test-cases.txt
```
