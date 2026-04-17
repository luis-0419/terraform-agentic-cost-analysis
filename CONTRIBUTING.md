# Contributing Guide

Thank you for your interest in contributing to Terraform Agentic Cost Analysis!

## Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
   cd terraform-agentic-cost-analysis
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate  # Windows
   ```

3. **Install development dependencies**
   ```bash
   pip install -r requirements-dev.txt
   pip install -e .
   ```

## Making Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow PEP 8 style guide
   - Add docstrings to new functions
   - Add type hints where possible

3. **Run tests**
   ```bash
   pytest tests/
   pytest --cov=terraform_analyzer tests/
   ```

4. **Format code**
   ```bash
   black terraform_analyzer/
   flake8 terraform_analyzer/
   ```

## Submitting Changes

1. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description of changes"
   ```

2. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

3. **Create a Pull Request**
   - Describe your changes clearly
   - Reference any related issues
   - Include before/after examples if applicable

## Code Style

- Use type hints for function arguments and returns
- Write docstrings in Google style
- Keep functions small and focused
- Add comments for complex logic
- Use meaningful variable names

Example:
```python
def analyze_resource(resource: Dict[str, Any]) -> float:
    """
    Analyze a single resource and return estimated cost.

    Args:
        resource: Dictionary containing resource configuration

    Returns:
        Estimated monthly cost in USD
    """
    # Implementation
    cost = resource.get('hourly_rate', 0) * 730
    return cost
```

## Areas for Contribution

### High Priority
- [ ] Improve cost estimation accuracy
- [ ] Add more validation rules
- [ ] Enhance error messages
- [ ] Performance optimization

### Medium Priority
- [ ] Add more examples
- [ ] Improve documentation
- [ ] Refactor existing code
- [ ] Add new cloud providers

### Low Priority
- [ ] UI/UX improvements
- [ ] Additional test coverage
- [ ] Code formatting
- [ ] Comment improvements

## Bug Reports

When reporting bugs, please include:
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (Python version, OS, etc.)
- Error messages and logs

## Feature Requests

When suggesting features:
- Explain the use case
- Describe the desired behavior
- Provide examples
- Suggest implementation approach if possible

## Questions?

- Check existing issues and discussions
- Review the documentation
- Open a new discussion

Thank you for contributing! 🙏
