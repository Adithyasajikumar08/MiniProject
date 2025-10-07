#!/usr/bin/env python3
"""
Intelligent Phishing Detection Tool
Analyzes URLs to detect potential phishing attempts using multiple detection methods.
"""

import re
import urllib.parse
import socket
import requests
import whois
import tldextract
from datetime import datetime, timedelta
import json
import warnings
from typing import Dict, List, Tuple, Optional
import logging

# Optional imports for advanced features
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    pd = None

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False
    np = None

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class PhishDetector:
    """
    Main class for phishing detection with multiple analysis methods.
    """
    
    def __init__(self):
        self.suspicious_keywords = [
            'secure', 'update', 'verify', 'confirm', 'account', 'login',
            'password', 'bank', 'paypal', 'amazon', 'google', 'microsoft',
            'apple', 'facebook', 'twitter', 'instagram', 'linkedin'
        ]
        
        self.url_shorteners = [
            'bit.ly', 'tinyurl.com', 'goo.gl', 't.co', 'ow.ly', 'is.gd',
            'short.link', 'tiny.cc', 'shorturl.at', 'rebrand.ly'
        ]
        
        self.suspicious_tlds = [
            '.tk', '.ml', '.ga', '.cf', '.click', '.download', '.review'
        ]
        
        self.suspicious_patterns = [
            r'\d+\.\d+\.\d+\.\d+',  # IP addresses
            r'[a-zA-Z0-9-]+\.tk',   # .tk domains
            r'[a-zA-Z0-9-]+\.ml',   # .ml domains
            r'[a-zA-Z0-9-]+\.ga',   # .ga domains
            r'[a-zA-Z0-9-]+\.cf',   # .cf domains
        ]
    
    def analyze_url(self, url: str) -> Dict:
        """
        Main method to analyze a URL for phishing indicators.
        
        Args:
            url (str): The URL to analyze
            
        Returns:
            Dict: Analysis results with risk score and details
        """
        try:
            # Normalize URL
            normalized_url = self._normalize_url(url)
            
            # Parse URL components
            parsed = urllib.parse.urlparse(normalized_url)
            
            # Initialize results
            results = {
                'url': url,
                'normalized_url': normalized_url,
                'domain': parsed.netloc,
                'risk_score': 0,
                'risk_level': 'LOW',
                'warnings': [],
                'details': {},
                'timestamp': datetime.now().isoformat()
            }
            
            # Run all detection methods
            self._check_url_structure(results, parsed)
            self._check_suspicious_domain(results, parsed)
            self._check_url_shortening(results, parsed)
            self._check_suspicious_patterns(results, url)
            self._check_typosquatting(results, parsed)
            self._check_ssl_certificate(results, normalized_url)
            self._check_domain_age(results, parsed.netloc)
            self._check_suspicious_keywords(results, url)
            
            # Calculate final risk score and level
            self._calculate_risk_level(results)
            
            return results
            
        except Exception as e:
            logger.error(f"Error analyzing URL {url}: {str(e)}")
            return {
                'url': url,
                'error': str(e),
                'risk_score': 100,
                'risk_level': 'ERROR',
                'timestamp': datetime.now().isoformat()
            }
    
    def _normalize_url(self, url: str) -> str:
        """Normalize URL for consistent analysis."""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # Remove trailing slash and normalize
        url = url.rstrip('/')
        return url
    
    def _check_url_structure(self, results: Dict, parsed) -> None:
        """Check for suspicious URL structure patterns."""
        warnings = []
        
        # Check for excessive subdomains
        subdomains = parsed.netloc.split('.')
        if len(subdomains) > 4:
            warnings.append(f"Excessive subdomains detected: {len(subdomains)}")
            results['risk_score'] += 20
        
        # Check for suspicious characters
        if re.search(r'[^\w\.-]', parsed.netloc):
            warnings.append("Suspicious characters in domain")
            results['risk_score'] += 15
        
        # Check for very long domain names
        if len(parsed.netloc) > 50:
            warnings.append("Unusually long domain name")
            results['risk_score'] += 10
        
        results['warnings'].extend(warnings)
        results['details']['url_structure'] = {
            'subdomain_count': len(subdomains),
            'domain_length': len(parsed.netloc),
            'has_suspicious_chars': bool(re.search(r'[^\w\.-]', parsed.netloc))
        }
    
    def _check_suspicious_domain(self, results: Dict, parsed) -> None:
        """Check for suspicious domain characteristics."""
        domain = parsed.netloc.lower()
        warnings = []
        
        # Check for suspicious TLDs
        tld = tldextract.extract(domain).suffix
        if tld in self.suspicious_tlds:
            warnings.append(f"Suspicious TLD detected: {tld}")
            results['risk_score'] += 25
        
        # Check for IP addresses
        if re.match(r'\d+\.\d+\.\d+\.\d+', domain):
            warnings.append("IP address used instead of domain name")
            results['risk_score'] += 30
        
        # Check for homograph attacks (basic detection)
        suspicious_chars = ['xn--', 'xn-']
        for char in suspicious_chars:
            if char in domain:
                warnings.append("Potential homograph attack detected")
                results['risk_score'] += 35
                break
        
        results['warnings'].extend(warnings)
        results['details']['domain_analysis'] = {
            'tld': tld,
            'is_ip_address': bool(re.match(r'\d+\.\d+\.\d+\.\d+', domain)),
            'has_homograph': any(char in domain for char in suspicious_chars)
        }
    
    def _check_url_shortening(self, results: Dict, parsed) -> None:
        """Check if URL uses shortening services."""
        domain = parsed.netloc.lower()
        
        if domain in self.url_shorteners:
            results['warnings'].append("URL shortening service detected")
            results['risk_score'] += 15
            results['details']['url_shortening'] = {
                'is_shortened': True,
                'service': domain
            }
        else:
            results['details']['url_shortening'] = {
                'is_shortened': False
            }
    
    def _check_suspicious_patterns(self, results: Dict, url: str) -> None:
        """Check for suspicious patterns in the URL."""
        warnings = []
        
        for pattern in self.suspicious_patterns:
            if re.search(pattern, url, re.IGNORECASE):
                warnings.append(f"Suspicious pattern detected: {pattern}")
                results['risk_score'] += 20
        
        # Check for excessive special characters
        special_char_count = len(re.findall(r'[^\w\.-]', url))
        if special_char_count > 10:
            warnings.append("Excessive special characters in URL")
            results['risk_score'] += 15
        
        results['warnings'].extend(warnings)
        results['details']['pattern_analysis'] = {
            'special_char_count': special_char_count,
            'suspicious_patterns_found': len([p for p in self.suspicious_patterns if re.search(p, url, re.IGNORECASE)])
        }
    
    def _check_typosquatting(self, results: Dict, parsed) -> None:
        """Basic typosquatting detection."""
        domain = parsed.netloc.lower()
        warnings = []
        
        # Common typosquatting techniques
        typosquatting_patterns = [
            r'[a-z]+\d+[a-z]+',  # Mixed letters and numbers
            r'[a-z]+-[a-z]+',    # Hyphenated domains
            r'[a-z]+[a-z]{2,3}[a-z]+',  # Extra characters
        ]
        
        for pattern in typosquatting_patterns:
            if re.search(pattern, domain):
                warnings.append("Potential typosquatting detected")
                results['risk_score'] += 25
                break
        
        results['warnings'].extend(warnings)
        results['details']['typosquatting'] = {
            'patterns_detected': len([p for p in typosquatting_patterns if re.search(p, domain)])
        }
    
    def _check_ssl_certificate(self, results: Dict, url: str) -> None:
        """Check SSL certificate validity."""
        try:
            import ssl
            from urllib.parse import urlparse
            
            parsed_url = urlparse(url)
            hostname = parsed_url.hostname
            port = parsed_url.port or (443 if parsed_url.scheme == 'https' else 80)
            
            if parsed_url.scheme == 'https':
                context = ssl.create_default_context()
                with socket.create_connection((hostname, port), timeout=10) as sock:
                    with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                        cert = ssock.getpeercert()
                        
                        # Check certificate validity
                        not_after = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                        if not_after < datetime.now():
                            results['warnings'].append("SSL certificate expired")
                            results['risk_score'] += 30
                        
                        # Check if certificate is self-signed
                        issuer = cert.get('issuer', {})
                        if any('self' in str(issuer).lower() for _ in [1]):
                            results['warnings'].append("Self-signed SSL certificate")
                            results['risk_score'] += 20
                        
                        results['details']['ssl_certificate'] = {
                            'valid': True,
                            'expires': not_after.isoformat(),
                            'issuer': issuer
                        }
            else:
                results['warnings'].append("No HTTPS encryption")
                results['risk_score'] += 25
                results['details']['ssl_certificate'] = {
                    'valid': False,
                    'reason': 'No HTTPS'
                }
                
        except Exception as e:
            results['warnings'].append(f"SSL certificate check failed: {str(e)}")
            results['risk_score'] += 15
            results['details']['ssl_certificate'] = {
                'valid': False,
                'error': str(e)
            }
    
    def _check_domain_age(self, results: Dict, domain: str) -> None:
        """Check domain age and registration details."""
        try:
            domain_info = whois.whois(domain)
            
            if domain_info.creation_date:
                if isinstance(domain_info.creation_date, list):
                    creation_date = domain_info.creation_date[0]
                else:
                    creation_date = domain_info.creation_date
                
                age_days = (datetime.now() - creation_date).days
                
                if age_days < 30:
                    results['warnings'].append("Very new domain (less than 30 days old)")
                    results['risk_score'] += 20
                elif age_days < 90:
                    results['warnings'].append("New domain (less than 90 days old)")
                    results['risk_score'] += 10
                
                results['details']['domain_age'] = {
                    'age_days': age_days,
                    'creation_date': creation_date.isoformat(),
                    'registrar': domain_info.registrar
                }
            else:
                results['warnings'].append("Could not determine domain age")
                results['risk_score'] += 5
                
        except Exception as e:
            results['warnings'].append(f"Domain age check failed: {str(e)}")
            results['details']['domain_age'] = {
                'error': str(e)
            }
    
    def _check_suspicious_keywords(self, results: Dict, url: str) -> None:
        """Check for suspicious keywords in URL."""
        url_lower = url.lower()
        found_keywords = []
        
        for keyword in self.suspicious_keywords:
            if keyword in url_lower:
                found_keywords.append(keyword)
        
        if found_keywords:
            results['warnings'].append(f"Suspicious keywords found: {', '.join(found_keywords)}")
            results['risk_score'] += len(found_keywords) * 5
        
        results['details']['keyword_analysis'] = {
            'keywords_found': found_keywords,
            'keyword_count': len(found_keywords)
        }
    
    def _calculate_risk_level(self, results: Dict) -> None:
        """Calculate final risk level based on score."""
        score = results['risk_score']
        
        if score >= 80:
            results['risk_level'] = 'CRITICAL'
        elif score >= 60:
            results['risk_level'] = 'HIGH'
        elif score >= 40:
            results['risk_level'] = 'MEDIUM'
        elif score >= 20:
            results['risk_level'] = 'LOW'
        else:
            results['risk_level'] = 'SAFE'
    
    def batch_analyze(self, urls: List[str]) -> List[Dict]:
        """Analyze multiple URLs in batch."""
        results = []
        for url in urls:
            results.append(self.analyze_url(url))
        return results
    
    def generate_report(self, results: Dict) -> str:
        """Generate a human-readable report."""
        report = f"""
PHISHING DETECTION REPORT
========================
URL: {results['url']}
Risk Level: {results['risk_level']}
Risk Score: {results['risk_score']}/100
Analysis Time: {results['timestamp']}

WARNINGS:
"""
        if results['warnings']:
            for warning in results['warnings']:
                report += f"• {warning}\n"
        else:
            report += "• No warnings detected\n"
        
        report += f"\nDETAILS:\n"
        for key, value in results['details'].items():
            report += f"{key.replace('_', ' ').title()}: {value}\n"
        
        return report


def main():
    """Main function for CLI usage."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python phish_detector.py <URL>")
        print("Example: python phish_detector.py https://example.com")
        sys.exit(1)
    
    url = sys.argv[1]
    detector = PhishDetector()
    
    print(f"Analyzing URL: {url}")
    print("=" * 50)
    
    results = detector.analyze_url(url)
    report = detector.generate_report(results)
    print(report)
    
    # Color-coded output
    risk_level = results['risk_level']
    if risk_level in ['CRITICAL', 'HIGH']:
        print(f"\n🚨 WARNING: This URL appears to be {risk_level} risk!")
    elif risk_level == 'MEDIUM':
        print(f"\n⚠️  CAUTION: This URL has {risk_level} risk level.")
    elif risk_level == 'LOW':
        print(f"\n✅ This URL appears to be relatively safe ({risk_level} risk).")
    else:
        print(f"\n✅ This URL appears to be safe ({risk_level} risk).")


if __name__ == "__main__":
    main()
