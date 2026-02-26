import sys
import os

# Add src to python path so imports inside src work correctly
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from main import main

if __name__ == "__main__":
    main()
