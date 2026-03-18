#!/usr/bin/env python3
"""
GameVerse Bot - Setup Script
Helps you set up the bot quickly and easily
"""

import os
import sys
import subprocess

def print_banner():
    """Print the bot banner"""
    banner = """
    ╔═══════════════════════════════════════════╗
    ║    🎮 GAMEVERSE BOT - SETUP WIZARD 🎮     ║
    ║     Ultimate Telegram Game Bot             ║
    ╚═══════════════════════════════════════════╝
    """
    print(banner)

def check_python():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required!")
        print(f"   You have Python {version.major}.{version.minor}")
        sys.exit(1)
    print(f"✅ Python {version.major}.{version.minor} detected")

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        print("   Try running manually: pip install -r requirements.txt")
        return False

def create_env_file():
    """Create .env file"""
    print("\n🔐 Setting up Bot Token...")
    
    if os.path.exists('.env'):
        response = input("   .env file already exists. Overwrite? (y/n): ").lower()
        if response != 'y':
            print("   Skipped creating .env file")
            return
    
    token = input("   Paste your Telegram Bot Token: ").strip()
    
    if not token or len(token) < 10:
        print("❌ Invalid token!")
        return
    
    with open('.env', 'w') as f:
        f.write(f"TELEGRAM_BOT_TOKEN={token}\n")
    
    print("✅ .env file created successfully!")
    print("   Keep this file secret! Never commit it to GitHub!")

def verify_setup():
    """Verify all setup steps"""
    print("\n🔍 Verifying setup...")
    
    checks = {
        "gameverse_bot.py": "Main bot file",
        "games.py": "Games module",
        "database.py": "Database module",
        "requirements.txt": "Dependencies",
        "config.py": "Configuration",
        ".env": "Bot token"
    }
    
    all_good = True
    for file, description in checks.items():
        if os.path.exists(file):
            print(f"   ✅ {description}: {file}")
        else:
            if file != ".env":  # .env is optional for first run
                print(f"   ❌ Missing {description}: {file}")
                all_good = False
            else:
                print(f"   ⚠️  Missing {description}: {file}")
    
    return all_good

def print_next_steps():
    """Print next steps"""
    print("\n" + "="*50)
    print("🎉 SETUP COMPLETE!")
    print("="*50)
    print("\n📝 Next Steps:")
    print("   1. Make sure .env file has your bot token")
    print("   2. Run the bot: python gameverse_bot.py")
    print("   3. Go to Telegram and find your bot")
    print("   4. Send /start to see all games!")
    print("\n📚 For more info:")
    print("   • README.md - Full documentation")
    print("   • REPLIT_GUIDE.md - Replit deployment guide")
    print("   • config.py - Customize bot settings")
    print("\n🚀 Happy gaming!")
    print("="*50)

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    check_python()
    
    # Install dependencies
    if install_dependencies():
        # Create .env file
        create_env_file()
        
        # Verify setup
        if verify_setup():
            print_next_steps()
        else:
            print("\n⚠️  Some files are missing. Please check your installation.")
    else:
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
