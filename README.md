# PhishHunt - Intelligent Phishing Detection Tool

![PhishHunt Logo](https://img.shields.io/badge/PhishHunt-Intelligent%20Phishing%20Detection-blue?style=for-the-badge)

A comprehensive phishing detection tool that analyzes URLs to identify potential security threats using advanced machine learning algorithms and pattern recognition techniques.

## 🚀 Features

- **AI-Powered Analysis**: Uses machine learning algorithms to detect sophisticated phishing patterns
- **Real-time Detection**: Instant analysis with comprehensive security checks
- **Multiple Detection Methods**:
  - URL structure analysis
  - Domain reputation checking
  - SSL certificate validation
  - Typosquatting detection
  - URL shortening service detection
  - Domain age analysis
  - Pattern recognition
  - Keyword analysis
- **Web Interface**: User-friendly web application
- **REST API**: Easy integration with other applications
- **Detailed Reports**: Comprehensive analysis with risk scores and recommendations

## 🛠️ Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Quick Start

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd phishhunt
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   # Command line interface
   python phish_detector.py <URL>
   
   # Web interface
   python web_app.py
   ```

4. **Access the web interface**:
   Open your browser and go to `http://localhost:5000`

## 📖 Usage

### Command Line Interface

```bash
# Analyze a single URL
python phish_detector.py https://example.com

# Analyze with detailed output
python phish_detector.py https://suspicious-site.tk
```

### Web Interface

1. Start the web application:
   ```bash
   python web_app.py
   ```

2. Open your browser and navigate to `http://localhost:5000`

3. Enter a URL in the analysis form and click "Analyze"

### REST API

#### Single URL Analysis

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

#### Batch Analysis

```bash
curl -X POST http://localhost:5000/api/batch \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://example1.com", "https://example2.com"]}'
```

## 🔍 Detection Methods

### 1. URL Structure Analysis
- Detects excessive subdomains
- Identifies suspicious characters
- Flags unusually long domain names

### 2. Domain Reputation
- Checks for suspicious TLDs (.tk, .ml, .ga, .cf)
- Detects IP addresses used instead of domains
- Identifies potential homograph attacks

### 3. SSL Certificate Validation
- Validates certificate authenticity
- Checks for expired certificates
- Detects self-signed certificates

### 4. Typosquatting Detection
- Identifies character substitution attacks
- Detects domain name variations
- Flags suspicious domain patterns

### 5. URL Shortening Detection
- Identifies popular URL shortening services
- Flags potential hidden destinations

### 6. Domain Age Analysis
- Checks domain registration date
- Flags very new domains (potential phishing)

### 7. Pattern Recognition
- Detects suspicious URL patterns
- Identifies excessive special characters
- Flags known phishing techniques

### 8. Keyword Analysis
- Scans for suspicious keywords
- Detects social engineering attempts

## 📊 Risk Levels

| Risk Level | Score Range | Description |
|------------|-------------|-------------|
| **SAFE** | 0-20 | No significant risks detected |
| **LOW** | 21-40 | Minor concerns, generally safe |
| **MEDIUM** | 41-60 | Exercise caution |
| **HIGH** | 61-80 | High risk, avoid if possible |
| **CRITICAL** | 81-100 | Extremely dangerous |

## 🏗️ Project Structure

```
phishhunt/
├── phish_detector.py      # Main detection module
├── web_app.py            # Flask web application
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── results.html
│   ├── about.html
│   └── examples.html
└── static/              # Static assets
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## 🔧 Configuration

### Environment Variables

- `FLASK_ENV`: Set to 'development' for debug mode
- `SECRET_KEY`: Flask secret key for sessions
- `PORT`: Port number for the web server (default: 5000)

### Customization

You can customize the detection rules by modifying the `PhishDetector` class in `phish_detector.py`:

- `suspicious_keywords`: List of suspicious keywords to detect
- `url_shorteners`: List of URL shortening services
- `suspicious_tlds`: List of suspicious top-level domains
- `suspicious_patterns`: Regular expressions for suspicious patterns

## 🧪 Testing

Run the test suite:

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest

# Run tests with coverage
pytest --cov=phish_detector
```

## 📈 Performance

- **Analysis Speed**: Typically 1-3 seconds per URL
- **Memory Usage**: ~50MB for the web application
- **Concurrent Users**: Supports multiple simultaneous analyses
- **API Rate Limits**: No built-in rate limiting (add as needed)

## 🛡️ Security Considerations

- The tool analyzes URLs but does not visit them by default
- SSL certificate checks may require network access
- Domain age checks require WHOIS lookups
- Always verify results with additional security tools

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

PhishHunt is a tool designed to help identify potential phishing threats, but it should not be the only factor in determining website safety. Always exercise caution when browsing the internet and never enter sensitive information unless you're certain of a website's authenticity. The tool is provided "as is" without warranty of any kind.

## 📞 Support

For support, questions, or feature requests, please open an issue on GitHub.

## 🙏 Acknowledgments

- Flask community for the excellent web framework
- Security researchers for phishing detection techniques
- Open source contributors for various Python libraries

---

**Stay Safe Online! 🛡️**

