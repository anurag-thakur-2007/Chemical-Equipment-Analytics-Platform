# Contributing to Task Manager App

Thank you for your interest in contributing to the Task Manager App! This document provides guidelines and instructions for contributing.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for everyone.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected behavior**
- **Actual behavior**
- **Screenshots** if applicable
- **Environment details** (OS, Node version, browser)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List any similar features** in other applications

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test your changes thoroughly
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

#### Pull Request Guidelines

- Follow the existing code style
- Write clear commit messages
- Update documentation if needed
- Add tests for new features
- Ensure all tests pass
- Keep pull requests focused on a single feature/fix

## Development Setup

1. Clone your fork
```bash
git clone https://github.com/your-username/task-manager-app.git
cd task-manager-app
```

2. Install dependencies
```bash
npm install
cd client && npm install
```

3. Set up environment variables
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the development servers
```bash
# Terminal 1 - Backend
npm run dev

# Terminal 2 - Frontend
cd client && npm run dev
```

## Code Style

- Use meaningful variable and function names
- Add comments for complex logic
- Follow existing code formatting
- Use ES6+ features where appropriate
- Keep functions small and focused

## Testing

Before submitting a pull request:

1. Test all modified features
2. Test on different browsers if UI changes
3. Verify API endpoints work correctly
4. Check for console errors

## Documentation

- Update README.md if adding new features
- Add JSDoc comments for new functions
- Update API documentation for new endpoints

## Questions?

Feel free to open an issue with the `question` label if you need help or clarification.

Thank you for contributing! 🎉
