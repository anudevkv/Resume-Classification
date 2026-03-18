from flask_sqlalchemy import SQLAlchemy  # type: ignore
from flask_login import UserMixin  # type: ignore
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash  # type: ignore

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='user')  # 'admin', 'user', 'hr'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationship with resume analyses
    resume_analyses = db.relationship('ResumeAnalysis', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set the user password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class ResumeAnalysis(db.Model):
    """Store resume analysis results"""
    __tablename__ = 'resume_analyses'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    # Resume information
    filename = db.Column(db.String(255))
    resume_text = db.Column(db.Text, nullable=False)
    
    # Analysis results
    predicted_category = db.Column(db.String(100), nullable=False)
    ats_score = db.Column(db.Float)
    confidence_score = db.Column(db.Float)
    
    # Skills
    matched_skills = db.Column(db.Text)  # JSON string
    missing_skills = db.Column(db.Text)  # JSON string
    all_extracted_skills = db.Column(db.Text)  # JSON string
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    file_type = db.Column(db.String(10))  # 'pdf', 'text', etc.
    
    def __repr__(self):
        return f'<ResumeAnalysis {self.id} - {self.predicted_category}>'
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        import json
        return {
            'id': self.id,
            'filename': self.filename,
            'predicted_category': self.predicted_category,
            'ats_score': self.ats_score,
            'confidence_score': self.confidence_score,
            'matched_skills': json.loads(self.matched_skills) if self.matched_skills else [],
            'missing_skills': json.loads(self.missing_skills) if self.missing_skills else [],
            'all_extracted_skills': json.loads(self.all_extracted_skills) if self.all_extracted_skills else [],
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'file_type': self.file_type
        }


class JobPosting(db.Model):
    """Store job postings for future matching"""
    __tablename__ = 'job_postings'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    required_skills = db.Column(db.Text)  # JSON string
    category = db.Column(db.String(100))
    location = db.Column(db.String(100))
    experience_required = db.Column(db.String(50))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<JobPosting {self.title}>'


class SystemLog(db.Model):
    """Log system activities"""
    __tablename__ = 'system_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    action = db.Column(db.String(100), nullable=False)
    details = db.Column(db.Text)
    ip_address = db.Column(db.String(45))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<SystemLog {self.action}>'


class ChatMessage(db.Model):
    """Store chatbot conversation history"""
    __tablename__ = 'chat_messages'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    session_id = db.Column(db.String(100), nullable=False, index=True)  # For guest users
    message = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    message_type = db.Column(db.String(50))  # 'career_advice', 'resume_tip', 'interview', 'general'
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<ChatMessage {self.id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'message': self.message,
            'response': self.response,
            'message_type': self.message_type,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }



