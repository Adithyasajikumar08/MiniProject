# PhishHunt Windows Installation Guide

## Quick Fix for Pandas Error

The error you're encountering is common on Windows when installing pandas. Here are several solutions:

## Solution 1: Use Minimal Requirements (Recommended)

The PhishHunt tool doesn't actually need pandas for its core functionality. Use the minimal requirements:

```bash
pip install -r requirements-minimal.txt
```

## Solution 2: Install Pre-compiled Packages

```bash
# Install from conda-forge (if you have conda)
conda install pandas numpy

# Or use pre-compiled wheels
pip install --only-binary=all pandas numpy
```

## Solution 3: Use Specific Versions

```bash
# Install older, more stable versions
pip install pandas==1.5.3 numpy==1.24.3
```

## Solution 4: Install Visual Studio Build Tools

If you want to compile from source:

1. Download and install "Microsoft C++ Build Tools"
2. Install "Windows 10/11 SDK"
3. Then run: `pip install -r requirements.txt`

## Solution 5: Use Conda Environment

```bash
# Create conda environment
conda create -n phishhunt python=3.9
conda activate phishhunt

# Install packages
conda install pandas numpy scikit-learn
pip install -r requirements-minimal.txt
```

## Recommended Installation Steps

1. **Use the minimal requirements** (no pandas needed):
   ```bash
   pip install -r requirements-minimal.txt
   ```

2. **Test the installation**:
   ```bash
   python run.py --test
   ```

3. **Run the web interface**:
   ```bash
   python run.py --web
   ```

## Why This Works

The PhishHunt tool's core functionality doesn't require pandas or numpy. These were included for potential future machine learning features, but the current implementation works perfectly without them.

## Alternative: Install Only What You Need

If you want to be very specific:

```bash
pip install Flask requests tldextract python-whois cryptography python-dateutil pytz
```

## Troubleshooting

### If you still get errors:

1. **Update pip**:
   ```bash
   python -m pip install --upgrade pip
   ```

2. **Use a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements-minimal.txt
   ```

3. **Clear pip cache**:
   ```bash
   pip cache purge
   pip install -r requirements-minimal.txt
   ```

### If you need pandas later:

```bash
# Try installing from conda-forge
conda install -c conda-forge pandas

# Or use a different Python version
# Download Python 3.9 from python.org and try again
```

## Verification

After installation, verify everything works:

```bash
# Test the core functionality
python run.py --url https://www.google.com

# Test the web interface
python run.py --web
```

The tool should work perfectly without pandas!

