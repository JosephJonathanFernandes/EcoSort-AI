#!/usr/bin/env python3
"""
Development environment setup script
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def check_python_version():
    """Check Python version requirements"""
    required_version = (3, 8)
    current_version = sys.version_info

    if current_version < required_version:
        print(f"❌ Python {required_version[0]}.{required_version[1]}+ required")
        print(f"   Current version: {current_version[0]}.{current_version[1]}.{current_version[2]}")
        return False
    else:
        print(f"✅ Python {current_version[0]}.{current_version[1]}.{current_version[2]}")
        return True

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'flask',
        'ultralytics',
        'torch',
        'pillow',
        'coverage'
    ]

    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} (missing)")

    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("\n📦 Installing missing dependencies...")

    try:
        # Install from requirements.txt
        result = subprocess.run([
            sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print("✅ Dependencies installed successfully")
            return True
        else:
            print(f"❌ Failed to install dependencies: {result.stderr}")
            return False

    except Exception as e:
        print(f"❌ Error installing dependencies: {str(e)}")
        return False

def setup_environment():
    """Setup environment variables"""
    print("\n🌐 Setting up environment...")

    # Check if .env file exists
    env_file = Path('.env')
    example_file = Path('.env.example')

    if not env_file.exists() and example_file.exists():
        print("📝 Creating .env file from .env.example...")
        try:
            with open(example_file, 'r') as f:
                content = f.read()

            with open(env_file, 'w') as f:
                f.write(content)

            print("✅ .env file created")
            print("📝 Please edit .env with your actual configuration")
            return True

        except Exception as e:
            print(f"❌ Error creating .env file: {str(e)}")
            return False
    elif env_file.exists():
        print("✅ .env file already exists")
        return True
    else:
        print("⚠️  No .env.example file found")
        return False

def setup_pre_commit_hooks():
    """Setup pre-commit hooks"""
    print("\n🔧 Setting up pre-commit hooks...")

    pre_commit_config = Path('.pre-commit-config.yaml')

    if pre_commit_config.exists():
        try:
            # Install pre-commit
            result = subprocess.run([
                sys.executable, '-m', 'pip', 'install', 'pre-commit'
            ], capture_output=True, text=True)

            if result.returncode == 0:
                # Install hooks
                result = subprocess.run(['pre-commit', 'install'],
                                      capture_output=True, text=True)

                if result.returncode == 0:
                    print("✅ Pre-commit hooks installed")
                    return True
                else:
                    print(f"❌ Failed to install hooks: {result.stderr}")
                    return False
            else:
                print(f"❌ Failed to install pre-commit: {result.stderr}")
                return False

        except Exception as e:
            print(f"❌ Error setting up pre-commit: {str(e)}")
            return False
    else:
        print("⚠️  No .pre-commit-config.yaml file found")
        return False

def create_virtualenv():
    """Create virtual environment"""
    print("\n🐍 Setting up virtual environment...")

    venv_dir = Path('venv')

    if not venv_dir.exists():
        try:
            # Create virtual environment
            result = subprocess.run([
                sys.executable, '-m', 'venv', 'venv'
            ], capture_output=True, text=True)

            if result.returncode == 0:
                print("✅ Virtual environment created")

                # Determine activation command
                if platform.system() == 'Windows':
                    activate_cmd = 'venv\\Scripts\\activate'
                    print(f"📝 Activate with: .\\{activate_cmd}")
                else:
                    activate_cmd = 'source venv/bin/activate'
                    print(f"📝 Activate with: {activate_cmd}")

                return True
            else:
                print(f"❌ Failed to create virtualenv: {result.stderr}")
                return False

        except Exception as e:
            print(f"❌ Error creating virtualenv: {str(e)}")
            return False
    else:
        print("✅ Virtual environment already exists")
        return True

def main():
    """Main setup function"""
    print("🚀 Waste Segregation AI Development Setup")
    print("=" * 50)

    # Check Python version
    if not check_python_version():
        print("\n❌ Please install Python 3.8+ and try again")
        return 1

    print("\n🔍 Checking dependencies...")
    missing_packages = check_dependencies()

    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        if not install_dependencies():
            return 1
    else:
        print("\n✅ All dependencies are installed")

    # Setup environment
    if not setup_environment():
        print("\n⚠️  Environment setup incomplete")

    # Setup virtualenv
    if not create_virtualenv():
        print("\n⚠️  Virtual environment setup incomplete")

    # Setup pre-commit hooks
    if not setup_pre_commit_hooks():
        print("\n⚠️  Pre-commit hooks setup incomplete")

    print("\n" + "=" * 50)
    print("🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Activate virtual environment")
    print("2. Edit .env file with your configuration")
    print("3. Run tests: python scripts/run_tests.py")
    print("4. Start development server: python src/main.py")

    return 0

if __name__ == '__main__':
    sys.exit(main())
