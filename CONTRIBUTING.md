# Contributing to LangGraph Practice

Thank you for your interest in contributing to this project! 🎉

## Code of Conduct

Be respectful, inclusive, and constructive in all interactions.

## How to Contribute

### 1. Report Bugs
**Before submitting a bug report:**
- Check existing issues to avoid duplicates
- Provide a clear title and description
- Include Python version, OS, and steps to reproduce
- Attach error messages and screenshots if helpful

**Example:**
```
Title: Weather tool fails with non-ASCII location names
Description: When querying weather for "São Paulo", the tool returns an error
Steps: 1. Run app.py 2. Query weather for "São Paulo"
Error: UnicodeEncodeError: ...
```

### 2. Suggest Features
- Clearly describe the feature and its benefits
- Explain the use case with examples
- Check if similar features already exist

### 3. Submit Pull Requests

**Before you start:**
```bash
# Fork the repository
# Clone your fork
git clone https://github.com/yourusername/langgraph-practice.git
cd langgraph-practice

# Create a feature branch
git checkout -b feature/your-feature-name
```

**While developing:**
- Follow the existing code style (PEP 8)
- Add comments for complex logic
- Test your changes locally
- Keep commits atomic and descriptive

**Before submitting:**
```bash
# Update your branch with latest changes
git fetch origin
git rebase origin/main

# Push to your fork
git push origin feature/your-feature-name
```

**In your PR description, include:**
- What problem does this solve?
- How does this change work?
- Any breaking changes?
- Screenshots/examples if relevant

## Code Style Guidelines

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable names
- Add docstrings for functions and classes
- Keep lines under 100 characters
- Use type hints where applicable

Example:
```python
def get_guest_info(guest_name: str) -> dict:
    """
    Retrieve information about a specific guest.
    
    Args:
        guest_name: The full name of the guest
        
    Returns:
        A dictionary containing guest details
    """
    # Implementation
    pass
```

## Review Process

1. **Initial Review**: Project maintainer reviews your PR
2. **Feedback**: Any requested changes will be clearly explained
3. **Approval**: Once approved, your PR will be merged to main

## Questions?

- Comment on relevant issues
- Open a discussion for broader topics
- Reach out to maintainers if stuck

## Recognition

Contributors will be acknowledged in:
- README contributors section
- Release notes
- Project discussions

Thank you for making this project better! 🚀
