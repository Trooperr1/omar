"""
Setup script for AI Legal Voice Agent
Helps with initial configuration and setup
"""

import os
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check if Python version is adequate"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split()[0]}")
    return True


def create_directories():
    """Create necessary directories"""
    directories = ['logs', 'consultations', 'cases', 'recordings']

    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Created directory: {directory}/")


def check_env_file():
    """Check if .env file exists"""
    if not os.path.exists('.env'):
        print("⚠ Warning: .env file not found")
        print("  Creating .env from .env.example...")

        if os.path.exists('.env.example'):
            with open('.env.example', 'r') as src:
                content = src.read()
            with open('.env', 'w') as dst:
                dst.write(content)
            print("✓ Created .env file")
            print("\n📝 IMPORTANT: Edit .env and add your API keys!")
            return False
        else:
            print("❌ Error: .env.example not found")
            return False
    else:
        print("✓ .env file exists")

        # Check if API key is set
        with open('.env', 'r') as f:
            content = f.read()
            if 'your_anthropic_api_key_here' in content:
                print("⚠ Warning: Please update ANTHROPIC_API_KEY in .env file")
                return False

    return True


def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error installing dependencies")
        return False


def test_microphone():
    """Test microphone availability"""
    try:
        import speech_recognition as sr
        mic_list = sr.Microphone.list_microphone_names()
        if mic_list:
            print(f"\n🎤 Found {len(mic_list)} microphone(s):")
            for i, mic in enumerate(mic_list):
                print(f"   [{i}] {mic}")
            return True
        else:
            print("⚠ Warning: No microphones detected")
            return False
    except ImportError:
        print("⚠ Skipping microphone test (dependencies not installed yet)")
        return False
    except Exception as e:
        print(f"⚠ Warning: Could not test microphone: {e}")
        return False


def main():
    """Main setup function"""
    print("=" * 60)
    print("  AI Legal Voice Agent - Setup")
    print("=" * 60)
    print()

    # Check Python version
    if not check_python_version():
        sys.exit(1)

    # Create directories
    print("\n📁 Creating directories...")
    create_directories()

    # Check environment file
    print("\n🔐 Checking environment configuration...")
    env_ready = check_env_file()

    # Ask about installing dependencies
    print("\n" + "=" * 60)
    if input("\nInstall dependencies now? (y/n): ").lower() == 'y':
        if install_dependencies():
            test_microphone()

    # Final instructions
    print("\n" + "=" * 60)
    print("  Setup Summary")
    print("=" * 60)

    if env_ready:
        print("\n✅ Setup complete! You can now run:")
        print("   python voice_agent.py")
    else:
        print("\n📝 Next steps:")
        print("1. Edit .env file and add your ANTHROPIC_API_KEY")
        print("2. Optionally add OPENAI_API_KEY for enhanced features")
        print("3. Run: python voice_agent.py")

    print("\n📚 For more information, see README.md")
    print()


if __name__ == "__main__":
    main()
