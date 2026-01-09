#!/usr/bin/env python3
"""
Setup script for Binance Trading Bot
Run this script for first-time setup
"""
import os
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.8+"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        sys.exit(1)
    print(f"✓ Python {sys.version.split()[0]} found")


def create_venv():
    """Create virtual environment"""
    venv_path = Path("venv")
    if venv_path.exists():
        print("✓ Virtual environment already exists")
        return
    
    print("Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
    print("✓ Virtual environment created")


def install_requirements():
    """Install required packages"""
    pip_executable = "venv/bin/pip" if os.name == 'posix' else "venv\\Scripts\\pip"
    
    print("\nInstalling dependencies...")
    subprocess.run([pip_executable, "install", "-r", "requirements.txt"], check=True)
    print("✓ Dependencies installed")


def create_env_file():
    """Create .env file from template"""
    if Path(".env").exists():
        print("✓ .env file already exists")
        return
    
    print("\nCreating .env file...")
    with open(".env.example", "r") as example:
        with open(".env", "w") as env_file:
            env_file.write(example.read())
    
    print("✓ .env file created")
    print("\n⚠️  IMPORTANT: Edit .env and add your API credentials!")


def create_logs_dir():
    """Create logs directory"""
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    print("✓ Logs directory ready")


def setup_git():
    """Initialize git repository"""
    if Path(".git").exists():
        print("✓ Git repository already initialized")
        return
    
    print("\nInitializing git repository...")
    subprocess.run(["git", "init"], check=False)
    subprocess.run(["git", "add", "."], check=False)
    subprocess.run(["git", "commit", "-m", "Initial commit"], check=False)
    print("✓ Git repository initialized")


def main():
    """Run setup"""
    print("\n" + "="*70)
    print("  BINANCE TRADING BOT - SETUP WIZARD")
    print("="*70 + "\n")
    
    try:
        check_python_version()
        create_venv()
        install_requirements()
        create_env_file()
        create_logs_dir()
        
        print("\n" + "="*70)
        print("  SETUP COMPLETE!")
        print("="*70)
        print("""
Next steps:
1. Edit .env file with your Binance Testnet credentials
2. Activate virtual environment:
   - macOS/Linux: source venv/bin/activate
   - Windows: venv\\Scripts\\activate
3. Run the bot:
   python cli.py

For more information, see README.md
        """)
    except Exception as e:
        print(f"\n❌ Setup failed: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
