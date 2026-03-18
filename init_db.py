"""
Database Initialization Script
Run this script to create/reset the database
Usage: python init_db.py
"""

from app import app, db
from models import User, ResumeAnalysis, JobPosting, SystemLog

def init_database():
    """Initialize the database with tables and default data"""
    with app.app_context():
        print("Creating database tables...")
        
        # Drop all tables (comment this out if you don't want to reset)
        # db.drop_all()
        
        # Create all tables
        db.create_all()
        print("[OK] Database tables created successfully!")
        
        # Check if admin user exists
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            print("\nCreating default admin user...")
            admin = User(
                username='admin',
                email='admin@resumeapp.com',
                role='admin'
            )
            admin.set_password('admin123')  # Change this!
            db.session.add(admin)
            db.session.commit()
            print("[OK] Admin user created!")
            print("  Username: admin")
            print("  Password: admin123")
            print("  [WARNING] IMPORTANT: Change this password after first login!")
        else:
            print("\n[OK] Admin user already exists")
        
        # Create a test user
        test_user = User.query.filter_by(username='testuser').first()
        if not test_user:
            print("\nCreating test user...")
            test_user = User(
                username='testuser',
                email='test@resumeapp.com',
                role='user'
            )
            test_user.set_password('test123')
            db.session.add(test_user)
            db.session.commit()
            print("[OK] Test user created!")
            print("  Username: testuser")
            print("  Password: test123")
        else:
            print("\n[OK] Test user already exists")
        
        # Print statistics
        print("\n" + "="*50)
        print("DATABASE STATISTICS")
        print("="*50)
        print(f"Total Users: {User.query.count()}")
        print(f"Total Resume Analyses: {ResumeAnalysis.query.count()}")
        print(f"Total Job Postings: {JobPosting.query.count()}")
        print(f"Total System Logs: {SystemLog.query.count()}")
        print("="*50)
        print("\n[SUCCESS] Database initialized successfully!")
        print("\nYou can now run the application with: python app.py")

if __name__ == '__main__':
    init_database()

