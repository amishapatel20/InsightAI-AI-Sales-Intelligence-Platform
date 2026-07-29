from pathlib import Path

PROJECT_NAME = "InsightAI"

folders = [
    "backend",
    "frontend",
    "data",
    "reports",
    "assets",
    "screenshots",
    "notebooks",
    "tests"
] 

files = [
    "README.md",
    "requirements.txt",
    ".gitignore",
    ".env",
    "test.py",

    "backend/__init__.py",
    "backend/data_loader.py",
    "backend/analytics.py",
    "backend/ai_engine.py",
    "backend/api.py",
    "backend/utils.py",

    "frontend/__init__.py",
    "frontend/app.py",

    "tests/__init__.py",
    "tests/test_data_loader.py",
    "tests/test_analytics.py",
]

print(f"\nCreating {PROJECT_NAME} structure...\n")

# Create folders
for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)
    print(f" {folder}")

# Create files
for file in files:
    path = Path(file)

    if not path.exists():
        path.touch()

print("\n Project structure created successfully!")