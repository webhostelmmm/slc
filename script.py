import os
import zipfile
from datetime import datetime

# Create directory structure for the project
project_name = "SLC-MMMUT-Website"
os.makedirs(project_name, exist_ok=True)
os.makedirs(f"{project_name}/assets", exist_ok=True)
os.makedirs(f"{project_name}/assets/images", exist_ok=True)
os.makedirs(f"{project_name}/assets/css", exist_ok=True)
os.makedirs(f"{project_name}/assets/js", exist_ok=True)
os.makedirs(f"{project_name}/docs", exist_ok=True)

print("Directory structure created successfully!")
print("Project structure:")
for root, dirs, files in os.walk(project_name):
    level = root.replace(project_name, '').count(os.sep)
    indent = ' ' * 2 * level
    print(f"{indent}{os.path.basename(root)}/")
    subindent = ' ' * 2 * (level + 1)
    for file in files:
        print(f"{subindent}{file}")