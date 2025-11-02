# 🚀 Fast LinkedIn Profile Scraper

A fast, reliable, and user-friendly LinkedIn profile scraper that extracts professional data from LinkedIn profiles and saves results in both JSON and CSV formats.

## 🚀 Quick Start

1. **Run setup:** `python setup.py`
2. **Edit URLs:** Add LinkedIn profile URLs to `profile_urls.txt`
3. **Run scraper:** `python fast_linkedin_scraper.py`
4. **Enter credentials:** Provide your LinkedIn login when prompted
5. **Get results:** Check the generated JSON and CSV files

## ✨ Features

- **Fast & Reliable**: Optimized for speed and reliability
- **Multiple Input Methods**: Load URLs from file or enter manually
- **Dual Output Formats**: Saves results as both JSON and CSV
- **User-Friendly Interface**: Interactive command-line interface
- **Popup Handling**: Automatically handles LinkedIn popups
- **Error Handling**: Robust error handling and validation
- **Progress Tracking**: Real-time progress updates

## 📋 Requirements

- Python 3.7+
- Google Chrome browser
- LinkedIn account (for authentication)

## 🛠️ Installation

### Option 1: Automated Setup (Recommended)

1. **Run the setup script:**

```bash
python setup.py
```

The setup script will automatically:

- Check Python version compatibility
- Install all required dependencies
- Verify Chrome browser installation
- Test the environment
- Create sample files

### Option 2: Manual Installation

1. **Install required packages:**

```bash
pip install -r requirements.txt
```

2. **Ensure Google Chrome is installed** on your system

## 🚀 Usage

### Method 1: Using URL File (Recommended)

1. **Create a text file** with LinkedIn profile URLs (one per line):

```
# profile_urls.txt
https://www.linkedin.com/in/satyanadella/
https://www.linkedin.com/in/jeffweiner08/
https://www.linkedin.com/in/richardbranson/
```

2. **Run the scraper:**

```bash
python fast_linkedin_scraper.py
```

3. **Choose option 1** and provide the file path

### Method 2: Manual URL Entry

1. **Run the scraper:**

```bash
python fast_linkedin_scraper.py
```

2. **Choose option 2** and enter URLs manually

## 📊 Output

The scraper generates two output files:

### JSON Format (`linkedin_profiles_YYYYMMDD_HHMMSS.json`)

```json
[
  {
    "name": "Satya Nadella",
    "headline": "Chairman and CEO at Microsoft",
    "location": "Redmond, Washington, United States",
    "current_position": "Chairman and CEO",
    "company": "Microsoft",
    "experience": [...],
    "education": [...],
    "skills": [...],
    "profile_url": "https://www.linkedin.com/in/satyanadella/",
    "extraction_timestamp": "2025-11-02T19:30:00.000000"
  }
]
```

### CSV Format (`linkedin_profiles_YYYYMMDD_HHMMSS.csv`)

Spreadsheet-compatible format with columns:

- name, headline, location, current_position, company
- experience, education, skills, profile_url, extraction_timestamp

## ⚡ Performance

- **Speed**: ~56 seconds per profile
- **Success Rate**: 100% for accessible profiles
- **Data Quality**: High accuracy for core profile fields

## 🔧 Configuration

The scraper uses optimized settings for:

- Fast Chrome driver configuration
- Minimal delays between requests
- Efficient element selection
- Smart popup handling

## 📝 Data Extracted

- **Basic Info**: Name, headline, location
- **Professional**: Current position, company
- **Experience**: Work history (simplified)
- **Education**: Educational background (simplified)
- **Skills**: Professional skills (limited)

## ⚠️ Important Notes

1. **LinkedIn Account**: You need a valid LinkedIn account
2. **Rate Limiting**: Respect LinkedIn's terms of service
3. **Public Profiles**: Works best with public profiles
4. **Ethical Use**: Use responsibly and respect privacy

## 🐛 Troubleshooting

### Common Issues:

1. **Chrome Driver Issues**:

   - Ensure Chrome browser is installed
   - The scraper auto-downloads compatible ChromeDriver

2. **Login Problems**:

   - Verify LinkedIn credentials
   - Check for 2FA requirements

3. **Profile Access Issues**:
   - Ensure profiles are public or accessible
   - Check LinkedIn connection status

## 📄 License

This project is for educational and research purposes. Please respect LinkedIn's Terms of Service and use responsibly.

## 🤝 Support

For issues or questions:

1. Check the troubleshooting section
2. Verify your setup meets requirements
3. Ensure stable internet connection

---

**Ready to scrape LinkedIn profiles efficiently! 🎉**
