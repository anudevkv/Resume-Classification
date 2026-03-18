# VS Code Configuration

This folder contains VS Code workspace settings for the Resume Classification App.

## Files

- **`launch.json`** - Debug configurations for running and debugging the Flask app
- **`settings.json`** - Workspace-specific settings (Python, formatting, file associations)
- **`tasks.json`** - Common tasks (run app, install packages, initialize database)
- **`extensions.json`** - Recommended VS Code extensions for this project

## Quick Start

1. **Install Python Extension**
   - Open VS Code
   - Press `Ctrl+Shift+X` to open Extensions
   - Search for "Python" and install

2. **Install Recommended Extensions**
   - VS Code will prompt you to install recommended extensions
   - Or manually install from `.vscode/extensions.json`

3. **Run the App**
   - Press `F5` to start debugging
   - Or use `Ctrl+Shift+P` → "Run Task" → "Run Flask App"

## Debug Configurations

### Flask: Run App
- Simple run configuration
- Runs `app.py` directly
- Best for quick testing

### Flask: Run with Debugger
- Full debugging support
- Flask-specific debugging
- Breakpoints and variable inspection

### Python: Current File
- Run any Python file
- Useful for running scripts

### Python: Initialize Database
- Runs database initialization
- Creates tables and default admin user

## Tasks

Available tasks (Ctrl+Shift+P → "Run Task"):
- **Run Flask App** - Start the Flask development server
- **Install Requirements** - Install all Python dependencies
- **Initialize Database** - Create database tables
- **Open in Browser** - Open http://localhost:5000
- **Check Python Version** - Verify Python installation
- **List Installed Packages** - Show installed packages

## Settings

### Python
- Auto-formatting on save
- Linting enabled (Flake8)
- Type checking (basic)
- IntelliSense enabled

### Editor
- Format on save
- Tab size: 4 spaces
- Word wrap enabled
- Bracket pair colorization

### Files
- Auto-save after 1 second
- Exclude `__pycache__` and `.pyc` files
- Hide virtual environment files

## Extensions

### Required
- **Python** - Python language support
- **Pylance** - Fast Python language server

### Recommended
- **Jinja** - Jinja template support
- **Auto Close Tag** - Auto-close HTML tags
- **Auto Rename Tag** - Auto-rename paired HTML tags
- **Path Intellisense** - Autocomplete file paths
- **GitLens** - Git supercharged
- **Better Comments** - Better comment highlighting

## Troubleshooting

### Python interpreter not found
1. Press `Ctrl+Shift+P`
2. Type "Python: Select Interpreter"
3. Select your Python installation

### Extensions not installing
1. Check VS Code version (needs 1.60+)
2. Restart VS Code
3. Manually install from Extensions marketplace

### Debugging not working
1. Check Python extension is installed
2. Verify Python interpreter is selected
3. Check `launch.json` configuration
4. Restart VS Code

## More Information

See `VSCODE_SETUP_GUIDE.md` in the project root for detailed setup instructions.


















