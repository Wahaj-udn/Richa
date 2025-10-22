import os
import subprocess

# Change to your project directory
project_dir = r"d:\Richa_OpenCV"
os.chdir(project_dir)

# Initialize git repository
subprocess.run(["git", "init"], shell=True)

# Create .gitignore file
gitignore_content = """# Image files
*.jpg
*.jpeg
*.png
*.webp
*.bmp
*.tiff

# Python cache
__pycache__/
*.pyc
*.pyo

# Jupyter notebook checkpoints
.ipynb_checkpoints/

# IDE files
.vscode/
.idea/

# OS files
.DS_Store
Thumbs.db
"""

with open(".gitignore", "w") as f:
    f.write(gitignore_content)

# Add files to staging
subprocess.run(["git", "add", "."], shell=True)

# Make first commit
subprocess.run(["git", "commit", "-m", "Initial commit: OpenCV basic operations"], shell=True)

print("Git repository initialized successfully!")
print("Files committed:")
print("- operations_on_images.ipynb")
print("- .gitignore")
print("\nNext steps:")
print("1. Create a repository on GitHub")
print("2. Add remote: git remote add origin <your-repo-url>")
print("3. Push: git push -u origin main")
