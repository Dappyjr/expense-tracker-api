import sys
import os

# Force Python to look in the current directory
sys.path.insert(0, os.getcwd())

try:
    from app.main import app
    print("\n--- ROUTES FOUND IN YOUR CODE ---")
    for route in app.routes:
        print(route.path)
    print("---------------------------------\n")
except Exception as e:
    print(f"ERROR: {e}")
