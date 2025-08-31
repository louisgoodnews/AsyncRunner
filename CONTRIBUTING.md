# Contributing to AsyncRunner

Thank you for considering contributing to AsyncRunner! We appreciate your interest in making this project better.

## Getting Started

1. **Fork** the repository on GitHub
2. **Clone** your fork locally
   ```bash
   git clone https://github.com/your-username/AsyncRunner.git
   cd AsyncRunner
   ```
3. Set up a **virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install development dependencies
   ```bash
   pip install -e .[dev]
   ```

## Development Workflow

1. Create a new branch for your feature or bugfix
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/issue-number-description
   ```

2. Make your changes following the project's coding standards

3. Run tests to ensure everything works
   ```bash
   pytest tests/
   ```

4. Run linters and type checking
   ```bash
   make lint
   make typecheck
   ```

5. Update documentation if needed
   - Update docstrings for new or modified functions/classes
   - Update README.md if there are changes to usage or features

6. Commit your changes with a clear and descriptive message
   ```bash
   git commit -m "Add feature: brief description of changes"
   ```

7. Push your changes to your fork
   ```bash
   git push origin your-branch-name
   ```

8. Open a **Pull Request** against the main branch
   - Provide a clear title and description
   - Reference any related issues
   - Include any relevant screenshots or test results

## Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide
- Use type hints for all function signatures and variables
- Keep lines under 88 characters (Black's default)
- Use absolute imports
- Write docstrings for all public modules, functions, and classes

## Testing

- Write tests for new features and bug fixes
- Ensure all tests pass before submitting a PR
- Use descriptive test function names (e.g., `test_async_runner_with_global_loop`)
- Keep tests focused and independent

## Documentation

- Update README.md for significant changes
- Add docstrings for all public APIs
- Include examples in docstrings where helpful
- Document any breaking changes

## Reporting Issues

When creating an issue, please include:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Python version and OS
- Any relevant error messages or logs

## Code Review Process

1. A maintainer will review your PR
2. You may receive feedback or be asked to make changes
3. Once approved, your PR will be merged
4. Thank you for your contribution!

## Questions?

Feel free to reach out to [Louis Goodnews](mailto:louisgoodnews95@gmail.com) with any questions.