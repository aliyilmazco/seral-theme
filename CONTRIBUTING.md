# Contributing to Seral Theme

Thank you for your interest in contributing to Seral Theme! This document provides guidelines and information for contributors.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/<your-username>/seral-theme.git`
3. Create a new branch for your feature: `git checkout -b feature-name`
4. Make your changes
5. Test your changes
6. Commit your changes: `git commit -am 'Add some feature'`
7. Push to the branch: `git push origin feature-name`
8. Submit a pull request

## Development Setup

1. Install VS Code
2. Install the extension development dependencies:
   ```bash
   npm install
   ```
3. Open the project in VS Code
4. Press `F5` to open a new Extension Development Host window
5. In the new window, select your theme from the Command Palette (`Ctrl+Shift+P` > "Preferences: Color Theme")

## Theme Structure

- `themes/seral-dark-color-theme.json` - Dark theme configuration
- `themes/seral-light-color-theme.json` - Light theme configuration
- `package.json` - Extension manifest

## Testing Your Changes

1. Make changes to the theme files
2. Reload the Extension Development Host window (`Ctrl+R` or `Cmd+R`)
3. Test with different file types and syntax highlighting
4. Ensure both dark and light themes work correctly

## Color Guidelines

- Use colors that provide good contrast for accessibility
- Maintain consistency between dark and light themes
- Test with various file types (JavaScript, Python, HTML, CSS, etc.)
- Ensure colors work well together and don't strain the eyes

## Translations

The English `README.md` is the reference. Translations are in `docs/i18n/README.<language>.md` and are not part of the packaged extension. When you change the README, update the translations you can, and name the others in your pull request.

## Submitting Changes

1. Ensure your changes don't break existing functionality
2. Write clear, descriptive commit messages
3. Include screenshots in your pull request if you're changing visual elements

## Code of Conduct

Please be respectful and constructive in all interactions. We want to maintain a welcoming environment for all contributors.

## Questions?

Feel free to open an issue if you have questions or need help with development.
