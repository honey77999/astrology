import calendar
from pathlib import Path

import pandas as pd

# 西洋十二星座的常見日期邊界（依月日比較，忽略年份與出生時間）。
ZODIAC_RANGES = [
    ("摩羯座", (1, 1), (1, 19)),
    ("水瓶座", (1, 20), (2, 18)),
    ("雙魚座", (2, 19), (3, 20)),
    ("牡羊座", (3, 21), (4, 19)),
    ("金牛座", (4, 20), (5, 20)),
    ("雙子座", (5, 21), (6, 21)),
    ("巨蟹座", (6, 22), (7, 22)),
    ("獅子座", (7, 23), (8, 22)),
    ("處女座", (8, 23), (9, 22)),
    ("天秤座", (9, 23), (10, 23)),
    ("天蠍座", (10, 24), (11, 22)),
    ("射手座", (11, 23), (12, 21)),
    ("摩羯座", (12, 22), (12, 31)),
]


def zodiac_for(month: int, day: int) -> str:
    """依常見西洋星座日期區間回傳星座名稱。"""
    current = (month, day)
    for name, start, end in ZODIAC_RANGES:
        if start <= current <= end:
            return name
    raise ValueError("無效的月日")


def build_dataset(output_path: Path = Path("data/zodiac_training.csv")) -> pd.DataFrame:
    """建立涵蓋閏年 2 月 29 日的月日樣本，清理後輸出 CSV。"""
    rows = []
    # 用閏年 2024 產生完整月日，再去掉年份，保留 2 月 29 日。
    for month in range(1, 13):
        for day in range(1, calendar.monthrange(2024, month)[1] + 1):
            rows.append({"month": month, "day": day, "zodiac": zodiac_for(month, day)})

    df = pd.DataFrame(rows)
    # 清理：移除空值與重複資料，並明確固定欄位型別。
    df = df.dropna().drop_duplicates(subset=["month", "day"])
    df["month"] = df["month"].astype("int64")
    df["day"] = df["day"].astype("int64")
    df["zodiac"] = df["zodiac"].astype("string")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"已輸出 {len(df)} 筆資料至 {output_path}")
    return df


if __name__ == "__main__":
    build_dataset()
