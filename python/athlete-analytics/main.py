import os
import sys

# Allow running without installing the package
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))

from athlete_analytics.cli import main


if __name__ == "__main__":
    main()
