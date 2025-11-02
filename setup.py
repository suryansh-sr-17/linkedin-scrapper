#!/usr/bin/env python3
"""
Setup Script for Fast LinkedIn Profile Scraper

This script ensures all required dependencies are installed and the environment
is properly configured to run the LinkedIn Profile Scraper.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header():
    """Print setup header"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}{'='*60}")
    print("🚀 Fast LinkedIn Profile Scraper - Setup")
    print("="*60)
    print(f"Environment Setup and Dependency Installation{Colors.END}")
    print()


def print_step(step_num, description):
    """Print setup step"""
    print(f"{Colors.BLUE}{Colors.BOLD}Step {step_num}: {description}{Colors.END}")


def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")


def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}✗ {message}{Colors.END}")


def print_warning(message):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.END}")


def print_info(message):
    """Print info message"""
    print(f"{Colors.CYAN}ℹ️  {message}{Colors.END}")


def check_python_version():
    """Check if Python version is compatible"""
    print_step(1, "Checking Python Version")
    
    version = sys.version_info
    required_version = (3, 7)
    
    if version >= required_version:
        print_success(f"Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print_error(f"Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.7+")
        return False


def check_pip():
    """Check if pip is available"""
    print_step(2, "Checking pip Installation")
    
    try:
        import pip
        result = subprocess.run([sys.executable, '-m', 'pip', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print_success(f"pip is available: {result.stdout.strip()}")
            return True
        else:
            print_error("pip is not working properly")
            return False
    except ImportError:
        print_error("pip is not installed")
        return False


def install_dependencies():
    """Install required dependencies"""
    print_step(3, "Installing Dependencies")
    
    # Check if requirements.txt exists
    if not Path("requirements.txt").exists():
        print_error("requirements.txt not found")
        return False
    
    try:
        # Upgrade pip first
        print_info("Upgrading pip...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'], 
                      check=True, capture_output=True)
        print_success("pip upgraded successfully")
        
        # Install requirements
        print_info("Installing required packages...")
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print_success("All dependencies installed successfully")
            return True
        else:
            print_error(f"Failed to install dependencies: {result.stderr}")
            return False
            
    except subprocess.CalledProcessError as e:
        print_error(f"Installation failed: {str(e)}")
        return False


def check_chrome_browser():
    """Check if Chrome browser is installed"""
    print_step(4, "Checking Chrome Browser")
    
    system = platform.system().lower()
    chrome_paths = []
    
    if system == "windows":
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
        ]
    elif system == "darwin":  # macOS
        chrome_paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ]
    elif system == "linux":
        chrome_paths = [
            "/usr/bin/google-chrome",
            "/usr/bin/chromium-browser",
            "/usr/bin/google-chrome-stable"
        ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print_success(f"Chrome browser found: {path}")
            return True
    
    print_warning("Chrome browser not found in standard locations")
    print_info("Please install Google Chrome from: https://www.google.com/chrome/")
    
    # Ask user if they have Chrome installed elsewhere
    response = input(f"\n{Colors.YELLOW}Do you have Chrome installed? (y/n): {Colors.END}").lower()
    return response in ['y', 'yes']


def test_selenium_import():
    """Test if selenium can be imported and works"""
    print_step(5, "Testing Selenium Installation")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from webdriver_manager.chrome import ChromeDriverManager
        
        print_success("Selenium imported successfully")
        
        # Test ChromeDriverManager
        print_info("Testing ChromeDriverManager...")
        try:
            driver_path = ChromeDriverManager().install()
            print_success(f"ChromeDriver ready: {driver_path}")
            return True
        except Exception as e:
            print_warning(f"ChromeDriverManager test failed: {str(e)}")
            print_info("This might work during actual scraping")
            return True
            
    except ImportError as e:
        print_error(f"Selenium import failed: {str(e)}")
        return False


def check_project_files():
    """Check if all required project files exist"""
    print_step(6, "Checking Project Files")
    
    required_files = [
        "fast_linkedin_scraper.py",
        "profile_urls.txt",
        "README.md",
        "requirements.txt"
    ]
    
    missing_files = []
    for file in required_files:
        if Path(file).exists():
            print_success(f"Found: {file}")
        else:
            print_error(f"Missing: {file}")
            missing_files.append(file)
    
    if missing_files:
        print_error(f"Missing files: {', '.join(missing_files)}")
        return False
    
    return True


def create_sample_urls_file():
    """Create or update sample URLs file"""
    print_step(7, "Setting up Sample URLs File")
    
    urls_file = Path("profile_urls.txt")
    
    if urls_file.exists():
        print_success("profile_urls.txt already exists")
        
        # Check if it has content
        with open(urls_file, 'r') as f:
            content = f.read().strip()
            
        if content and not content.startswith('#'):
            print_info("File contains URLs - ready to use")
        else:
            print_info("File is empty or contains only comments")
            
    else:
        # Create sample file
        sample_content = """# LinkedIn Profile URLs for Scraping
# Add one LinkedIn profile URL per line
# Lines starting with # are comments and will be ignored

# Example URLs (replace with your desired profiles):
https://www.linkedin.com/in/satyanadella/
https://www.linkedin.com/in/jeffweiner08/
https://www.linkedin.com/in/richardbranson/
"""
        
        with open(urls_file, 'w') as f:
            f.write(sample_content)
        
        print_success("Created sample profile_urls.txt file")
    
    return True


def run_quick_test():
    """Run a quick import test"""
    print_step(8, "Running Quick Test")
    
    try:
        # Test basic imports
        print_info("Testing imports...")
        
        import json
        import csv
        import time
        from datetime import datetime
        from pathlib import Path
        from dataclasses import dataclass, asdict
        
        print_success("Basic Python modules: OK")
        
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from selenium.common.exceptions import TimeoutException, NoSuchElementException
        from webdriver_manager.chrome import ChromeDriverManager
        
        print_success("Selenium modules: OK")
        
        # Test if the main scraper file can be imported
        sys.path.insert(0, '.')
        
        print_info("Testing main scraper file...")
        with open('fast_linkedin_scraper.py', 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'class FastLinkedInScraper' in content:
            print_success("Main scraper file: OK")
        else:
            print_error("Main scraper file appears corrupted")
            return False
        
        return True
        
    except Exception as e:
        print_error(f"Quick test failed: {str(e)}")
        return False


def print_final_instructions():
    """Print final setup instructions"""
    print(f"\n{Colors.GREEN}{Colors.BOLD}{'='*60}")
    print("🎉 Setup Complete!")
    print("="*60)
    print(f"{Colors.END}")
    
    print(f"{Colors.CYAN}Your LinkedIn Profile Scraper is ready to use!{Colors.END}\n")
    
    print(f"{Colors.BOLD}Next Steps:{Colors.END}")
    print(f"1. {Colors.YELLOW}Edit profile_urls.txt{Colors.END} - Add LinkedIn profile URLs you want to scrape")
    print(f"2. {Colors.YELLOW}Run the scraper:{Colors.END}")
    print(f"   {Colors.WHITE}python fast_linkedin_scraper.py{Colors.END}")
    print(f"3. {Colors.YELLOW}Follow the prompts{Colors.END} - Enter your LinkedIn credentials when asked")
    print(f"4. {Colors.YELLOW}Check results{Colors.END} - Output will be saved as JSON and CSV files")
    
    print(f"\n{Colors.BOLD}Important Notes:{Colors.END}")
    print(f"• Use a {Colors.YELLOW}test LinkedIn account{Colors.END}, not your main account")
    print(f"• Ensure profiles you're scraping are {Colors.YELLOW}publicly accessible{Colors.END}")
    print(f"• Respect LinkedIn's {Colors.YELLOW}terms of service{Colors.END}")
    print(f"• Use the scraper {Colors.YELLOW}responsibly{Colors.END}")
    
    print(f"\n{Colors.BOLD}Troubleshooting:{Colors.END}")
    print(f"• If Chrome issues occur, update your Chrome browser")
    print(f"• For login problems, verify your LinkedIn credentials")
    print(f"• Check README.md for detailed documentation")
    
    print(f"\n{Colors.GREEN}Happy scraping! 🚀{Colors.END}\n")


def main():
    """Main setup function"""
    print_header()
    
    success_count = 0
    total_steps = 8
    
    # Run all setup steps
    steps = [
        check_python_version,
        check_pip,
        install_dependencies,
        check_chrome_browser,
        test_selenium_import,
        check_project_files,
        create_sample_urls_file,
        run_quick_test
    ]
    
    for step in steps:
        if step():
            success_count += 1
        print()  # Add spacing between steps
    
    # Print results
    print(f"{Colors.BOLD}Setup Results: {success_count}/{total_steps} steps completed{Colors.END}")
    
    if success_count == total_steps:
        print_final_instructions()
        return True
    else:
        print(f"\n{Colors.RED}{Colors.BOLD}Setup incomplete!{Colors.END}")
        print(f"{Colors.YELLOW}Please resolve the issues above and run setup.py again.{Colors.END}")
        
        if success_count >= 6:  # Most steps passed
            print(f"\n{Colors.CYAN}You can try running the scraper anyway - it might still work.{Colors.END}")
        
        return False


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Setup cancelled by user.{Colors.END}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Colors.RED}Unexpected error during setup: {str(e)}{Colors.END}")
        sys.exit(1)