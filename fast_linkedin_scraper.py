#!/usr/bin/env python3
"""
Fast LinkedIn Profile Scraper - Streamlined Version

A simplified, fast, and reliable LinkedIn profile scraper that focuses on
core functionality without over-engineering.
"""

import time
import json
import csv
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager


@dataclass
class FastProfileData:
    """Simplified profile data structure"""
    name: str = ""
    headline: str = ""
    location: str = ""
    current_position: str = ""
    company: str = ""
    experience: List[str] = None
    education: List[str] = None
    skills: List[str] = None
    profile_url: str = ""
    extraction_timestamp: str = ""
    
    def __post_init__(self):
        if self.experience is None:
            self.experience = []
        if self.education is None:
            self.education = []
        if self.skills is None:
            self.skills = []
        if not self.extraction_timestamp:
            self.extraction_timestamp = datetime.now().isoformat()


class FastLinkedInScraper:
    """
    Fast and simple LinkedIn profile scraper.
    
    Focuses on speed and reliability over advanced features.
    """
    
    def __init__(self, username: str, password: str, headless: bool = False):
        """
        Initialize the fast scraper.
        
        Args:
            username: LinkedIn email
            password: LinkedIn password
            headless: Run in headless mode
        """
        self.username = username
        self.password = password
        self.headless = headless
        self.driver = None
        self.is_logged_in = False
        
        # Fast selectors (most reliable ones)
        self.selectors = {
            # Login
            'username_field': '#username',
            'password_field': '#password',
            'login_button': 'button[type="submit"]',
            
            # Profile elements (multiple fallbacks)
            'name': [
                'h1.text-heading-xlarge',
                'h1.top-card-layout__title',
                '.pv-text-details__left-panel h1',
                '.ph5 h1'
            ],
            'headline': [
                '.text-body-medium.break-words',
                '.top-card-layout__headline',
                '.pv-text-details__left-panel .text-body-medium',
                '.ph5 .text-body-medium'
            ],
            'location': [
                '.text-body-small.inline.t-black--light.break-words',
                '.top-card-layout__first-subline',
                '.pv-text-details__left-panel .pb2 .text-body-small',
                '.ph5 .pb2'
            ],
            'current_position': [
                '.experience-item__title',
                '.pv-entity__summary-info h3',
                '.experience .pv-entity__summary-info-v2 h3'
            ],
            'company': [
                '.experience-item__subtitle',
                '.pv-entity__secondary-title',
                '.experience .pv-entity__summary-info-v2 .pv-entity__secondary-title'
            ]
        }
    
    def create_fast_driver(self) -> webdriver.Chrome:
        """Create a fast, optimized Chrome driver"""
        print("Creating optimized Chrome driver...")
        
        options = Options()
        
        # Performance optimizations
        if self.headless:
            options.add_argument("--headless=new")
        
        # Speed optimizations
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-plugins")
        options.add_argument("--disable-images")  # Faster loading
        options.add_argument("--disable-javascript")  # We'll enable per-page
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-background-timer-throttling")
        options.add_argument("--disable-backgrounding-occluded-windows")
        options.add_argument("--disable-renderer-backgrounding")
        
        # Suppress Chrome logs
        options.add_argument("--log-level=3")
        options.add_argument("--silent")
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Window size
        options.add_argument("--window-size=1920,1080")
        
        # Create service with webdriver-manager
        service = Service(ChromeDriverManager().install())
        
        # Create driver
        driver = webdriver.Chrome(service=service, options=options)
        driver.set_page_load_timeout(30)
        driver.implicitly_wait(5)
        
        print("✓ Chrome driver created successfully")
        return driver
    
    def login(self) -> bool:
        """Fast LinkedIn login"""
        print("Logging into LinkedIn...")
        
        try:
            # Navigate to login page
            self.driver.get("https://www.linkedin.com/login")
            
            # Wait for login form
            wait = WebDriverWait(self.driver, 10)
            
            # Fill credentials
            username_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, self.selectors['username_field'])))
            password_field = self.driver.find_element(By.CSS_SELECTOR, self.selectors['password_field'])
            login_button = self.driver.find_element(By.CSS_SELECTOR, self.selectors['login_button'])
            
            username_field.clear()
            username_field.send_keys(self.username)
            
            password_field.clear()
            password_field.send_keys(self.password)
            
            # Submit login
            login_button.click()
            
            # Wait for redirect (check for feed or profile page)
            time.sleep(3)
            
            # Check if login was successful
            current_url = self.driver.current_url
            if "feed" in current_url or "mynetwork" in current_url or "/in/" in current_url:
                self.is_logged_in = True
                print("✓ Login successful")
                
                # Handle any immediate popups quickly
                self._quick_popup_dismiss()
                
                return True
            else:
                print("✗ Login failed - unexpected redirect")
                return False
                
        except Exception as e:
            print(f"✗ Login error: {str(e)}")
            return False
    
    def _quick_popup_dismiss(self):
        """Quick popup dismissal without complex detection"""
        try:
            # Common popup dismiss selectors
            dismiss_selectors = [
                'button[aria-label*="Dismiss"]',
                'button[aria-label*="Close"]',
                'button[data-tracking-control-name*="dismiss"]',
                '.artdeco-modal__dismiss',
                'button:contains("Got it")',
                'button:contains("Maybe later")',
                'button:contains("Not now")'
            ]
            
            for selector in dismiss_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.click()
                            time.sleep(0.5)
                            print("✓ Dismissed popup")
                            return
                except:
                    continue
                    
        except:
            pass  # Ignore popup errors
    
    def scrape_profile(self, profile_url: str) -> FastProfileData:
        """
        Scrape a single LinkedIn profile quickly.
        
        Args:
            profile_url: LinkedIn profile URL
            
        Returns:
            FastProfileData: Extracted profile data
        """
        print(f"Scraping profile: {profile_url}")
        
        profile_data = FastProfileData(profile_url=profile_url)
        
        try:
            # Navigate to profile
            self.driver.get(profile_url)
            
            # Wait for profile to load
            time.sleep(3)
            
            # Quick popup dismiss
            self._quick_popup_dismiss()
            
            # Extract basic data
            profile_data.name = self._extract_text_fast(self.selectors['name'])
            profile_data.headline = self._extract_text_fast(self.selectors['headline'])
            profile_data.location = self._extract_text_fast(self.selectors['location'])
            
            # Scroll down a bit to load more content
            self.driver.execute_script("window.scrollTo(0, 800);")
            time.sleep(1)
            
            # Extract experience with multiple selectors
            exp_selectors = [
                '.experience-item',
                '.pv-entity__summary-info',
                '.experience .pv-entity__summary-info-v2',
                '.pvs-entity',
                '.artdeco-list__item'
            ]
            
            for selector in exp_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for elem in elements[:3]:  # Limit to first 3
                        try:
                            text = elem.text.strip()
                            if text and len(text) > 15 and 'experience' not in text.lower():
                                profile_data.experience.append(text)
                                if len(profile_data.experience) >= 3:
                                    break
                        except:
                            continue
                    if profile_data.experience:
                        break
                except:
                    continue
            
            # Extract current position and company from headline or first experience
            if profile_data.headline and ' at ' in profile_data.headline:
                parts = profile_data.headline.split(' at ', 1)
                profile_data.current_position = parts[0].strip()
                profile_data.company = parts[1].split('|')[0].strip()
            elif profile_data.experience:
                first_exp = profile_data.experience[0]
                lines = [line.strip() for line in first_exp.split('\n') if line.strip()]
                if len(lines) >= 2:
                    profile_data.current_position = lines[0]
                    profile_data.company = lines[1]
            
            # Extract education
            edu_selectors = [
                '.education-item',
                '.pv-entity__summary-info',
                '.education .pv-entity__summary-info-v2'
            ]
            
            for selector in edu_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for elem in elements[:2]:  # Limit to first 2
                        try:
                            text = elem.text.strip()
                            if text and len(text) > 10 and 'education' not in text.lower():
                                profile_data.education.append(text)
                                if len(profile_data.education) >= 2:
                                    break
                        except:
                            continue
                    if profile_data.education:
                        break
                except:
                    continue
            
            # Extract skills (try to find skills section)
            skill_selectors = [
                '.skill-category-entity__name',
                '.pv-skill-category-entity__name',
                '.skills .pv-entity__summary-info span'
            ]
            
            for selector in skill_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for elem in elements[:10]:  # Limit to 10 skills
                        try:
                            text = elem.text.strip()
                            if text and len(text) > 2 and len(text) < 50:
                                profile_data.skills.append(text)
                        except:
                            continue
                    if profile_data.skills:
                        break
                except:
                    continue
            
            print(f"✓ Extracted: {profile_data.name} ({len(profile_data.experience)} exp, {len(profile_data.education)} edu, {len(profile_data.skills)} skills)")
            return profile_data
            
        except Exception as e:
            print(f"✗ Scraping error: {str(e)}")
            return profile_data
    
    def _extract_text_fast(self, selectors: List[str]) -> str:
        """Extract text using multiple selector fallbacks"""
        for selector in selectors:
            try:
                element = self.driver.find_element(By.CSS_SELECTOR, selector)
                text = element.text.strip()
                if text:
                    return text
            except:
                continue
        return ""
    
    def scrape_multiple_profiles(self, profile_urls: List[str]) -> List[FastProfileData]:
        """
        Scrape multiple profiles efficiently.
        
        Args:
            profile_urls: List of LinkedIn profile URLs
            
        Returns:
            List of FastProfileData
        """
        results = []
        
        try:
            # Create driver
            self.driver = self.create_fast_driver()
            
            # Login once
            if not self.login():
                print("Failed to login, aborting")
                return results
            
            # Scrape each profile
            for i, url in enumerate(profile_urls, 1):
                print(f"\nProcessing {i}/{len(profile_urls)}")
                
                profile_data = self.scrape_profile(url)
                results.append(profile_data)
                
                # Small delay between profiles
                if i < len(profile_urls):
                    time.sleep(1)
            
            return results
            
        except Exception as e:
            print(f"Error during batch scraping: {str(e)}")
            return results
            
        finally:
            if self.driver:
                self.driver.quit()
                print("✓ Driver closed")
    
    def save_results(self, results: List[FastProfileData], base_filename: str = None) -> Dict[str, str]:
        """Save results to both JSON and CSV files"""
        if not base_filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_filename = f"linkedin_profiles_{timestamp}"
        
        json_filename = f"{base_filename}.json"
        csv_filename = f"{base_filename}.csv"
        
        # Convert to dictionaries for JSON
        data = [asdict(profile) for profile in results]
        
        # Save JSON file
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        # Save CSV file
        self._save_to_csv(results, csv_filename)
        
        print(f"✓ Results saved to:")
        print(f"  JSON: {json_filename}")
        print(f"  CSV:  {csv_filename}")
        
        return {
            'json': json_filename,
            'csv': csv_filename
        }
    
    def _save_to_csv(self, results: List[FastProfileData], csv_filename: str):
        """Save results to CSV file"""
        if not results:
            return
        
        # Define CSV headers
        headers = [
            'name', 'headline', 'location', 'current_position', 'company',
            'experience', 'education', 'skills', 'profile_url', 'extraction_timestamp'
        ]
        
        with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write headers
            writer.writerow(headers)
            
            # Write data rows
            for profile in results:
                row = [
                    profile.name,
                    profile.headline,
                    profile.location,
                    profile.current_position,
                    profile.company,
                    ' | '.join(profile.experience) if profile.experience else '',
                    ' | '.join(profile.education) if profile.education else '',
                    ', '.join(profile.skills) if profile.skills else '',
                    profile.profile_url,
                    profile.extraction_timestamp
                ]
                writer.writerow(row)
    
    @staticmethod
    def load_urls_from_file(file_path: str) -> List[str]:
        """Load LinkedIn profile URLs from a text file"""
        if not os.path.exists(file_path):
            print(f"❌ Error: File '{file_path}' not found")
            return []
        
        urls = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    
                    # Skip empty lines and comments
                    if not line or line.startswith('#'):
                        continue
                    
                    # Validate LinkedIn URL
                    if 'linkedin.com/in/' in line:
                        urls.append(line)
                    else:
                        print(f"⚠️  Warning: Invalid LinkedIn URL on line {line_num}: {line}")
            
            print(f"✓ Loaded {len(urls)} profile URLs from {file_path}")
            return urls
            
        except Exception as e:
            print(f"❌ Error reading file '{file_path}': {str(e)}")
            return []


def main():
    """Main function for LinkedIn Profile Scraper"""
    print("🚀 Fast LinkedIn Profile Scraper")
    print("=" * 60)
    print("Professional Profile Data Extraction Tool")
    print("=" * 60)
    
    # Get input method
    print("\nChoose input method:")
    print("1. Load URLs from text file")
    print("2. Enter URLs manually")
    
    while True:
        choice = input("\nEnter choice (1 or 2): ").strip()
        if choice in ['1', '2']:
            break
        print("Please enter 1 or 2")
    
    # Get profile URLs
    profile_urls = []
    
    if choice == '1':
        # Load from file
        print("\nFile should contain one LinkedIn profile URL per line")
        print("Example: https://www.linkedin.com/in/username/")
        
        while True:
            file_path = input("\nEnter path to URLs file (or press Enter for 'profile_urls.txt'): ").strip()
            if not file_path:
                file_path = "profile_urls.txt"
            
            profile_urls = FastLinkedInScraper.load_urls_from_file(file_path)
            if profile_urls:
                break
            
            create_file = input(f"\nFile not found. Create sample file '{file_path}'? (y/n): ").lower()
            if create_file == 'y':
                # Create sample file
                sample_urls = [
                    "# LinkedIn Profile URLs - One per line",
                    "# Example:",
                    "https://www.linkedin.com/in/satyanadella/",
                    "https://www.linkedin.com/in/jeffweiner08/",
                    "https://www.linkedin.com/in/richardbranson/"
                ]
                
                with open(file_path, 'w') as f:
                    f.write('\n'.join(sample_urls))
                
                print(f"✓ Sample file created: {file_path}")
                print("Please edit the file with your desired URLs and run the scraper again.")
                return
    
    else:
        # Manual entry
        print("\nEnter LinkedIn profile URLs (one per line)")
        print("Press Enter twice when finished")
        
        while True:
            url = input(f"URL {len(profile_urls) + 1} (or press Enter to finish): ").strip()
            if not url:
                break
            
            if 'linkedin.com/in/' in url:
                profile_urls.append(url)
                print(f"✓ Added: {url}")
            else:
                print("❌ Invalid LinkedIn URL. Please enter a valid LinkedIn profile URL.")
    
    if not profile_urls:
        print("❌ No valid URLs provided. Exiting.")
        return
    
    # Display URLs to be scraped
    print(f"\n📋 Profile URLs to scrape ({len(profile_urls)}):")
    for i, url in enumerate(profile_urls, 1):
        print(f"  {i}. {url}")
    
    # Get credentials
    print(f"\n🔐 LinkedIn Credentials:")
    username = input("LinkedIn Email: ").strip()
    password = input("LinkedIn Password: ").strip()
    
    if not username or not password:
        print("❌ Email and password are required. Exiting.")
        return
    
    # Confirm before starting
    print(f"\n⚡ Ready to scrape {len(profile_urls)} profiles")
    confirm = input("Continue? (y/n): ").lower()
    if confirm != 'y':
        print("Operation cancelled.")
        return
    
    # Create scraper and start scraping
    print(f"\n🤖 Initializing scraper...")
    scraper = FastLinkedInScraper(username, password, headless=False)
    
    # Scrape profiles
    print(f"\n🔄 Starting scraping process...")
    start_time = time.time()
    results = scraper.scrape_multiple_profiles(profile_urls)
    end_time = time.time()
    
    # Display results summary
    print(f"\n" + "=" * 60)
    print("📊 SCRAPING RESULTS SUMMARY")
    print("=" * 60)
    
    total_time = end_time - start_time
    successful = [r for r in results if r.name]
    
    print(f"Total Profiles Processed: {len(results)}")
    print(f"Successful Extractions: {len(successful)}")
    print(f"Failed Extractions: {len(results) - len(successful)}")
    print(f"Success Rate: {(len(successful)/len(results)*100):.1f}%")
    print(f"Total Time: {total_time:.2f} seconds")
    print(f"Average per Profile: {total_time/len(results):.2f} seconds")
    
    # Display successful extractions
    if successful:
        print(f"\n✅ Successfully Extracted Profiles:")
        for i, result in enumerate(successful, 1):
            print(f"\n{i}. {result.name}")
            if result.headline:
                print(f"   📝 {result.headline}")
            if result.location:
                print(f"   📍 {result.location}")
            if result.current_position and result.company:
                print(f"   💼 {result.current_position} at {result.company}")
    
    # Display failed extractions
    failed = [r for r in results if not r.name]
    if failed:
        print(f"\n❌ Failed Extractions:")
        for i, result in enumerate(failed, 1):
            print(f"{i}. {result.profile_url}")
    
    # Save results
    if results:
        print(f"\n💾 Saving results...")
        files = scraper.save_results(results)
        
        print(f"\n🎉 Scraping completed successfully!")
        print(f"📁 Output files:")
        print(f"   📄 JSON: {files['json']}")
        print(f"   📊 CSV:  {files['csv']}")
    else:
        print(f"\n❌ No results to save.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n⚠️  Scraping interrupted by user. Exiting...")
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        print("Please check your internet connection and LinkedIn credentials.")