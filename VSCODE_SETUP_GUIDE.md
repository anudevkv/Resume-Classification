# 🚀 VS Code Setup Guide - Resume Classification App

## ✅ Quick Start (5 Minutes)

### **Step 1: Open Project in VS Code**
1. Open VS Code
2. Click `File` → `Open Folder`
3. Navigate to: `C:\Users\ASUS\OneDrive\Documents\RESUMEAPP\RESUMEAPP\Resume classification`
4. Click `Select Folder`

### **Step 2: Install Python Extension (If not installed)**
1. Click Extensions icon (or press `Ctrl+Shift+X`)
2. Search for "Python"
3. Install "Python" by Microsoft
4. Restart VS Code if prompted

### **Step 3: Run the Application**

#### **Method 1: Using Run & Debug** ⭐ (RECOMMENDED)
1. Press `F5` OR click Run & Debug icon on left sidebar
2. Select **"Flask: Run App"** from dropdown
3. Click the green ▶ play button
4. Wait for: `Running on http://127.0.0.1:5000`
5. Open browser to http://localhost:5000

#### **Method 2: Using Terminal**
1. Press `` Ctrl + ` `` to open terminal
2. Type: `python app.py`
3. Press `Enter`
4. Open browser to http://localhost:5000

#### **Method 3: Using Tasks**
1. Press `Ctrl+Shift+P`
2. Type: "Run Task"
3. Select: "Run Flask App"
4. Browser opens automatically!

---

## 🎯 **All Run Methods**

### **1. Press F5** (Fastest)
- Opens Run & Debug panel
- Select "Flask: Run App"
- Starts server instantly

### **2. Run Menu**
- Click `Run` → `Start Debugging`
- Or `Run` → `Run Without Debugging` (Ctrl+F5)

### **3. Right-Click**
- Right-click on `app.py` in explorer
- Select "Run Python File in Terminal"

### **4. Terminal Command**
- `` Ctrl + ` `` to open terminal
- Type: `python app.py`
- Press Enter

---

## 🔧 **VS Code Configuration**

All configuration files are already set up:

### **`.vscode/launch.json`** - Debug Configurations
```json
3 Configurations Available:
1. Flask: Run App - Simple run
2. Flask: Run with Debugger - Advanced debugging
3. Python: Current File - Run any Python file
```

### **`.vscode/settings.json`** - Workspace Settings
```json
✅ Auto-save enabled (1 second delay)
✅ Python path configured
✅ Jinja/HTML syntax highlighting
✅ Hidden __pycache__ folders
```

### **`.vscode/tasks.json`** - Quick Tasks
```json
Available Tasks:
• Run Flask App
• Install Requirements
• Initialize Database
• Open in Browser
```

---

## 📋 **Keyboard Shortcuts**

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

---

## 🎨 **VS Code Features for This Project**

### **1. IntelliSense (Auto-completion)**
- Type `@app.route` → Auto-completes Flask routes
- Type `db.` → Shows database methods
- Type `current_user.` → Shows user properties

### **2. Debugging**
- Set breakpoints by clicking line numbers
- Press `F5` to start debugging
- Step through code with `F10`, `F11`
- View variables in Debug panel

### **3. Git Integration**
- View changes in Source Control panel (Ctrl+Shift+G)
- Stage, commit, push directly from VS Code
- View file history

### **4. HTML Template Editing**
- Jinja syntax highlighting enabled
- Emmet shortcuts work
- Auto-close tags

### **5. Terminal**
- Integrated terminal at bottom
- Run multiple terminals
- PowerShell, CMD, Git Bash support

---

## 🚦 **Running the App - Detailed Steps**

### **Complete Workflow:**

1. **Open VS Code**
   - Launch Visual Studio Code
   - Open project folder

2. **Check Python Interpreter**
   - Bottom left: Should show Python version
   - If not, click and select Python interpreter

3. **Install Dependencies** (First time only)
   - Press `Ctrl+Shift+P`
   - Type: "Run Task"
   - Select: "Install Requirements"
   - Wait for completion

4. **Initialize Database** (First time only)
   - Press `Ctrl+Shift+P`
   - Type: "Run Task"
   - Select: "Initialize Database"
   - Creates `resume_app.db`

5. **Run Application**
   - Press `F5`
   - Select: "Flask: Run App"
   - Wait for: "Running on http://127.0.0.1:5000"

6. **Open in Browser**
   - Press `Ctrl+Shift+P`
   - Type: "Run Task"
   - Select: "Open in Browser"
   - Or manually go to http://localhost:5000

7. **Stop Server**
   - Press `Shift+F5`
   - Or click red square in debug toolbar
   - Or close terminal

---

## 🐛 **Debugging Tips**

### **Set Breakpoints:**
1. Click on line number (red dot appears)
2. Run with `F5`
3. Code pauses at breakpoint
4. Inspect variables in left panel

### **Debug Console:**
- View output at bottom
- See Flask logs
- Error messages appear here

### **Watch Variables:**
- Add variables to Watch panel
- Monitor values as code runs
- Right-click → "Add to Watch"

### **Call Stack:**
- See function call hierarchy
- Navigate through execution
- Understand code flow

---

## 📁 **Project Structure in VS Code**

```
Resume classification/
├── .vscode/                    ← VS Code settings
│   ├── launch.json            ← Run configurations
│   ├── settings.json          ← Workspace settings
│   └── tasks.json             ← Quick tasks
├── app.py                     ← Main application
├── models.py                  ← Database models
├── config.py                  ← Configuration
├── init_db.py                 ← Database setup
├── requirements.txt           ← Dependencies
├── resume_app.db              ← SQLite database
├── templates/                 ← HTML templates
├── static/                    ← CSS, JS, images
└── VSCODE_SETUP_GUIDE.md     ← This file
```

---

## 🎯 **Quick Commands**

### **Terminal Commands:**
```bash
# Run app
python app.py

# Install packages
pip install -r requirements.txt

# Initialize database
python init_db.py

# Check Python version
python --version

# List installed packages
pip list

# Open app in browser (Windows)
start http://localhost:5000
```

### **VS Code Commands (Ctrl+Shift+P):**
```
Python: Select Interpreter
Python: Create Terminal
Python: Run Python File
Tasks: Run Task
View: Toggle Terminal
Git: Clone
```

---

## 🔍 **Useful VS Code Extensions**

### **Already Needed:**
- ✅ Python (Microsoft)

### **Recommended:**
- Python Indent
- Jinja (wholroyd)
- HTML CSS Support
- Auto Close Tag
- Auto Rename Tag
- Path Intellisense
- GitLens
- Better Comments

### **Install Extension:**
1. `Ctrl+Shift+X` to open Extensions
2. Search for extension name
3. Click "Install"

---

## 🎨 **Color Theme Setup**

### **Change Theme:**
1. `Ctrl+K` then `Ctrl+T`
2. Select theme
3. Popular: Dark+, Monokai, One Dark Pro

---

## 📝 **Tips & Tricks**

### **1. Multiple Terminals**
- Click `+` in terminal panel
- Run server in one, commands in another

### **2. Split Editor**
- `Ctrl+\` to split
- View HTML and Python side-by-side

### **3. Quick Open File**
- `Ctrl+P` → Type filename
- Instant file switching

### **4. Search Across Files**
- `Ctrl+Shift+F`
- Find text in entire project

### **5. Rename Symbol**
- Right-click variable → "Rename Symbol"
- Changes all occurrences

### **6. Go to Definition**
- `F12` on function name
- Jump to definition

### **7. Peek Definition**
- `Alt+F12`
- View definition inline

### **8. Find All References**
- `Shift+F12`
- See where used

---

## ⚙️ **Environment Setup**

### **Verify Python Installation:**
```bash
python --version
# Should show: Python 3.10.x or higher
```

### **Verify pip:**
```bash
pip --version
```

### **Virtual Environment (Optional):**
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

---

## 🔄 **Restart Server**

### **When to Restart:**
- After editing `app.py`
- After changing models
- After installing packages
- If server hangs

### **How to Restart:**
1. Press `Shift+F5` to stop
2. Press `F5` to start again
3. Or click restart button in debug toolbar

---

## 🌐 **Access Your App**

After running, open browser to:
- **Home**: http://localhost:5000/
- **Login**: http://localhost:5000/login
- **Prediction**: http://localhost:5000/prediction
- **Bulk Upload**: http://localhost:5000/bulk-upload
- **History**: http://localhost:5000/history
- **Profile**: http://localhost:5000/profile
- **Analytics**: http://localhost:5000/analytics
- **Admin**: http://localhost:5000/admin/dashboard

---

## 🆘 **Troubleshooting**

### **Problem: Python not found**
**Solution:**
1. Install Python from python.org
2. Add to PATH during installation
3. Restart VS Code

### **Problem: No module named 'flask'**
**Solution:**
```bash
pip install -r requirements.txt
```

### **Problem: Port 5000 already in use**
**Solution:**
```bash
# Find process
netstat -ano | findstr :5000

# Stop all Python processes
Stop-Process -Name python -Force
```

### **Problem: Database errors**
**Solution:**
```bash
# Delete old database
del resume_app.db

# Reinitialize
python init_db.py
```

### **Problem: Can't see changes**
**Solution:**
- Hard refresh: `Ctrl+Shift+R`
- Clear browser cache
- Restart Flask server

---

## 🎓 **Learning Resources**

### **Flask:**
- Official Docs: https://flask.palletsprojects.com/
- Tutorial: https://flask.palletsprojects.com/tutorial/

### **VS Code:**
- Python in VS Code: https://code.visualstudio.com/docs/python
- Tips & Tricks: https://code.visualstudio.com/docs/getstarted/tips-and-tricks

### **SQLAlchemy:**
- Docs: https://docs.sqlalchemy.org/
- Flask-SQLAlchemy: https://flask-sqlalchemy.palletsprojects.com/

---

## ✅ **Success Checklist**

- [ ] VS Code installed and opened
- [ ] Python extension installed
- [ ] Project folder opened
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (`python init_db.py`)
- [ ] App running (`F5` or `python app.py`)
- [ ] Browser opened to http://localhost:5000
- [ ] Can login (admin/admin123)
- [ ] Can upload and analyze resume

---

## 🎉 **You're All Set!**

Your Resume Classification app is now configured to run perfectly in VS Code!

**To Start Working:**
1. Press `F5`
2. Open http://localhost:5000
3. Login with: admin / admin123
4. Start analyzing resumes!

**Happy Coding! 🚀**






















