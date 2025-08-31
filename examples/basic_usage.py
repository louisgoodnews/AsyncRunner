"""
Basic usage examples for AsyncRunner.

This script demonstrates how to use the AsyncRunner class to run asynchronous
coroutines synchronously, including different loop management strategies.
"""

import asyncio
import time
from typing import List

# Import AsyncRunner from the package
from AsyncRunner import AsyncRunner


async def fetch_data(delay: float, data: str) -> str:
    """Simulate an async operation that fetches data after a delay."""
    print(f"Starting to fetch '{data}' (will take {delay} seconds)...")
    await asyncio.sleep(delay)
    print(f"Fetched '{data}'!")
    return f"{data.upper()}_PROCESSED"


def run_basic_example() -> None:
    """Demonstrate basic usage of AsyncRunner."""
    print("\n=== Basic Usage ===")

    # Run a simple coroutine
    result = AsyncRunner.run_sync(fetch_data(1.5, "basic data"))
    print(f"Result: {result}")


def run_multiple_sequential() -> None:
    """Run multiple coroutines sequentially using AsyncRunner."""
    print("\n=== Multiple Sequential Calls ===")

    start_time = time.time()

    # These will run sequentially
    result1 = AsyncRunner.run_sync(fetch_data(1.0, "first"))
    result2 = AsyncRunner.run_sync(fetch_data(1.0, "second"))

    total_time = time.time() - start_time
    print(f"Results: {result1}, {result2}")
    print(f"Total time taken: {total_time:.2f} seconds")


def run_with_temporary_loop() -> None:
    """Demonstrate using a temporary loop instead of the global loop."""
    print("\n=== Using Temporary Loop ===")

    # This will use a new temporary event loop
    result = AsyncRunner.run_sync(
        fetch_data(0.5, "temporary loop data"), global_loop=False
    )
    print(f"Result from temporary loop: {result}")


def run_with_sync_fallback() -> None:
    """Show how to handle both sync and async functions."""
    print("\n=== Sync Function Fallback ===")

    def sync_function() -> str:
        return "This is a sync function"

    # This would normally raise NotACoroutineError
    result = AsyncRunner.run_sync(sync_function(), run_sync_if_not_coro=True)
    print(f"Result from sync function: {result}")


def run_nested_async() -> None:
    """Demonstrate nested async operations."""
    print("\n=== Nested Async Operations ===")

    async def process_items(items: List[str]) -> List[str]:
        """Process a list of items asynchronously."""
        return await asyncio.gather(*(fetch_data(0.5, item) for item in items))

    items = [f"item_{i}" for i in range(1, 4)]
    results = AsyncRunner.run_sync(process_items(items))
    print(f"Processed items: {results}")


def main() -> None:
    """Run all examples."""
    print("AsyncRunner Examples")
    print("===================")

    run_basic_example()
    run_multiple_sequential()
    run_with_temporary_loop()
    run_with_sync_fallback()
    run_nested_async()

    print("\nAll examples completed!")


if __name__ == "__main__":
    main()
