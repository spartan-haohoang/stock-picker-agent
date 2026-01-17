"""Main entry point for running the Stock Picker agent from command line."""

import warnings
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

from stock_picker_agent.crew import StockPicker

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Load environment variables
load_dotenv(override=True)


def run(sector: str = None, memory_dir: str = "./memory", output_dir: str = "./output"):
    """
    Run the stock picker crew.

    Args:
        sector: The sector to search for trending companies (default: Technology)
        memory_dir: Directory for storing memory files
        output_dir: Directory for storing output files
    """
    if sector is None:
        sector = os.getenv("DEFAULT_SECTOR", "Technology")

    inputs = {
        "sector": sector,
        "current_date": str(datetime.now()),
    }

    # Create and run the crew
    stock_picker = StockPicker(memory_dir=memory_dir, output_dir=output_dir)
    result = stock_picker.crew().kickoff(inputs=inputs)

    # Print the result
    print("\n\n=== FINAL DECISION ===\n\n")
    print(result.raw)

    return result


if __name__ == "__main__":
    import sys

    sector = sys.argv[1] if len(sys.argv) > 1 else None
    run(sector=sector)