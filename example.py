# Example Python file to test the theme

import os
import sys
from typing import List, Dict, Optional
import asyncio
import json


class DataProcessor:
    """A sample class to demonstrate Python syntax highlighting"""

    def __init__(self, name: str, config: Dict[str, any] = None):
        self.name = name
        self.config = config or {}
        self._data: List[Dict] = []
        self.is_active = False

    @property
    def data_count(self) -> int:
        """Returns the number of data items"""
        return len(self._data)

    def add_data(self, item: Dict[str, any]) -> bool:
        """Add a data item to the processor"""
        try:
            if self._validate_item(item):
                self._data.append(item)
                print(f"Added item: {item}")
                return True
            else:
                raise ValueError("Invalid item format")
        except Exception as e:
            print(f"Error adding item: {e}")
            return False

    def _validate_item(self, item: Dict) -> bool:
        """Private method to validate data items"""
        required_fields = ["id", "name", "value"]
        return all(field in item for field in required_fields)

    async def process_async(self) -> Optional[List[Dict]]:
        """Asynchronously process the data"""
        if not self._data:
            return None

        print("Starting async processing...")
        await asyncio.sleep(1)  # Simulate async work

        processed_data = []
        for item in self._data:
            processed_item = {
                **item,
                "processed": True,
                "timestamp": asyncio.get_event_loop().time(),
            }
            processed_data.append(processed_item)

        return processed_data

    def __str__(self) -> str:
        return f"DataProcessor(name='{self.name}', items={self.data_count})"

    def __repr__(self) -> str:
        return f"DataProcessor(name='{self.name}', config={self.config})"


# Global constants
MAX_ITEMS = 1000
DEFAULT_CONFIG = {"timeout": 30, "max_retries": 3, "debug": True}

# Regular expressions
import re

EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
PHONE_PATTERN = re.compile(r"^\+?1?[- ]?(\d{3})[- ]?(\d{3})[- ]?(\d{4})$")


def main():
    """Main function demonstrating the DataProcessor"""
    processor = DataProcessor("example_processor", DEFAULT_CONFIG)

    # Sample data
    sample_items = [
        {"id": 1, "name": "Item 1", "value": 100.5},
        {"id": 2, "name": "Item 2", "value": 200.75},
        {"id": 3, "name": "Item 3", "value": 300.25},
    ]

    # Add items
    for item in sample_items:
        success = processor.add_data(item)
        if not success:
            print(f"Failed to add item: {item}")

    # Process data asynchronously
    async def run_processing():
        result = await processor.process_async()
        if result:
            print("Processing completed:")
            for item in result:
                print(f"  - {item}")
        else:
            print("No data to process")

    # Run the async function
    asyncio.run(run_processing())

    # String formatting examples
    numbers = [1, 2, 3, 4, 5]
    squared = [x**2 for x in numbers if x % 2 == 0]

    print(f"Original numbers: {numbers}")
    print(f"Squared even numbers: {squared}")

    # Dictionary comprehension
    name_lengths = {name: len(name) for name in ["Alice", "Bob", "Charlie"]}
    print(f"Name lengths: {name_lengths}")


if __name__ == "__main__":
    main()
