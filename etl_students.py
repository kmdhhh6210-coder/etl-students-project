import config
import pandas as pd
import sqlite3
from datetime import datetime

def log(message):
    if not config.LOG_ENABLED:
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(config.LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{now} {message}\n")
def judge(score):
    if score >= 130:
        return "A"
    elif score >= 100:
        return "B"
    else:
        return "C"

def main():
    log("ETL開始")
    try:
    	df = pd.read_csv(config.INPUT_CSV, encoding="utf-8")
    	log("CSV読み込み完了")
    except Exception as e:
        log(f"CSV読み込み失敗: {e}")
        return

    df = df[df["score"] >= config.MIN_SCORE].copy()
    df["rank"] = df["score"].apply(judge)
    log("データ加工完了")

    df.to_csv(config.OUTPUT_CSV, index=False, encoding="utf-8-sig")
    log("CSV保存完了")

    try:
    	conn = sqlite3.connect(config.DB_NAME)
    	df.to_sql(config.TABLE_NAME, conn, if_exists="replace", index=False)
    	conn.close()
    	log("DB保存完了")
    except Exception as e:
    	log(f"DB保存失敗: {e}")
    	return

if __name__ == "__main__":
    main()