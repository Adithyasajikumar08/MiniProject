#!/usr/bin/env python3
"""
Simple test script for PhishHunt
Tests basic functionality without complex test framework.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_basic_functionality():
    """Test basic PhishHunt functionality."""
    print("Testing PhishHunt Basic Functionality")
    print("=" * 40)
    
    try:
        # Test 1: Import the detector
        print("1. Testing import...")
        from phish_detector import PhishDetector
        print("   ✓ PhishDetector imported successfully")
        
        # Test 2: Create detector instance
        print("2. Testing detector creation...")
        detector = PhishDetector()
        print("   ✓ Detector created successfully")
        
        # Test 3: Analyze a safe URL
        print("3. Testing safe URL analysis...")
        result = detector.analyze_url('https://www.google.com')
        print(f"   ✓ Safe URL analyzed: {result['risk_level']} risk ({result['risk_score']}/100)")
        
        # Test 4: Analyze a suspicious URL
        print("4. Testing suspicious URL analysis...")
        result = detector.analyze_url('https://g00gle.com')
        print(f"   ✓ Suspicious URL analyzed: {result['risk_level']} risk ({result['risk_score']}/100)")
        
        # Test 5: Test batch analysis
        print("5. Testing batch analysis...")
        urls = ['https://www.google.com', 'https://g00gle.com']
        results = detector.batch_analyze(urls)
        print(f"   ✓ Batch analysis completed: {len(results)} URLs analyzed")
        
        # Test 6: Test report generation
        print("6. Testing report generation...")
        result = detector.analyze_url('https://www.google.com')
        report = detector.generate_report(result)
        print(f"   ✓ Report generated: {len(report)} characters")
        
        print("\n" + "=" * 40)
        print("✓ ALL TESTS PASSED!")
        print("PhishHunt is working correctly.")
        return True
        
    except Exception as e:
        print(f"\n✗ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_web_imports():
    """Test web application imports."""
    print("\nTesting Web Application Imports")
    print("=" * 40)
    
    try:
        # Test Flask import
        print("1. Testing Flask import...")
        import flask
        print(f"   ✓ Flask imported: version {flask.__version__}")
        
        # Test other web dependencies
        print("2. Testing other web dependencies...")
        import requests
        print(f"   ✓ Requests imported: version {requests.__version__}")
        
        import tldextract
        print(f"   ✓ tldextract imported: version {tldextract.__version__}")
        
        import whois
        print("   ✓ python-whois imported")
        
        import cryptography
        print(f"   ✓ Cryptography imported: version {cryptography.__version__}")
        
        print("\n✓ ALL WEB IMPORTS SUCCESSFUL!")
        return True
        
    except Exception as e:
        print(f"\n✗ WEB IMPORT FAILED: {str(e)}")
        return False

def main():
    """Run all tests."""
    print("PhishHunt Simple Test Suite")
    print("=" * 50)
    
    # Test basic functionality
    basic_success = test_basic_functionality()
    
    # Test web imports
    web_success = test_web_imports()
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    print(f"Basic Functionality: {'✓ PASS' if basic_success else '✗ FAIL'}")
    print(f"Web Dependencies: {'✓ PASS' if web_success else '✗ FAIL'}")
    
    if basic_success and web_success:
        print("\n🎉 ALL TESTS PASSED! PhishHunt is ready to use.")
        print("\nTo start using PhishHunt:")
        print("  python run.py --url https://example.com")
        print("  python run.py --web")
        return 0
    else:
        print("\n❌ Some tests failed. Please check the error messages above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())

