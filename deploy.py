#!/usr/bin/env python3
"""
PhishHunt Deployment Helper Script
Automates the deployment process for various platforms.
"""

import os
import sys
import subprocess
import json

def check_git():
    """Check if git is available and initialized."""
    try:
        subprocess.run(['git', '--version'], check=True, capture_output=True)
        print("✓ Git is available")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ Git is not available. Please install Git first.")
        return False

def check_heroku_cli():
    """Check if Heroku CLI is available."""
    try:
        subprocess.run(['heroku', '--version'], check=True, capture_output=True)
        print("✓ Heroku CLI is available")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ Heroku CLI is not available. Install from https://devcenter.heroku.com/articles/heroku-cli")
        return False

def create_gitignore():
    """Create .gitignore file for Python projects."""
    gitignore_content = """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# PyInstaller
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/
.pytest_cache/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
target/

# Jupyter Notebook
.ipynb_checkpoints

# pyenv
.python-version

# celery beat schedule file
celerybeat-schedule

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# PhishHunt specific
*.log
temp/
"""
    
    with open('.gitignore', 'w') as f:
        f.write(gitignore_content)
    print("✓ Created .gitignore file")

def deploy_heroku():
    """Deploy to Heroku."""
    print("\n🚀 Deploying to Heroku...")
    
    if not check_heroku_cli():
        return False
    
    try:
        # Check if already a git repository
        if not os.path.exists('.git'):
            print("Initializing git repository...")
            subprocess.run(['git', 'init'], check=True)
        
        # Add all files
        subprocess.run(['git', 'add', '.'], check=True)
        
        # Commit changes
        subprocess.run(['git', 'commit', '-m', 'Deploy PhishHunt to Heroku'], check=True)
        
        # Create Heroku app (if not exists)
        try:
            app_name = input("Enter Heroku app name (or press Enter for auto-generated): ").strip()
            if app_name:
                subprocess.run(['heroku', 'create', app_name], check=True)
            else:
                subprocess.run(['heroku', 'create'], check=True)
        except subprocess.CalledProcessError:
            print("App might already exist, continuing...")
        
        # Set environment variables
        subprocess.run(['heroku', 'config:set', 'FLASK_ENV=production'], check=True)
        
        # Deploy
        subprocess.run(['git', 'push', 'heroku', 'main'], check=True)
        
        # Open the app
        subprocess.run(['heroku', 'open'], check=True)
        
        print("✓ Successfully deployed to Heroku!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Heroku deployment failed: {e}")
        return False

def deploy_railway():
    """Deploy to Railway."""
    print("\n🚀 Deploying to Railway...")
    print("1. Go to https://railway.app")
    print("2. Sign up with GitHub")
    print("3. Click 'New Project'")
    print("4. Select 'Deploy from GitHub repo'")
    print("5. Choose your PhishHunt repository")
    print("6. Railway will auto-detect Python and deploy!")
    print("\nYour app will be live at: https://your-app-name.railway.app")

def deploy_render():
    """Deploy to Render."""
    print("\n🚀 Deploying to Render...")
    print("1. Go to https://render.com")
    print("2. Sign up with GitHub")
    print("3. Click 'New' → 'Web Service'")
    print("4. Connect your GitHub repository")
    print("5. Use these settings:")
    print("   - Build Command: pip install -r requirements-heroku.txt")
    print("   - Start Command: gunicorn app:app")
    print("   - Python Version: 3.9")
    print("6. Click 'Create Web Service'")
    print("\nYour app will be live at: https://your-app-name.onrender.com")

def prepare_for_deployment():
    """Prepare the project for deployment."""
    print("🔧 Preparing project for deployment...")
    
    # Create .gitignore
    create_gitignore()
    
    # Check if all required files exist
    required_files = [
        'app.py',
        'web_app.py',
        'phish_detector.py',
        'requirements-heroku.txt',
        'Procfile',
        'templates/',
        'static/'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"✗ Missing required files: {missing_files}")
        return False
    
    print("✓ All required files present")
    return True

def main():
    """Main deployment function."""
    print("🌐 PhishHunt Deployment Helper")
    print("=" * 40)
    
    # Prepare project
    if not prepare_for_deployment():
        print("❌ Project preparation failed")
        return
    
    # Check git
    if not check_git():
        print("❌ Git is required for deployment")
        return
    
    print("\nChoose deployment platform:")
    print("1. Heroku (Recommended)")
    print("2. Railway")
    print("3. Render")
    print("4. Show all options")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == '1':
        deploy_heroku()
    elif choice == '2':
        deploy_railway()
    elif choice == '3':
        deploy_render()
    elif choice == '4':
        print("\n📋 All Deployment Options:")
        print("=" * 30)
        deploy_heroku()
        print()
        deploy_railway()
        print()
        deploy_render()
    else:
        print("❌ Invalid choice")
        return
    
    print("\n🎉 Deployment process completed!")
    print("\nNext steps:")
    print("1. Test your deployed app")
    print("2. Set up custom domain (optional)")
    print("3. Configure monitoring")
    print("4. Share your PhishHunt app with the world!")

if __name__ == '__main__':
    main()
