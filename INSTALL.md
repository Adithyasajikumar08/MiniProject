# PhishHunt Installation Guide

## Quick Start

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   # Command line interface
   python run.py --url https://example.com
   
   # Web interface
   python run.py --web
   
   # Run examples
   python run.py --examples
   
   # Run tests
   python run.py --test
   ```

## Detailed Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Internet connection (for domain lookups and SSL checks)

### Step-by-Step Installation

1. **Clone or Download the Project**:
   ```bash
   # If using git
   git clone <repository-url>
   cd phishhunt
   
   # Or download and extract the ZIP file
   ```

2. **Create a Virtual Environment (Recommended)**:
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Installation**:
   ```bash
   python run.py --test
   ```

## Usage Examples

### Command Line Interface

```bash
# Analyze a single URL
python run.py --url https://www.google.com

# Analyze a suspicious URL
python run.py --url https://g00gle.com

# Direct usage with phish_detector.py
python phish_detector.py https://example.com
```

### Web Interface

```bash
# Start the web server
python run.py --web

# Or directly
python web_app.py
```

Then open your browser and go to: `http://localhost:5000`

### API Usage

```python
from phish_detector import PhishDetector

detector = PhishDetector()
result = detector.analyze_url('https://example.com')
print(f"Risk Level: {result['risk_level']}")
print(f"Risk Score: {result['risk_score']}/100")
```

## Troubleshooting

### Common Issues

1. **Import Errors**:
   ```
   ModuleNotFoundError: No module named 'requests'
   ```
   **Solution**: Run `pip install -r requirements.txt`

2. **SSL Certificate Errors**:
   ```
   SSL: CERTIFICATE_VERIFY_FAILED
   ```
   **Solution**: Update your certificates or run with `--trusted-host` flag

3. **Permission Errors**:
   ```
   PermissionError: [Errno 13] Permission denied
   ```
   **Solution**: Run with appropriate permissions or use a virtual environment

4. **Port Already in Use**:
   ```
   OSError: [Errno 48] Address already in use
   ```
   **Solution**: Change the port in `web_app.py` or kill the process using the port

### Performance Issues

- **Slow Analysis**: Some checks require network access (SSL, WHOIS)
- **Memory Usage**: The tool uses ~50MB of RAM
- **Concurrent Users**: No built-in rate limiting

### Security Considerations

- The tool analyzes URLs but doesn't visit them by default
- SSL certificate checks require network access
- Domain age checks require WHOIS lookups
- Always verify results with additional security tools

## Development Setup

### For Developers

1. **Install Development Dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install pytest pytest-cov black flake8
   ```

2. **Run Tests**:
   ```bash
   python run.py --test
   # or
   pytest test_phish_detector.py -v
   ```

3. **Code Formatting**:
   ```bash
   black phish_detector.py web_app.py
   flake8 phish_detector.py web_app.py
   ```

4. **Run Examples**:
   ```bash
   python run.py --examples
   ```

## Configuration

### Environment Variables

- `FLASK_ENV`: Set to 'development' for debug mode
- `SECRET_KEY`: Flask secret key for sessions
- `PORT`: Port number for the web server (default: 5000)

### Customization

Edit `phish_detector.py` to customize detection rules:

```python
# Add custom suspicious keywords
detector.suspicious_keywords.extend(['crypto', 'bitcoin'])

# Add custom suspicious TLDs
detector.suspicious_tlds.extend(['.click', '.download'])

# Add custom patterns
detector.suspicious_patterns.extend([r'pattern1', r'pattern2'])
```

## Production Deployment

### Using Gunicorn

```bash
# Install gunicorn
pip install gunicorn

# Run the application
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

### Using Docker (Optional)

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["python", "web_app.py"]
```

Build and run:

```bash
docker build -t phishhunt .
docker run -p 5000:5000 phishhunt
```

## Support

For issues, questions, or feature requests:

1. Check the troubleshooting section above
2. Run the test suite to verify installation
3. Check the examples for usage patterns
4. Open an issue on GitHub (if applicable)

## License

This project is licensed under the MIT License. See the LICENSE file for details.

