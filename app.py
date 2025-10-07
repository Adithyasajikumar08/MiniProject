#!/usr/bin/env python3
"""
PhishHunt Web Application - Production Entry Point
Optimized for deployment platforms like Heroku, Railway, etc.
"""

import os
from web_app import app

if __name__ == '__main__':
    # Get port from environment variable (for Heroku, Railway, etc.)
    port = int(os.environ.get('PORT', 5000))
    
    # Run the application
    app.run(
        host='0.0.0.0',
        port=port,
        debug=False  # Set to False for production
    )
