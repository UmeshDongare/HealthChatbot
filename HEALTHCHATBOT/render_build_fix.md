# Fix for Render Deployment Error

## Problem: "Could not open requirements file: requirements.txt"

This error happens when:
1. File not committed to Git
2. File not in root directory
3. Encoding issues

## Solution:

### Step 1: Verify File Exists
```bash
# Check file is in your project root
ls requirements.txt
cat requirements.txt
```

### Step 2: Ensure File is Committed to Git
```bash
git status                    # Check if requirements.txt is tracked
git add requirements.txt      # Add if not tracked
git commit -m "Add requirements.txt"
git push
```

### Step 3: Verify File Format
The file should be:
- Named exactly: `requirements.txt` (lowercase, no spaces)
- Located in the root directory (same level as app.py)
- UTF-8 encoding
- Each dependency on a new line
- No empty lines at the end

### Step 4: In Render Dashboard

1. Go to your Render service settings
2. Check "Build Command":
   ```
   pip install -r requirements.txt
   ```
3. Check "Root Directory" is empty or set to: `/`
4. Make sure the file path is correct in build logs

### Step 5: Alternative Build Command

If still having issues, use absolute path:
```
pip install -r ./requirements.txt
```

Or install individually:
```
pip install Flask>=3.0.0 && pip install pandas>=2.0.0 && pip install gunicorn>=21.2.0
```

## Current requirements.txt Contents:
```
Flask>=3.0.0
pandas>=2.0.0
gunicorn>=21.2.0
Werkzeug>=3.0.0
```

Make sure this is committed and pushed to your GitHub repository!

