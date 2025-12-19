"""
Entry point for the Todo Evolution Phase I application.
This file serves as the main entry point as required by FR-001.
The actual implementation is in src/main.py which gets called from here.
"""

import sys
from src.main import main


if __name__ == "__main__":
    # Redirect to the CLI implementation in src/main.py
    sys.exit(main())
