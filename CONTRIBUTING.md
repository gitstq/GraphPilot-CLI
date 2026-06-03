# Contributing to GraphPilot-CLI

Thank you for your interest in contributing to GraphPilot-CLI! 🦞

## Development Setup

1. Clone the repository:
```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
```

2. Install in development mode:
```bash
pip install -e .
```

3. Run tests:
```bash
python -m pytest tests/
```

## Code Style

- Follow PEP 8 conventions
- Use type hints for all function signatures
- Add docstrings to all public functions and classes
- Keep functions focused and under 50 lines when possible

## Commit Messages

Follow the Angular commit convention:
- `feat: add new feature`
- `fix: fix a bug`
- `docs: update documentation`
- `refactor: code refactoring`
- `test: add/update tests`
- `chore: maintenance tasks`

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make your changes and add tests
4. Ensure all tests pass (`python -m pytest tests/`)
5. Commit with conventional message
6. Push and create a Pull Request

## Reporting Issues

When reporting issues, please include:
- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages (if any)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
