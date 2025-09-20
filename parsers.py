import sqlite3
import pandas as pd
import utils  

def parse_chrome(history_path, output_csv="chrome_history.csv"):
    temp_db = utils.copy_to_temp(history_path)
    if not temp_db:
        print("❌ Chrome history file not found.")
        return

    conn = sqlite3.connect(temp_db)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT url, title, visit_count, last_visit_time
        FROM urls
        ORDER BY last_visit_time DESC
        LIMIT 200
    """)
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("⚠️ No Chrome history data found.")
        return

    df = pd.DataFrame(rows, columns=["URL", "Title", "Visit Count", "Last Visit Time"])
    df["Last Visit Time"] = df["Last Visit Time"].apply(utils.convert_chrome_time)
    df["Suspicious"] = df["URL"].apply(lambda x: "Yes" if utils.is_suspicious(x) else "No")
    df.to_csv(output_csv, index=False, encoding="utf-8")
    print(f"✅ Chrome report saved to {output_csv}")

    suspicious_df = df[df["Suspicious"] == "Yes"]
    if not suspicious_df.empty:
        suspicious_df.to_csv("chrome_suspicious_sites.csv", index=False, encoding="utf-8")
        print("✅ Suspicious sites report saved to chrome_suspicious_sites.csv")


def parse_firefox(history_path, output_csv="firefox_history.csv"):
    temp_db = utils.copy_to_temp(history_path)
    if not temp_db:
        print("❌ Firefox history file not found.")
        return

    conn = sqlite3.connect(temp_db)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT url, title, visit_count, last_visit_date
        FROM moz_places
        ORDER BY last_visit_date DESC
        LIMIT 200
    """)
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("⚠️ No Firefox history data found.")
        return

    df = pd.DataFrame(rows, columns=["URL", "Title", "Visit Count", "Last Visit Time"])
    df["Last Visit Time"] = df["Last Visit Time"].apply(utils.convert_firefox_time)
    df["Suspicious"] = df["URL"].apply(lambda x: "Yes" if utils.is_suspicious(x) else "No")
    df.to_csv(output_csv, index=False, encoding="utf-8")
    print(f"✅ Firefox report saved to {output_csv}")

    suspicious_df = df[df["Suspicious"] == "Yes"]
    if not suspicious_df.empty:
        suspicious_df.to_csv("firefox_suspicious_sites.csv", index=False, encoding="utf-8")
        print("✅ Suspicious sites report saved to firefox_suspicious_sites.csv")