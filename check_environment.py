"""
Script to check the Python environment and installed packages
"""

import sys
import os

def check_python():
    """Check Python version"""
    print(f"Python version: {sys.version}")
    print(f"Python executable: {sys.executable}")
    print()

def check_packages():
    """Check if required packages are installed"""
    required_packages = [
        'telegram',
        'requests',
        'bs4',
        'lxml',
        'dotenv'
    ]
    
    print("Checking installed packages:")
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package} - Installed")
        except ImportError as e:
            print(f"  ✗ {package} - Not installed ({e})")
    print()

def check_pip_list():
    """Show installed packages"""
    try:
        import subprocess
        result = subprocess.run([sys.executable, '-m', 'pip', 'list'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("Installed packages:")
            print(result.stdout)
        else:
            print("Error getting package list:")
            print(result.stderr)
    except Exception as e:
        print(f"Error checking package list: {e}")

if __name__ == "__main__":
    print("=== HiTech Bot Environment Check ===")
    print()
    
    check_python()
    check_packages()
    print()
    check_pip_list()