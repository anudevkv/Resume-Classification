# 🚀 VS Code Quick Start Guide

## ⚡ Quick Setup (5 Minutes)

### 1. Open Project in VS Code
```bash
# Option 1: Double-click the workspace file
Resume-Classification.code-workspace

# Option 2: Open folder in VS Code
code "C:\Users\ASUS\OneDrive\Documents\RESUMEAPP\RESUMEAPP\Resume classification"

# Option 3: Use setup script (Windows)
setup_vscode.bat

# Option 4: Use setup script (Linux/Mac)
chmod +x setup_vscode.sh
./setup_vscode.sh
```

### 2. Install Python Extension
1. Press `Ctrl+Shift+X` to open Extensions
2. Search for "Python"
3. Click "Install" on "Python" by Microsoft
4. Restart VS Code if prompted

### 3. Install Recommended Extensions
VS Code will prompt you to install recommended extensions, or:
1. Press `Ctrl+Shift+X`
2. Click "Show Recommended Extensions"
3. Click "Install All"

### 4. Run the Application
- **Press `F5`** - Fastest way to run!
- Select "Flask: Run App" from dropdown
- Wait for: `Running on http://127.0.0.1:5000`
- Open browser: http://localhost:5000

---

## 🎯 All Run Methods

### Method 1: Press F5 (Recommended)
- Press `F5` key
- Select "Flask: Run App"
- Server starts automatically

### Method 2: Run Menu
- Click `Run` → `Start Debugging`
- Or `Run` → `Run Without Debugging` (Ctrl+F5)

### Method 3: Tasks
- Press `Ctrl+Shift+P`
- Type: "Run Task"
- Select: "Run Flask App"

### Method 4: Terminal
- Press `` Ctrl + ` `` to open terminal
- Type: `python app.py`
- Press Enter

### Method 5: Right-Click
- Right-click on `app.py` in explorer
- Select "Run Python File in Terminal"

---

## 📁 Project Structure

```
Resume classification/
├── .vscode/                    ← VS Code configuration
│   ├── launch.json            ← Debug configurations
│   ├── settings.json          ← Workspace settings
│   ├── tasks.json             ← Quick tasks
│   ├── extensions.json        ← Recommended extensions
│   └── README.md              ← VS Code setup guide
├── app.py                     ← Main Flask application
├── models.py                  ← Database models
├── config.py                  ← Configuration
├── init_db.py                 ← Database initialization
├── requirements.txt           ← Python dependencies
├── pyrightconfig.json         ← Python type checking config
├── Resume-Classification.code-workspace  ← VS Code workspace
├── setup_vscode.bat           ← Windows setup script
├── setup_vscode.sh            ← Linux/Mac setup script
├── .gitignore                 ← Git ignore file
├── templates/                 ← HTML templates
└── static/                    ← CSS, JS, images
```

---

## 🛠️ Available Tasks

Press `Ctrl+Shift+P` → "Run Task" → Select task:

| Task | Description |
|------|-------------|
| **Run Flask App** | Start Flask development server |
| **Install Requirements** | Install all Python dependencies |
| **Initialize Database** | Create database tables |
| **Open in Browser** | Open http://localhost:5000 |
| **Check Python Version** | Verify Python installation |
| **List Installed Packages** | Show installed packages |

---

## 🐛 Debugging

### Set Breakpoints
1. Click on line number (red dot appears)
2. Press `F5` to start debugging
3. Code pauses at breakpoint
4. Inspect variables in Debug panel

### Debug Console
- View output at bottom
- See Flask logs
- Error messages appear here

### Watch Variables
- Add variables to Watch panel
- Monitor values as code runs
- Right-click → "Add to Watch"

### Step Through Code
- `F10` - Step over
- `F11` - Step into
- `Shift+F11` - Step out
- `F5` - Continue

---

## ⌨️ Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Run App | `F5` |
| Run Without Debugging | `Ctrl+F5` |
| Stop Running | `Shift+F5` |
| Open Terminal | `` Ctrl + ` `` |
| Command Palette | `Ctrl+Shift+P` |
| Save File | `Ctrl+S` |
| Save All | `Ctrl+K S` |
| Find | `Ctrl+F` |
| Replace | `Ctrl+H` |
| Go to Line | `Ctrl+G` |
| Toggle Comment | `Ctrl+/` |
| Format Document | `Shift+Alt+F` |
| Split Editor | `Ctrl+\` |
| Quick Open File | `Ctrl+P` |
| Search in Files | `Ctrl+Shift+F` |
| Go to Definition | `F12` |
| Peek Definition | `Alt+F12` |
| Find All References | `Shift+F12` |

---

## 🔧 Configuration Files

### `.vscode/launch.json`
Debug configurations for running Flask app

### `.vscode/settings.json`
Workspace settings:
- Python interpreter path
- Auto-formatting on save
- File associations
- Editor settings

### `.vscode/tasks.json`
Quick tasks for common operations

### `.vscode/extensions.json`
Recommended VS Code extensions

### `pyrightconfig.json`
Python type checking configuration

---

## 🎨 Recommended Extensions

### Required
- ✅ **Python** (Microsoft) - Python language support
- ✅ **Pylance** (Microsoft) - Fast Python language server

### Recommended
- **Jinja** (wholroyd) - Jinja template support
- **Auto Close Tag** - Auto-close HTML tags
- **Auto Rename Tag** - Auto-rename paired HTML tags
- **Path Intellisense** - Autocomplete file paths
- **GitLens** - Git supercharged
- **Better Comments** - Better comment highlighting
- **HTML CSS Support** - CSS support in HTML
- **Flake8** - Python linting
- **Autopep8** - Python formatting

---

## 🚦 First Time Setup

### 1. Install Python
- Download from https://www.python.org/
- Version 3.10 or higher
- Add to PATH during installation

### 2. Install VS Code
- Download from https://code.visualstudio.com/
- Install Python extension

### 3. Run Setup Script
```bash
# Windows
setup_vscode.bat

# Linux/Mac
chmod +x setup_vscode.sh
./setup_vscode.sh
```

### 4. Or Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Initialize database
python init_db.py
```

### 5. Run Application
- Press `F5`
- Select "Flask: Run App"
- Open http://localhost:5000

---

## 🌐 Access Your App

After running, open browser to:
- **Home**: http://localhost:5000/
- **Login**: http://localhost:5000/login
- **Prediction**: http://localhost:5000/prediction
- **Bulk Upload**: http://localhost:5000/bulk-upload
- **History**: http://localhost:5000/history
- **Profile**: http://localhost:5000/profile
- **Analytics**: http://localhost:5000/analytics
- **Admin**: http://localhost:5000/admin/dashboard

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

---

## 🆘 Troubleshooting

### Python not found
1. Install Python from python.org
2. Add to PATH during installation
3. Restart VS Code
4. Press `Ctrl+Shift+P` → "Python: Select Interpreter"

### No module named 'flask'
```bash
pip install -r requirements.txt
```

### Port 5000 already in use
```bash
# Windows - Find process
netstat -ano | findstr :5000

# Kill process
taskkill /PID <process_id> /F

# Or change port in app.py
app.run(debug=True, port=5001)
```

### Database errors
```bash
# Delete old database
del resume_app.db  # Windows
rm resume_app.db   # Linux/Mac

# Reinitialize
python init_db.py
```

### Can't see changes
- Hard refresh: `Ctrl+Shift+R`
- Clear browser cache
- Restart Flask server

### Virtual environment not activating
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Or select interpreter in VS Code
Ctrl+Shift+P → "Python: Select Interpreter" → Select venv
```

---

## 📝 Tips & Tricks

### 1. Multiple Terminals
- Click `+` in terminal panel
- Run server in one, commands in another

### 2. Split Editor
- `Ctrl+\` to split
- View HTML and Python side-by-side

### 3. Quick Open File
- `Ctrl+P` → Type filename
- Instant file switching

### 4. Search Across Files
- `Ctrl+Shift+F`
- Find text in entire project

### 5. Rename Symbol
- Right-click variable → "Rename Symbol"
- Changes all occurrences

### 6. Go to Definition
- `F12` on function name
- Jump to definition

### 7. Peek Definition
- `Alt+F12`
- View definition inline

### 8. Find All References
- `Shift+F12`
- See where used

---

## ✅ Success Checklist

- [ ] VS Code installed and opened
- [ ] Python extension installed
- [ ] Project folder opened
- [ ] Recommended extensions installed
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (`python init_db.py`)
- [ ] App running (`F5` or `python app.py`)
- [ ] Browser opened to http://localhost:5000
- [ ] Can login (admin/admin123)
- [ ] Can upload and analyze resume

---

## 🎉 You're All Set!

Your Resume Classification app is now fully configured for VS Code!

**To Start Working:**
1. Press `F5`
2. Open http://localhost:5000
3. Login with: admin / admin123
4. Start analyzing resumes!

**Happy Coding! 🚀**

---

## 📚 Additional Resources

### Flask
- Official Docs: https://flask.palletsprojects.com/
- Tutorial: https://flask.palletsprojects.com/tutorial/

### VS Code
- Python in VS Code: https://code.visualstudio.com/docs/python
- Tips & Tricks: https://code.visualstudio.com/docs/getstarted/tips-and-tricks

### SQLAlchemy
- Docs: https://docs.sqlalchemy.org/
- Flask-SQLAlchemy: https://flask-sqlalchemy.palletsprojects.com/

---

For more detailed information, see `VSCODE_SETUP_GUIDE.md`


















