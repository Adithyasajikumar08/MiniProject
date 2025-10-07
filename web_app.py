#!/usr/bin/env python3
"""
Web interface for the Phishing Detection Tool
Provides a user-friendly web interface for URL analysis.
"""

from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import json
from phish_detector import PhishDetector
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Initialize the phishing detector
detector = PhishDetector()

@app.route('/')
def index():
    """Main page with URL input form."""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_url():
    """Analyze a single URL."""
    try:
        url = request.form.get('url', '').strip()
        
        if not url:
            flash('Please enter a URL to analyze.', 'error')
            return redirect(url_for('index'))
        
        # Analyze the URL
        results = detector.analyze_url(url)
        
        # Store results in session for display
        return render_template('results.html', results=results)
        
    except Exception as e:
        flash(f'Error analyzing URL: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for URL analysis."""
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        results = detector.analyze_url(url)
        return jsonify(results)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/batch', methods=['POST'])
def api_batch_analyze():
    """API endpoint for batch URL analysis."""
    try:
        data = request.get_json()
        urls = data.get('urls', [])
        
        if not urls or not isinstance(urls, list):
            return jsonify({'error': 'URLs list is required'}), 400
        
        results = detector.batch_analyze(urls)
        return jsonify({'results': results})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/about')
def about():
    """About page with information about the tool."""
    return render_template('about.html')

@app.route('/examples')
def examples():
    """Examples page with sample URLs for testing."""
    sample_urls = [
        {
            'url': 'https://www.google.com',
            'description': 'Legitimate website (Google)',
            'expected_risk': 'SAFE'
        },
        {
            'url': 'https://g00gle.com',
            'description': 'Potential typosquatting (Google)',
            'expected_risk': 'HIGH'
        },
        {
            'url': 'https://bit.ly/abc123',
            'description': 'URL shortening service',
            'expected_risk': 'MEDIUM'
        },
        {
            'url': 'https://192.168.1.1',
            'description': 'IP address instead of domain',
            'expected_risk': 'HIGH'
        },
        {
            'url': 'https://secure-paypal-verification.tk',
            'description': 'Suspicious domain with suspicious TLD',
            'expected_risk': 'CRITICAL'
        }
    ]
    return render_template('examples.html', sample_urls=sample_urls)

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    # Get port from environment variable (for deployment platforms)
    port = int(os.environ.get('PORT', 5000))
    
    # Run in debug mode only for local development
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    app.run(debug=debug_mode, host='0.0.0.0', port=port)

