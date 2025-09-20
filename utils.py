import os
import shutil
import tempfile
from datetime import datetime, timedelta

# Suspicious site keywords(put whatever you want here)
SUSPICIOUS_KEYWORDS = ["torrent", "adult", "hack", "crack", "illegal", "pirate"]

def copy_to_temp(db_path):
    """Copy DB to a temp file to avoid locks."""
    if not os.path.exists(db_path):
        return None
    temp_db = os.path.join(tempfile.gettempdir(), os.path.basename(db_path))
    shutil.copy2(db_path, temp_db)
    return temp_db

def is_suspicious(url):
    """Check if URL contains suspicious keywords."""
    return any(keyword in url.lower() for keyword in SUSPICIOUS_KEYWORDS)

def convert_chrome_time(chrome_time):
    """Convert Chrome timestamp to readable format."""
    if chrome_time:
        return (datetime(1601, 1, 1) + timedelta(microseconds=chrome_time)).strftime("%Y-%m-%d %H:%M:%S")
    return ""

def convert_firefox_time(firefox_time):
    """Convert Firefox timestamp to readable format."""
    if firefox_time:
        return (datetime(1970, 1, 1) + timedelta(microseconds=firefox_time)).strftime("%Y-%m-%d %H:%M:%S")
    return ""