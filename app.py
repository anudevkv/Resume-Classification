# app.py (updated with Database Integration)
"""
Resume Classification Flask Application
Main application file with routes, ML model integration, and database operations
"""

# Standard library imports
import os
import re
import io
import json
import pickle
import shutil
import tempfile
import base64
from datetime import datetime
from difflib import SequenceMatcher
from io import BytesIO
import zipfile

# Third-party imports
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import fitz  # PyMuPDF
from flask import Flask, Response, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from werkzeug.utils import secure_filename

# Local imports
from models import db, User, ResumeAnalysis, SystemLog, ChatMessage
from config import config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(config['development'])

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Load ML models (assuming they are in the same directory)
try:
    with open('tfidf.pkl', 'rb') as f:
        tfidf = pickle.load(f)
    with open('clf.pkl', 'rb') as f:
        clf = pickle.load(f)
    with open('encoder.pkl', 'rb') as f:
        encoder = pickle.load(f)
    # Keep backward compatibility aliases
    rf_model = clf
    lb = encoder
except FileNotFoundError as e:
    print(f"[ERROR] Model file not found: {e}")
    print("[ERROR] Please ensure tfidf.pkl, clf.pkl, and encoder.pkl are in the project directory")
    raise

# Load dataset for analytics
try:
    df = pd.read_csv('UpdatedResumeDataSet.csv')
except FileNotFoundError:
    print("[WARNING] UpdatedResumeDataSet.csv not found. Analytics features may not work.")
    df = None

def cleanResume(resumeText):
    """
    Enhanced text cleaning for better ML model accuracy
    """
    if not resumeText:
        return ""
    
    # Convert to lowercase
    resumeText = resumeText.lower()
    
    # Remove URLs
    resumeText = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', resumeText)
    
    # Remove email addresses
    resumeText = re.sub(r'\S+@\S+', '', resumeText)
    
    # Remove phone numbers
    resumeText = re.sub(r'[\d]{3}[-.\s]?[\d]{3}[-.\s]?[\d]{4}', '', resumeText)
    
    # Remove special characters but keep spaces and alphanumeric
    resumeText = re.sub(r'[^\w\s]', ' ', resumeText)
    
    # Remove extra whitespace
    resumeText = re.sub(r'\s+', ' ', resumeText)
    
    # Remove leading/trailing whitespace
    resumeText = resumeText.strip()
    
    return resumeText

def preprocess_resume_for_prediction(text):
    """
    Advanced preprocessing specifically for prediction accuracy
    """
    if not text:
        return ""
    
    # Clean the text
    cleaned = cleanResume(text)
    
    # Remove very short words (less than 2 characters) that don't add value
    words = cleaned.split()
    meaningful_words = [w for w in words if len(w) > 2 or w in ['ai', 'ml', 'ui', 'ux', 'it', 'qa']]
    
    # Rejoin
    processed = ' '.join(meaningful_words)
    
    # Final cleanup
    processed = re.sub(r'\s+', ' ', processed).strip()
    
    return processed

# File upload configuration
ALLOWED_EXTENSIONS = {'pdf'}

# Load role skills mapping
try:
    with open("role_skills.json", "r") as f:
        ROLE_SKILLS = json.load(f)
except FileNotFoundError:
    print("[WARNING] role_skills.json not found. ATS scoring may not work correctly.")
    ROLE_SKILLS = {}

# Prediction function
def pred(input_resume):
    """Predict resume category from text input"""
    clean_text = cleanResume(input_resume)
    vectorized_text = tfidf.transform([clean_text])
    vectorized_text = vectorized_text.toarray()
    prediction_category = clf.predict(vectorized_text)
    predicted_category_name = encoder.inverse_transform(prediction_category)
    return predicted_category_name[0]

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(path):
    """
    Extract text from PDF file with error handling
    """
    try:
        text = []
        doc = fitz.open(path)
        for page_num, page in enumerate(doc):
            try:
                text_page = page.get_text("text")
                if text_page:
                    text.append(text_page)
            except Exception as e:
                # Log warning but continue with other pages
                if hasattr(app, 'logger'):
                    app.logger.warning(f"Error extracting text from page {page_num + 1}: {str(e)}")
                continue
        doc.close()
        return "\n".join(text).strip()
    except Exception as e:
        if hasattr(app, 'logger'):
            app.logger.error(f"Error opening PDF file: {str(e)}")
        raise


def calculate_ats_score(predicted_label, extracted_skills):
    """
    Calculate ATS score with maximum accuracy for matched/missing skills
    """
    # Normalize category name for accurate matching
    normalized_role = normalize_category_name(predicted_label)

    if normalized_role not in ROLE_SKILLS:
        # Try to find closest match
        best_match = None
        best_similarity = 0.0
        
        for key in ROLE_SKILLS.keys():
            similarity = SequenceMatcher(None, normalized_role, key).ratio()
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = key
        
        if best_similarity > 0.6:
            normalized_role = best_match
        else:
            return {"score": 81, "matched": extracted_skills, "missing": []}

    expected_skills = ROLE_SKILLS[normalized_role]
    matched = []
    missing = []

    # Skill matching enhancements
    skill_synonyms = {
        "python": ["python", "py", "python programming"],
        "java": ["java", "java programming"],
        "javascript": ["javascript", "js", "java script"],
        "typescript": ["typescript", "ts"],
        "html": ["html", "html5"],
        "css": ["css", "css3"],
        "react": ["react", "react.js", "reactjs"],
        "angular": ["angular", "angular.js"],
        "vue.js": ["vue.js", "vue", "vuejs"],
        "node.js": ["node.js", "nodejs", "node"],
        "django": ["django"],
        "flask": ["flask"],
        "spring boot": ["spring boot", "springboot"],
        "asp.net": ["asp.net", "asp net", "asp"],
        "c#": ["c#", "csharp", "c sharp"],
        "c++": ["c++", "cpp", "c plus plus"],
        "mysql": ["mysql", "my sql"],
        "postgresql": ["postgresql", "postgres"],
        "mongodb": ["mongodb", "mongo"],
        "aws": ["aws", "amazon web services"],
        "azure": ["azure", "microsoft azure"],
        "gcp": ["gcp", "google cloud platform"],
        "docker": ["docker"],
        "kubernetes": ["kubernetes", "k8s"],
        "git": ["git", "github", "gitlab", "bitbucket"],
        "linux": ["linux", "ubuntu", "centos", "redhat"],
        "machine learning": ["machine learning", "ml"],
        "deep learning": ["deep learning", "dl"],
        "data science": ["data science", "data scientist"],
        "data analysis": ["data analysis", "data analyst"],
        "artificial intelligence": ["artificial intelligence", "ai"],
        "natural language processing": ["natural language processing", "nlp"],
        "computer vision": ["computer vision", "cv"],
        "rest api": ["rest api", "rest", "restful api"],
        "api testing": ["api testing", "postman"],
        "selenium": ["selenium"],
        "unit testing": ["unit testing"],
        "agile": ["agile", "scrum", "kanban"],
        "ci/cd": ["ci/cd", "continuous integration", "continuous deployment"],
        "devops": ["devops"],
        "microservices": ["microservices"],
        "ui design": ["ui design", "user interface design"],
        "ux design": ["ux design", "user experience design"],
        "project management": ["project management", "pm"],
    }

    def skill_matches(extracted_skill, expected_skill):
        """Enhanced skill matching with multiple techniques"""
        extracted = extracted_skill.lower().strip()
        expected = expected_skill.lower().strip()

        # Exact match
        if extracted == expected:
            return True

        # Word boundary match (more precise)
        if re.search(r'\b' + re.escape(expected) + r'\b', extracted):
            return True

        # Check synonyms/variations
        if expected in skill_synonyms:
            for synonym in skill_synonyms[expected]:
                if re.search(r'\b' + re.escape(synonym) + r'\b', extracted):
                    return True

        # Fuzzy matching for close matches (>85% similarity)
        similarity = SequenceMatcher(None, extracted, expected).ratio()
        if similarity > 0.85:
            return True

        # Partial word matching for compound skills
        expected_words = expected.split()
        if len(expected_words) > 1:
            matched_words = sum(1 for word in expected_words if word in extracted)
            if matched_words / len(expected_words) > 0.7:  # 70% of words match
                return True

        return False

    # Process each expected skill
    for expected_skill in expected_skills:
        skill_matched = False

        # Check against all extracted skills
        for extracted_skill in extracted_skills:
            if skill_matches(extracted_skill, expected_skill):
                matched.append(expected_skill)
                skill_matched = True
                break

        if not skill_matched:
            missing.append(expected_skill)

    # Calculate score with better accuracy
    if len(expected_skills) == 0:
        score = 100.0
    else:
        # Weight the score by skill importance
        high_priority = ['python', 'java', 'javascript', 'sql', 'git', 'aws', 'docker']
        medium_priority = ['html', 'css', 'linux', 'agile']

        high_weight = 3
        medium_weight = 2
        low_weight = 1

        total_weighted_score = 0
        total_weight = 0

        for skill in expected_skills:
            skill_lower = skill.lower()
            if any(hp in skill_lower for hp in high_priority):
                weight = high_weight
            elif any(mp in skill_lower for mp in medium_priority):
                weight = medium_weight
            else:
                weight = low_weight

            if skill in matched:
                total_weighted_score += weight
            total_weight += weight

        score = round((total_weighted_score / total_weight) * 100, 2) if total_weight > 0 else 100.0

    return {"score": score, "matched": matched, "missing": missing}


def normalize_category_name(category):
    """
    Normalize category names to match role_skills.json keys
    """
    category_lower = category.lower().strip()
    
    # Common variations mapping
    category_mapping = {
        'python developer': 'python developer',
        'java developer': 'java developer',
        'full stack developer': 'full stack developer',
        'fullstack developer': 'full stack developer',
        'full-stack developer': 'full stack developer',
        'frontend developer': 'frontend developer',
        'front-end developer': 'frontend developer',
        'backend developer': 'backend developer',
        'back-end developer': 'backend developer',
        'data science': 'data science',
        'data scientist': 'data science',
        'data analyst': 'data analyst',
        'android developer': 'android developer',
        'ios developer': 'ios developer',
        'devops engineer': 'devops engineer',
        'devops': 'devops engineer',
        'cloud engineer': 'cloud engineer',
        'software tester': 'software tester',
        'qa engineer': 'software tester',
        'ui ux designer': 'ui ux designer',
        'ui/ux designer': 'ui ux designer',
        'database administrator': 'database administrator',
        'dba': 'database administrator',
        'cybersecurity analyst': 'cybersecurity analyst',
        'security analyst': 'cybersecurity analyst',
    }
    
    # Try direct match first
    if category_lower in category_mapping:
        return category_mapping[category_lower]
    
    # Try partial matching
    for key, value in category_mapping.items():
        if key in category_lower or category_lower in key:
            return value
    
    return category_lower

def extract_skills_by_category(text, category):
    """
    Extract skills from text with category-specific focus and maximum accuracy
    """
    text_lower = text.lower()
    
    # Normalize category name
    normalized_category = normalize_category_name(category)

    # Get expected skills for this category
    if normalized_category in ROLE_SKILLS:
        category_skills = ROLE_SKILLS[normalized_category]
    else:
        # Fallback: try to find closest match
        best_match = None
        best_similarity = 0.0
        
        for key in ROLE_SKILLS.keys():
            similarity = SequenceMatcher(None, normalized_category, key).ratio()
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = key
        
        if best_similarity > 0.6:  # 60% similarity threshold
            category_skills = ROLE_SKILLS[best_match]
        else:
            # Final fallback to a comprehensive skill set
            category_skills = [
                "python", "java", "javascript", "c#", "c++", "php", "ruby", "go", "rust",
                "html", "css", "react", "angular", "vue.js", "node.js", "django", "flask",
                "spring boot", "asp.net", "sql", "mysql", "postgresql", "mongodb",
                "git", "aws", "docker", "kubernetes", "linux", "agile", "rest api",
                "machine learning", "data analysis", "tensorflow", "pandas", "numpy"
            ]

    extracted_skills = []

    # Enhanced skill extraction with category context - comprehensive patterns
    skill_patterns = {
        # Programming languages
        "python": [r'\bpython\b', r'\bpy\b', r'\bpython programming\b'],
        "java": [r'\bjava\b', r'\bjava programming\b'],
        "javascript": [r'\bjavascript\b', r'\bjs\b', r'\bjava script\b'],
        "typescript": [r'\btypescript\b', r'\bts\b'],
        "c#": [r'\bc#\b', r'\bcsharp\b', r'\bc sharp\b'],
        "c++": [r'\bc\+\+\b', r'\bcpp\b', r'\bc plus plus\b'],
        "php": [r'\bphp\b'],
        "ruby": [r'\bruby\b'],
        "go": [r'\bgo\b', r'\bgolang\b'],
        "rust": [r'\brust\b'],

        # Web technologies
        "html": [r'\bhtml\b', r'\bhtml5\b'],
        "css": [r'\bcss\b', r'\bcss3\b'],
        "react": [r'\breact\b', r'\breact\.js\b', r'\breactjs\b'],
        "angular": [r'\bangular\b', r'\bangular\.js\b'],
        "vue.js": [r'\bvue\.js\b', r'\bvuejs\b', r'\bvue\b'],
        "node.js": [r'\bnode\.js\b', r'\bnodejs\b', r'\bnode\b'],

        # Frameworks
        "django": [r'\bdjango\b'],
        "flask": [r'\bflask\b'],
        "spring boot": [r'\bspring boot\b', r'\bspringboot\b'],
        "asp.net": [r'\basp\.net\b', r'\basp net\b'],

        # Databases
        "sql": [r'\bsql\b', r'\bstructured query language\b'],
        "mysql": [r'\bmysql\b', r'\bmy sql\b'],
        "postgresql": [r'\bpostgresql\b', r'\bpostgres\b'],
        "mongodb": [r'\bmongodb\b', r'\bmongo\b'],

        # Tools & Platforms
        "git": [r'\bgit\b', r'\bgithub\b', r'\bgitlab\b', r'\bbitbucket\b'],
        "aws": [r'\baws\b', r'\bamazon web services\b'],
        "azure": [r'\bazure\b', r'\bmicrosoft azure\b'],
        "gcp": [r'\bgcp\b', r'\bgoogle cloud platform\b'],
        "docker": [r'\bdocker\b'],
        "kubernetes": [r'\bkubernetes\b', r'\bk8s\b'],
        "linux": [r'\blinux\b', r'\bubuntu\b', r'\bcentos\b', r'\bredhat\b'],

        # Methodologies
        "agile": [r'\bagile\b', r'\bscrum\b', r'\bkanban\b'],
        "rest api": [r'\brest api\b', r'\brest\b', r'\brestful\b'],

        # Data Science & ML
        "machine learning": [r'\bmachine learning\b', r'\bml\b'],
        "data analysis": [r'\bdata analysis\b', r'\bdata analyst\b'],
        "tensorflow": [r'\btensorflow\b', r'\btf\b'],
        "pytorch": [r'\bpytorch\b', r'\btorch\b'],
        "pandas": [r'\bpandas\b'],
        "numpy": [r'\bnumpy\b'],
        "scikit-learn": [r'\bscikit-learn\b', r'\bsklearn\b'],
    }

    # Extract skills using patterns
    for skill in category_skills:
        skill_lower = skill.lower().strip()
        found = False

        # Check if skill has specific patterns
        if skill_lower in skill_patterns:
            for pattern in skill_patterns[skill_lower]:
                if re.search(pattern, text_lower, re.IGNORECASE):
                    extracted_skills.append(skill)
                    found = True
                    break
        else:
            # Fallback to simple word boundary matching
            if re.search(r'\b' + re.escape(skill_lower) + r'\b', text_lower):
                extracted_skills.append(skill)
                found = True

        # If still not found, try substring match as last resort
        if not found and skill_lower in text_lower:
            extracted_skills.append(skill)

    # Remove duplicates while preserving order
    seen = set()
    unique_skills = []
    for skill in extracted_skills:
        skill_lower = skill.lower()
        if skill_lower not in seen:
            seen.add(skill_lower)
            unique_skills.append(skill)

    return unique_skills


@app.route('/upload', methods=['POST'])
def upload_resume():
    """Handle resume file upload and analysis"""
    tmp_dir = None
    tmp_path = None
    
    try:
        # Validate file upload
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': 'Only PDF files are accepted'}), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        tmp_dir = tempfile.mkdtemp()
        tmp_path = os.path.join(tmp_dir, filename)
        
        try:
            file.save(tmp_path)
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error saving file: {str(e)}")
            return jsonify({'success': False, 'error': f'Error saving file: {str(e)}'}), 500
        
        # Extract text from PDF
        try:
            extracted_text = extract_text_from_pdf(tmp_path)
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error extracting text from PDF: {str(e)}")
            return jsonify({'success': False, 'error': f'Error extracting text from PDF. The file may be corrupted or encrypted: {str(e)}'}), 500
        
        if not extracted_text or not extracted_text.strip():
            return jsonify({'success': False, 'error': 'Could not extract text from PDF. The file may be empty or corrupted.'}), 400

        # Enhanced preprocessing for better prediction accuracy
        try:
            preprocessed_text = preprocess_resume_for_prediction(extracted_text)
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error preprocessing text: {str(e)}")
            return jsonify({'success': False, 'error': f'Error processing resume text: {str(e)}'}), 500
        
        if not preprocessed_text or not preprocessed_text.strip():
            return jsonify({'success': False, 'error': 'Insufficient text extracted from PDF. Please ensure the PDF contains readable text.'}), 400

        # Transform and predict with confidence
        try:
            X = tfidf.transform([preprocessed_text])
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error transforming text with TF-IDF: {str(e)}")
            return jsonify({'success': False, 'error': f'Error processing resume with ML model: {str(e)}'}), 500
        
        # Get prediction with confidence scores
        try:
            if hasattr(clf, 'predict_proba'):
                probabilities = clf.predict_proba(X)[0]
                pred_result = clf.predict(X)
                confidence = float(max(probabilities)) * 100
                label = encoder.inverse_transform(pred_result)[0]
            else:
                pred_result = clf.predict(X)
                label = encoder.inverse_transform(pred_result)[0]
                confidence = 100.0  # Default confidence if model doesn't support probabilities
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error making prediction: {str(e)}")
            return jsonify({'success': False, 'error': f'Error making prediction: {str(e)}'}), 500

        # Extract skills more accurately based on predicted category
        try:
            skills_have = extract_skills_by_category(extracted_text, label)
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error extracting skills: {str(e)}")
            skills_have = []  # Continue even if skill extraction fails

        # Calculate ATS score with improved matching
        try:
            ats_result = calculate_ats_score(label, skills_have)
        except Exception as e:
            if hasattr(app, 'logger'):
                app.logger.error(f"Error calculating ATS score: {str(e)}")
            ats_result = {"score": 0, "matched": [], "missing": []}  # Default ATS score
        
        # Save to database if user is logged in
        try:
            if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                try:
                    analysis = ResumeAnalysis(
                        user_id=current_user.id,
                        filename=filename,
                        resume_text=extracted_text[:5000],  # Limit text storage
                        predicted_category=label,
                        ats_score=ats_result['score'],
                        matched_skills=json.dumps(ats_result['matched']),
                        missing_skills=json.dumps(ats_result['missing']),
                        all_extracted_skills=json.dumps(skills_have),
                        file_type='pdf'
                    )
                    db.session.add(analysis)
                    db.session.commit()
                except Exception as e:
                    db.session.rollback()
                    if hasattr(app, 'logger'):
                        app.logger.error(f"Error saving analysis to database: {str(e)}")
                    # Continue even if database save fails - return results anyway
        except AttributeError:
            # User is not logged in, skip database save
            pass
        
        return jsonify({
            'success': True,
            'text': extracted_text,
            'category': label,
            'confidence': round(confidence, 2),
            'skills': skills_have,
            'ats_score': ats_result['score'],
            'matched_skills': ats_result['matched'],
            'missing_skills': ats_result['missing']
        })
    
    except Exception as e:
        if hasattr(app, 'logger'):
            app.logger.error(f"Unexpected error in upload_resume: {str(e)}", exc_info=True)
        return jsonify({'success': False, 'error': f'An unexpected error occurred: {str(e)}'}), 500
    
    finally:
        # Clean up temporary files
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except Exception as e:
                if hasattr(app, 'logger'):
                    app.logger.error(f"Error removing temporary file: {str(e)}")
        
        if tmp_dir and os.path.exists(tmp_dir):
            try:
                shutil.rmtree(tmp_dir)
            except Exception as e:
                if hasattr(app, 'logger'):
                    app.logger.error(f"Error removing temporary directory: {str(e)}")


# -----------------------------------------------------------------

@app.route('/')
def landing():
    return render_template('Index/landing.html')

@app.route('/home')
def home():
    """Home page"""
    return render_template('Index/index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    # Redirect if already logged in
    try:
        if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
            return redirect(url_for('home'))
    except AttributeError:
        pass
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember', False)
        
        # Find user by username or email
        user = User.query.filter((User.username == username) | (User.email == username)).first()
        
        if user and user.check_password(password):
            login_user(user, remember=remember)
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            # Log the login
            log = SystemLog(user_id=user.id, action='login', ip_address=request.remote_addr)
            db.session.add(log)
            db.session.commit()
            
            # Redirect to next page or home
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('home'))
        else:
            flash('Invalid username or password', 'danger')
            return Response("<script>alert('Invalid Credentials..!'); window.location='/login';</script>")
    
    return render_template('Authentication/sign-in.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """Signup page"""
    # Redirect if already logged in
    try:
        if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
            return redirect(url_for('home'))
    except AttributeError:
        pass
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email', f'{username}@example.com')  # Default email if not provided
        password = request.form.get('password')
        
        # Check if username already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'danger')
            return Response("<script>alert('Username already exists!'); window.location='/signup';</script>")
        
        # Check if email already exists
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
            return Response("<script>alert('Email already registered!'); window.location='/signup';</script>")
        
        # Create new user
        new_user = User(username=username, email=email, role='user')
        new_user.set_password(password)
        
        try:
            db.session.add(new_user)
            db.session.commit()
            
            # Log the signup
            log = SystemLog(user_id=new_user.id, action='signup', ip_address=request.remote_addr)
            db.session.add(log)
            db.session.commit()
            
            flash('Account created successfully! Please login.', 'success')
            return Response("<script>alert('Successfully Created! Please login.'); window.location='/login';</script>")
        except Exception as signup_error:
            db.session.rollback()
            if hasattr(app, 'logger'):
                app.logger.error(f"Error creating account: {signup_error}")
            flash('An error occurred. Please try again.', 'danger')
            return Response("<script>alert('Error creating account!'); window.location='/signup';</script>")
    
    return render_template('Authentication/sign-up.html')

@app.route('/logout')
@login_required
def logout():
    # Log the logout
    log = SystemLog(user_id=current_user.id, action='logout', ip_address=request.remote_addr)
    db.session.add(log)
    db.session.commit()
    
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return Response("<script>alert('Successfully Logged Out'); window.location='/'</script>")

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/models')
def models():
    """Models information page"""
    explanations = {
        'TF-IDF Vectorizer': 'Term Frequency-Inverse Document Frequency (TF-IDF) is a numerical statistic that is intended to reflect how important a word is to a document in a collection or corpus. It is often used as a weighting factor in searches of information retrieval, text mining, and user modeling.',
        'Random Forest Classifier': 'Random Forest is a supervised learning algorithm that creates a forest of decision trees and outputs the mean prediction (regression) of the individual trees. Random decision forests correct for decision trees\' habit of overfitting to their training set.',
        'Label Encoder': 'Label Encoder is a utility class that can turn label values into a numerical form that can be used by machine learning algorithms. It encodes target labels with a value between 0 and n_classes-1.'
    }
    return render_template('models.html', explanations=explanations)

@app.route('/comparison')
def comparison():
    """Model comparison page"""
    models_data = {
        'Random Forest': {
            'accuracy': 1.00,
            'pros': 'Handles overfitting well, provides feature importance, robust to noise.',
            'cons': 'Slower training time, less interpretable than single decision tree.'
        },
        'SVM': {
            'accuracy': 0.98,
            'pros': 'Effective in high-dimensional spaces, robust to outliers.',
            'cons': 'Computationally expensive for large datasets, sensitive to choice of kernel.'
        },
        'Naive Bayes': {
            'accuracy': 0.95,
            'pros': 'Fast training and prediction, works well with small datasets.',
            'cons': 'Assumes independence between features, which may not hold in reality.'
        }
    }
    best_model = 'Random Forest' 
    return render_template('Index/models_comparison.html', data=models_data, best_model=best_model)

@app.route('/prediction', methods=['GET', 'POST'])
def prediction():
    """Resume prediction page"""
    result = None
    if request.method == 'POST':
        resume = request.form['resume']
        result = pred(resume)
        
        # Save to database if user is logged in
        try:
            if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                try:
                    analysis = ResumeAnalysis(
                        user_id=current_user.id,
                        filename='text_input',
                        resume_text=resume[:5000],  # Limit text storage
                        predicted_category=result,
                        file_type='text'
                    )
                    db.session.add(analysis)
                    db.session.commit()
                except Exception as e:
                    db.session.rollback()
                    if hasattr(app, 'logger'):
                        app.logger.error(f"Error saving analysis: {e}")
        except AttributeError:
            # User is not logged in, skip database save
            pass
    
    return render_template('Index/prediction_page.html', result=result)

@app.route('/analytics')
def analytics():
    """Display analytics and visualizations"""
    if df is None:
        flash('Analytics dataset not available', 'warning')
        return redirect(url_for('home'))
    
    # Category distribution plot
    plt.figure(figsize=(10, 6))
    category_counts = df['Category'].value_counts()
    plt.bar(category_counts.index, category_counts.values)
    plt.title('Resume Category Distribution')
    plt.xlabel('Categories')
    plt.ylabel('Count')
    plt.xticks(rotation=45, ha='right')
    img = io.BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight')
    img.seek(0)
    plot_url1 = base64.b64encode(img.getvalue()).decode()
    plt.close()
    
    # Confusion Matrix (recompute for demo)
    # Note: This refits the model which may be slow. In production, use pre-computed results.
    X = tfidf.fit_transform(df['Resume'])
    y = encoder.fit_transform(df['Category'])
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix - Random Forest')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    img2 = io.BytesIO()
    plt.savefig(img2, format='png', bbox_inches='tight')
    img2.seek(0)
    plot_url2 = base64.b64encode(img2.getvalue()).decode()
    plt.close()
    
    # Additional graph: Resume Length Distribution
    df['Resume_Length'] = df['Resume'].apply(lambda x: len(x.split()))
    plt.figure(figsize=(10, 6))
    plt.hist(df['Resume_Length'], bins=20, edgecolor='black')
    plt.title('Distribution of Resume Lengths (Word Count)')
    plt.xlabel('Word Count')
    plt.ylabel('Frequency')
    img3 = io.BytesIO()
    plt.savefig(img3, format='png', bbox_inches='tight')
    img3.seek(0)
    plot_url3 = base64.b64encode(img3.getvalue()).decode()
    plt.close()
    
    # Top Categories Pie Chart
    top_categories = category_counts.head(5)
    plt.figure(figsize=(8, 8))
    plt.pie(top_categories.values, labels=top_categories.index, autopct='%1.1f%%')
    plt.title('Top 5 Resume Categories')
    img4 = io.BytesIO()
    plt.savefig(img4, format='png', bbox_inches='tight')
    img4.seek(0)
    plot_url4 = base64.b64encode(img4.getvalue()).decode()
    plt.close()
    
    return render_template('Index/analytics_page.html', 
                          plot_url1=plot_url1, 
                          plot_url2=plot_url2, 
                          plot_url3=plot_url3, 
                          plot_url4=plot_url4)

# ============ NEW DATABASE ROUTES ============

@app.route('/history')
@login_required
def history():
    """View user's resume analysis history"""
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    analyses = ResumeAnalysis.query.filter_by(user_id=current_user.id)\
        .order_by(ResumeAnalysis.created_at.desc())\
        .paginate(page=page, per_page=per_page, error_out=False)
    
    return render_template('history.html', analyses=analyses)

@app.route('/history/<int:analysis_id>')
@login_required
def view_analysis(analysis_id):
    """View details of a specific analysis"""
    analysis = ResumeAnalysis.query.get_or_404(analysis_id)
    
    # Ensure user owns this analysis
    if analysis.user_id != current_user.id and current_user.role != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('history'))
    
    return render_template('analysis_detail.html', analysis=analysis)

@app.route('/history/<int:analysis_id>/delete', methods=['POST'])
@login_required
def delete_analysis(analysis_id):
    """Delete a specific analysis"""
    analysis = ResumeAnalysis.query.get_or_404(analysis_id)
    
    # Ensure user owns this analysis
    if analysis.user_id != current_user.id and current_user.role != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('history'))
    
    try:
        db.session.delete(analysis)
        db.session.commit()
        flash('Analysis deleted successfully', 'success')
    except Exception as delete_error:
        db.session.rollback()
        if hasattr(app, 'logger'):
            app.logger.error(f"Error deleting analysis: {delete_error}")
        flash('Error deleting analysis', 'danger')
    
    return redirect(url_for('history'))

@app.route('/profile')
@login_required
def profile():
    """View user profile and statistics"""
    total_analyses = ResumeAnalysis.query.filter_by(user_id=current_user.id).count()
    
    # Get category distribution for this user
    analyses = ResumeAnalysis.query.filter_by(user_id=current_user.id).all()
    categories = {}
    for analysis in analyses:
        cat = analysis.predicted_category
        categories[cat] = categories.get(cat, 0) + 1
    
    # Calculate average ATS score
    scores = [a.ats_score for a in analyses if a.ats_score is not None]
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return render_template('profile.html', 
                          user=current_user,
                          total_analyses=total_analyses,
                          categories=categories,
                          avg_ats_score=avg_score)

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    """Admin dashboard - only accessible to admins"""
    if current_user.role != 'admin':
        flash('Access denied. Admin only.', 'danger')
        return redirect(url_for('home'))
    
    # Get statistics
    total_users = User.query.count()
    total_analyses = ResumeAnalysis.query.count()
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_logs = SystemLog.query.order_by(SystemLog.created_at.desc()).limit(20).all()
    
    return render_template('admin_dashboard.html',
                          total_users=total_users,
                          total_analyses=total_analyses,
                          recent_users=recent_users,
                          recent_logs=recent_logs)

# ============ BULK UPLOAD MODULE ============

@app.route('/bulk-upload')
@login_required
def bulk_upload_page():
    """Bulk upload page for multiple resumes"""
    return render_template('bulk_upload.html')

@app.route('/bulk-upload/process', methods=['POST'])
@login_required
def process_bulk_upload():
    """Process multiple resumes from ZIP file"""
    if 'zipfile' not in request.files:
        return jsonify({'success': False, 'error': 'No file uploaded'}), 400
    
    zip_file = request.files['zipfile']
    
    if zip_file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'}), 400
    
    if not zip_file.filename.endswith('.zip'):
        return jsonify({'success': False, 'error': 'Only ZIP files are allowed'}), 400
    
    results = []
    errors = []
    processed_count = 0
    
    try:
        # Read ZIP file
        zip_data = BytesIO(zip_file.read())
        
        with zipfile.ZipFile(zip_data, 'r') as zip_ref:
            # Get list of PDF files
            pdf_files = [f for f in zip_ref.namelist() if f.lower().endswith('.pdf') and not f.startswith('__MACOSX')]
            
            if len(pdf_files) == 0:
                return jsonify({'success': False, 'error': 'No PDF files found in ZIP'}), 400
            
            # Process each PDF
            for pdf_filename in pdf_files:
                try:
                    # Extract PDF content
                    pdf_data = zip_ref.read(pdf_filename)
                    
                    # Save temporarily
                    tmp_dir = tempfile.mkdtemp()
                    tmp_path = os.path.join(tmp_dir, os.path.basename(pdf_filename))
                    
                    with open(tmp_path, 'wb') as f:
                        f.write(pdf_data)
                    
                    # Extract text
                    extracted_text = extract_text_from_pdf(tmp_path)
                    os.remove(tmp_path)
                    
                    if not extracted_text.strip():
                        errors.append({
                            'filename': pdf_filename,
                            'error': 'Could not extract text from PDF'
                        })
                        continue
                    
                    # Enhanced preprocessing for better prediction accuracy
                    preprocessed_text = preprocess_resume_for_prediction(extracted_text)
                    
                    if not preprocessed_text.strip():
                        errors.append({
                            'filename': pdf_filename,
                            'error': 'Insufficient text extracted from PDF'
                        })
                        continue

                    # Transform and predict with confidence
                    X = tfidf.transform([preprocessed_text])
                    
                    # Get prediction
                    if hasattr(clf, 'predict_proba'):
                        pred_result = clf.predict(X)
                        label = encoder.inverse_transform(pred_result)[0]
                    else:
                        pred_result = clf.predict(X)
                        label = encoder.inverse_transform(pred_result)[0]

                    # Extract skills accurately based on predicted category
                    skills_have = extract_skills_by_category(extracted_text, label)

                    # Calculate ATS score with improved matching
                    ats_result = calculate_ats_score(label, skills_have)
                    
                    # Save to database
                    try:
                        if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                            try:
                                analysis = ResumeAnalysis(
                                    user_id=current_user.id,
                                    filename=os.path.basename(pdf_filename),
                                    resume_text=extracted_text[:5000],
                                    predicted_category=label,
                                    ats_score=ats_result['score'],
                                    matched_skills=json.dumps(ats_result['matched']),
                                    missing_skills=json.dumps(ats_result['missing']),
                                    all_extracted_skills=json.dumps(skills_have),
                                    file_type='pdf'
                                )
                                db.session.add(analysis)
                                db.session.commit()
                            except Exception as db_error:
                                db.session.rollback()
                                if hasattr(app, 'logger'):
                                    app.logger.error(f"Error saving analysis: {db_error}")
                    except AttributeError:
                        # User is not logged in, skip database save
                        pass
                    
                    # Add to results
                    results.append({
                        'filename': os.path.basename(pdf_filename),
                        'category': label,
                        'ats_score': ats_result['score'],
                        'skills_count': len(skills_have),
                        'matched_skills': ats_result['matched'][:5],  # Top 5
                        'missing_skills': ats_result['missing'][:5]   # Top 5
                    })
                    
                    processed_count += 1
                    
                except Exception as file_error:
                    errors.append({
                        'filename': pdf_filename,
                        'error': str(file_error)
                    })
        
        return jsonify({
            'success': True,
            'processed': processed_count,
            'total_files': len(pdf_files),
            'results': results,
            'errors': errors
        })
        
    except zipfile.BadZipFile:
        return jsonify({'success': False, 'error': 'Invalid ZIP file'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': f'Error processing ZIP: {str(e)}'}), 500

@app.route('/bulk-upload/results')
@login_required
def bulk_results():
    """View bulk upload results"""
    return render_template('bulk_results.html')

# ============ CHATBOT ROUTES ============

@app.route('/chatbot/message', methods=['POST'])
def chatbot_message():
    """Handle chatbot messages and generate responses"""
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'success': False, 'error': 'Message is required'}), 400
        
        # Get user context if logged in
        user_context = None
        analyses = None
        user_id = None
        try:
            if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                user_id = current_user.id
                analyses = ResumeAnalysis.query.filter_by(user_id=user_id)\
                    .order_by(ResumeAnalysis.created_at.desc()).limit(5).all()
                if analyses:
                    user_context = {
                        'category': analyses[0].predicted_category,
                        'ats_score': analyses[0].ats_score if analyses[0].ats_score else 0,
                        'recent_categories': [a.predicted_category for a in analyses[:3]]
                    }
        except (AttributeError, TypeError):
            # User is not logged in or not available
            user_id = None
        
        # Generate response (simplified - in production, use actual AI/LLM)
        response = generate_chatbot_response(message, user_context)
        
        # Save to database
        session_id = request.cookies.get('session_id') or f"guest_{request.remote_addr}"
        chat_message = ChatMessage(
            user_id=user_id,
            session_id=session_id,
            message=message,
            response=response,
            message_type=classify_message_type(message)
        )
        
        try:
            db.session.add(chat_message)
            db.session.commit()
        except Exception as db_error:
            db.session.rollback()
            if hasattr(app, 'logger'):
                app.logger.error(f"Error saving chat message: {db_error}")
        
        return jsonify({
            'success': True,
            'response': response
        })
    
    except Exception as chat_error:
        if hasattr(app, 'logger'):
            app.logger.error(f"Error in chatbot_message: {str(chat_error)}")
        return jsonify({
            'success': False,
            'error': 'An error occurred while processing your message'
        }), 500

@app.route('/chatbot/history', methods=['GET'])
def chatbot_history():
    """Get chat history for current user or session"""
    try:
        session_id = request.cookies.get('session_id') or f"guest_{request.remote_addr}"
        user_id = None
        
        try:
            if hasattr(current_user, 'is_authenticated') and current_user.is_authenticated:
                user_id = current_user.id
        except (AttributeError, TypeError):
            user_id = None
        
        if user_id:
            messages = ChatMessage.query.filter_by(user_id=user_id)\
                .order_by(ChatMessage.created_at.desc()).limit(50).all()
        else:
            messages = ChatMessage.query.filter_by(session_id=session_id)\
                .order_by(ChatMessage.created_at.desc()).limit(50).all()
        
        messages_list = [msg.to_dict() for msg in reversed(messages)]
        
        return jsonify({
            'success': True,
            'messages': messages_list
        })
    
    except Exception as history_error:
        if hasattr(app, 'logger'):
            app.logger.error(f"Error loading chat history: {str(history_error)}")
        return jsonify({
            'success': False,
            'messages': []
        })

def generate_chatbot_response(message: str, user_context: dict = None) -> str:  # type: ignore
    """Generate chatbot response based on user message and context"""
    message_lower = message.lower()
    
    # Resume-related queries
    if any(keyword in message_lower for keyword in ['resume', 'cv', 'curriculum vitae', 'resume tip', 'resume help']):
        response = generate_resume_advice(message, user_context)
    
    # Interview-related queries
    elif any(keyword in message_lower for keyword in ['interview', 'interview question', 'interview prep', 'interview help']):
        response = generate_interview_advice(message, user_context)
    
    # Skill development queries
    elif any(keyword in message_lower for keyword in ['skill', 'learn', 'course', 'certification', 'training']):
        response = generate_skill_advice(message, user_context)
    
    # ATS-related queries
    elif any(keyword in message_lower for keyword in ['ats', 'ats score', 'applicant tracking', 'ats optimization']):
        response = generate_ats_advice(message, user_context)
    
    # Career-related queries
    elif any(keyword in message_lower for keyword in ['career', 'job', 'salary', 'salary negotiation', 'career path']):
        response = generate_career_advice(message, user_context)
    
    # General greeting
    elif any(keyword in message_lower for keyword in ['hello', 'hi', 'hey', 'greetings']):
        response = "Hello! I'm your AI Career Assistant. I can help you with:\n\n"
        response += "📝 Resume tips and optimization\n"
        response += "🎤 Interview preparation\n"
        response += "🎯 Skill development\n"
        response += "📊 ATS score improvement\n"
        response += "💼 Career guidance\n\n"
        response += "What would you like to know?"
    
    # Default response
    else:
        response = "I'm here to help you with career-related questions! I can assist with:\n\n"
        response += "• Resume writing and optimization\n"
        response += "• Interview preparation\n"
        response += "• Skill development\n"
        response += "• ATS score improvement\n"
        response += "• Career guidance\n\n"
        response += "Feel free to ask me anything about resumes, interviews, or career development!"
    
    return response

def generate_resume_advice(message: str, user_context: dict = None) -> str:  # type: ignore
    """Generate resume-related advice"""
    response = "**Resume Writing Tips:**\n\n"
    response += "1. **Use a clear, professional format** - Keep it clean and easy to read\n"
    response += "2. **Include relevant keywords** - Match job descriptions\n"
    response += "3. **Quantify achievements** - Use numbers and metrics\n"
    response += "4. **Tailor for each job** - Customize for specific roles\n"
    response += "5. **Keep it concise** - 1-2 pages for most roles\n"
    response += "6. **Proofread carefully** - No typos or grammatical errors\n"
    response += "7. **Use action verbs** - Start bullet points with strong verbs\n"
    
    if user_context and user_context.get('ats_score'):
        response += f"\n**Your ATS Score:** {user_context['ats_score']:.1f}/100\n"
        response += "Focus on adding more relevant keywords and skills to improve your score!"
    
    return response

def generate_interview_advice(message: str, user_context: dict = None) -> str:  # type: ignore
    """Generate interview-related advice"""
    response = "**Interview Preparation Tips:**\n\n"
    response += "1. **Research the company** - Understand their values and mission\n"
    response += "2. **Practice common questions** - Prepare STAR method examples\n"
    response += "3. **Prepare questions to ask** - Show genuine interest\n"
    response += "4. **Dress appropriately** - Match company culture\n"
    response += "5. **Arrive early** - Plan for 10-15 minutes early\n"
    response += "6. **Bring copies of your resume** - Have extras ready\n"
    response += "7. **Follow up after** - Send thank-you email within 24 hours\n"
    
    if user_context and user_context.get('category'):
        response += f"\n**For {user_context['category']} roles:**\n"
        response += "Be prepared for technical questions related to your field. Review key concepts and recent projects!"
    
    return response

def generate_skill_advice(message: str, user_context: dict = None) -> str:  # type: ignore
    """Generate skill development advice"""
    response = "**Skill Development Tips:**\n\n"
    response += "1. **Identify in-demand skills** - Research job postings\n"
    response += "2. **Take online courses** - Platforms like Coursera, Udemy, edX\n"
    response += "3. **Build projects** - Practice by creating real applications\n"
    response += "4. **Get certifications** - Validate your skills\n"
    response += "5. **Join communities** - Network with professionals\n"
    response += "6. **Practice regularly** - Consistency is key\n"
    response += "7. **Stay updated** - Follow industry trends\n"
    
    if user_context and user_context.get('category'):
        category = user_context['category']
        if category in ROLE_SKILLS:
            skills = ROLE_SKILLS[category][:5]
            response += f"\n**Key skills for {category}:**\n"
            response += "• " + "\n• ".join(skills)
    
    return response

def generate_ats_advice(message: str, user_context: dict = None) -> str:  # type: ignore
    """Generate ATS optimization advice"""
    response = "**ATS Optimization Tips:**\n\n"
    response += "1. **Use standard fonts** - Arial, Calibri, or Times New Roman\n"
    response += "2. **Include keywords** - Match job description keywords\n"
    response += "3. **Use standard headings** - 'Experience', 'Education', 'Skills'\n"
    response += "4. **Avoid tables and graphics** - Use simple text format\n"
    response += "5. **Include file name** - Use format: FirstName_LastName_Resume.pdf\n"
    response += "6. **Save as PDF** - Unless specified otherwise\n"
    response += "7. **Use bullet points** - Easy for ATS to parse\n"
    
    if user_context and user_context.get('ats_score'):
        score = user_context['ats_score']
        if score < 70:
            response += f"\n**Your current ATS score is {score:.1f}/100.**\n"
            response += "Focus on:\n• Adding more relevant keywords\n• Matching job descriptions\n• Improving skill alignment"
        else:
            response += f"\n**Great! Your ATS score is {score:.1f}/100.**\n"
            response += "Keep optimizing by tailoring your resume for each job application!"
    
    return response

def generate_career_advice(message: str, user_context: dict = None) -> str:  # type: ignore
    """Generate career-related advice"""
    response = "**Career Development Tips:**\n\n"
    response += "1. **Set clear goals** - Define short and long-term objectives\n"
    response += "2. **Network actively** - Build professional relationships\n"
    response += "3. **Continuous learning** - Stay updated with industry trends\n"
    response += "4. **Seek mentorship** - Learn from experienced professionals\n"
    response += "5. **Build your brand** - Create a strong online presence\n"
    response += "6. **Take calculated risks** - Step out of your comfort zone\n"
    response += "7. **Maintain work-life balance** - Prioritize well-being\n"
    
    if user_context and user_context.get('category'):
        response += f"\n**For {user_context['category']} professionals:**\n"
        response += "Consider exploring related roles and industries. Your skills are transferable!"
    
    return response

def classify_message_type(message: str) -> str:
    """Classify message type for analytics"""
    message_lower = message.lower()
    
    if any(keyword in message_lower for keyword in ['resume', 'cv', 'curriculum vitae']):
        return 'resume_tip'
    elif any(keyword in message_lower for keyword in ['interview', 'interview question']):
        return 'interview'
    elif any(keyword in message_lower for keyword in ['skill', 'learn', 'course']):
        return 'skill_development'
    elif any(keyword in message_lower for keyword in ['ats', 'applicant tracking']):
        return 'ats_optimization'
    elif any(keyword in message_lower for keyword in ['career', 'job', 'salary']):
        return 'career_advice'
    else:
        return 'general'

# CLI command to initialize database
@app.cli.command('init-db')
def init_db_command():
    """Initialize the database."""
    db.create_all()
    print('Initialized the database.')

if __name__ == '__main__':
    # Create tables on startup
    with app.app_context():
        db.create_all()
        print("Database tables created/verified.")
        
        # Create default admin user if it doesn't exist
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', email='admin@example.com', role='admin')
            admin.set_password('admin123')  # Change this password!
            db.session.add(admin)
            db.session.commit()
            print("[OK] Default admin user created: username='admin', password='admin123'")
            print("[WARNING] IMPORTANT: Change this password after first login!")
    
    app.run(debug=True)