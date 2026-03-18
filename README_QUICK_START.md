# 🚀 Resume Classification App - Quick Start

## ⚡ Run in VS Code (30 Seconds)

### **Option 1: Press F5** (Easiest!)
1. Open VS Code
2. Press `F5`
3. Select "Flask: Run App"
4. Done! Go to http://localhost:5000

### **Option 2: Terminal**
1. Press `` Ctrl + ` ``
2. Type: `python app.py`
3. Press Enter
4. Go to http://localhost:5000

---

## 📋 **First Time Setup**

### **1. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **2. Initialize Database**
```bash
python init_db.py
```

### **3. Run App**
```bash
python app.py
```

---

## 🔐 **Login Credentials**

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Test User:**
- Username: `testuser`
- Password: `test123`

---

## 🌐 **Quick Links**

Once running, visit:
- 🏠 Home: http://localhost:5000
- 📄 Upload Resume: http://localhost:5000/prediction
- 📤 Bulk Upload: http://localhost:5000/bulk-upload
- 📜 History: http://localhost:5000/history
- 👤 Profile: http://localhost:5000/profile
- 📊 Analytics: http://localhost:5000/analytics

---

## 🎯 **Features**

✅ Single Resume Analysis
✅ Bulk PDF Upload (ZIP files)
✅ ATS Score Calculation
✅ Skills Extraction
✅ Job Category Prediction
✅ User History Tracking
✅ Profile Statistics
✅ Admin Dashboard
✅ Database Integration

---

## 🛠️ **Tech Stack**

- **Backend:** Flask, Python
- **ML:** Scikit-learn, TF-IDF
- **Database:** SQLite, SQLAlchemy
- **Frontend:** Bootstrap, JavaScript
- **PDF Processing:** PyMuPDF

---

## 📁 **Project Structure**

```
Resume classification/
├── app.py              ← Main Flask app
├── models.py           ← Database models
├── config.py           ← Configuration
├── templates/          ← HTML templates
├── static/             ← CSS, JS, images
└── resume_app.db       ← SQLite database
```

---

## 🆘 **Troubleshooting**

**Port 5000 in use?**
```bash
Stop-Process -Name python -Force
```

**Missing packages?**
```bash
pip install -r requirements.txt
```

**Database errors?**
```bash
python init_db.py
```

---

## 📚 **Full Documentation**

See `VSCODE_SETUP_GUIDE.md` for detailed instructions.

---

**Happy Coding! 🎉**






















