# AsyncRunner

AsyncRunner is a Python utility that provides a clean and intuitive way to run asynchronous coroutines synchronously. It handles event loop management, including global and temporary loops, making it easier to work with async code in synchronous contexts.

## Features

- **Synchronous Execution**: Run async coroutines from synchronous code
- **Flexible Loop Management**: Choose between global or temporary event loops
- **Thread-Safe**: Handles nested event loops safely
- **Automatic Loop Management**: Creates and manages event loops automatically
- **Type Hints**: Fully typed for better IDE support and code clarity
- **Error Handling**: Clear exceptions for common mistakes

## Installation

```bash
git clone https://github.com/louisgoodnews/AsyncRunner.git
cd AsyncRunner
python -m pip install -e .
```

## Quick Start

```python
from AsyncRunner import AsyncRunner
import asyncio

# Basic usage
result = AsyncRunner.run_sync(asyncio.sleep(1, "Hello, AsyncRunner!"))
print(result)  # Output: Hello, AsyncRunner!

# With a coroutine function
async def greet(name):
    await asyncio.sleep(1)
    return f"Hello, {name}!"

# Run the coroutine
message = AsyncRunner.run_sync(greet("World"))
print(message)  # Output: Hello, World!
```

## Documentation

### AsyncRunner Class

The main `AsyncRunner` class provides the following methods:

#### `run_sync(coro_or_func, *, global_loop=True, run_sync_if_not_coro=False)`
Run a coroutine or coroutine function synchronously.

- `coro_or_func`: Coroutine or coroutine function to execute
- `global_loop`: If `True`, uses a global event loop. If `False`, creates a temporary loop.
- `run_sync_if_not_coro`: If `True`, runs non-coroutine callables synchronously.

#### `set_temp_loop_mode(persistent)`
Configure temporary loop behavior.

- `persistent`: If `True`, the temporary loop will be reused.

## Examples

### Using Global Loop

```python
# Uses the global event loop
result = AsyncRunner.run_sync(my_async_function())
```

### Using Temporary Loop

```python
# Creates a new temporary event loop
result = AsyncRunner.run_sync(my_async_function(), global_loop=False)
```

### Running Synchronous Functions

```python
# Run a synchronous function
result = AsyncRunner.run_sync(lambda: "This runs synchronously", run_sync_if_not_coro=True)
```

## Error Handling

```python
try:
    result = AsyncRunner.run_sync(not_a_coroutine)
except AsyncRunner.NotACoroutineError as e:
    print(f"Error: {e}")
```

## Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details.

## Code of Conduct

This project adheres to the Contributor Covenant [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Louis Goodnews - [GitHub](https://github.com/louisgoodnews) | [Email](mailto:louisgoodnews95@gmail.com)