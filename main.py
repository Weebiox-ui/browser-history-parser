from parsers import parse_chrome, parse_firefox
import os

def get_chrome_db():
    return os.path.expanduser("~\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\History")

def get_firefox_db():
    profiles_dir = os.path.expanduser("~\\AppData\\Roaming\\Mozilla\\Firefox\\Profiles")
    if os.path.exists(profiles_dir):
        profiles = [f for f in os.listdir(profiles_dir) if os.path.isdir(os.path.join(profiles_dir, f))]
        if profiles:
            return os.path.join(profiles_dir, profiles[0], "places.sqlite")
    return None

if __name__ == "__main__":
    print("=== Browser History Parser ===")
    print("Select option:")
    print("1. Chrome")
    print("2. Firefox")

    choice = input("Enter choice (1/2): ")

    BROWSER_MAP = {
        "1": (parse_chrome, get_chrome_db),
        "2": (parse_firefox, get_firefox_db)
    }

    parser_func, db_func = BROWSER_MAP.get(choice, (None, None))
    if parser_func and db_func:
        db_path = db_func()
        if db_path:
            parser_func(db_path)
        else:
            print("❌ Browser history not found.")
    else:
        print("❌ Invalid choice. Exiting.")