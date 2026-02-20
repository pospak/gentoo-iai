import sys
import os


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from interface.main import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nEnd by user interupt.")