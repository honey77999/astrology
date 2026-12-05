from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

from prepare_data import build_dataset

DATA_PATH = Path(__file__).parent / "data" / "zodiac_training.csv"
ZODIAC_ORDER = ["牡羊座", "金牛座", "雙子座", "巨蟹座", "獅子座", "處女座", "天秤座", "天蠍座", "射手座", "摩羯座", "水瓶座", "雙魚座"]


@st.cache_resource
def train_model(csv_path: str):
    """從清理後的 CSV 讀取資料並訓練隨機森林分類器。"""
    data = pd.read_csv(csv_path)
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(data[["month", "day"]], data["zodiac"])
    return model


st.set_page_config(page_title="生日星座預測", page_icon="✨", layout="centered")
st.title("✨ 西元生日星座預測")
st.write("輸入西元生日，使用隨機森林分類模型預測常見西洋太陽星座。")
st.info(
    "資料來源說明：seaborn 官方範例資料集沒有名為 `star` 的資料集。"
    "生日與星座對應是日期規則，因此本教學改以傳統日期區間建立訓練 CSV，"
    "再由隨機森林讀取 CSV 訓練；這不是天文星盤或占星命盤。"
)

# 第一次執行時自動產生清理後的訓練資料，亦可先執行 prepare_data.py。
if not DATA_PATH.exists():
    build_dataset(DATA_PATH)

model = train_model(str(DATA_PATH))

birth_date = st.date_input(
    "請選擇西元出生日期",
    value=pd.Timestamp("2000-01-01").date(),
    min_value=pd.Timestamp("1900-01-01").date(),
    max_value=pd.Timestamp("2100-12-31").date(),
)

if st.button("預測星座", type="primary", use_container_width=True):
    features = pd.DataFrame([{"month": birth_date.month, "day": birth_date.day}])
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]
    confidence = float(max(probabilities))

    st.success(f"你的常見西洋太陽星座是：**{prediction}**")
    st.caption(f"模型分類信心度：{confidence:.1%}（日期邊界附近可能因不同來源而略有差異）")
    st.subheader("十二星座參考")
    st.write("　｜　".join(ZODIAC_ORDER))

with st.expander("模型與資料說明"):
    st.markdown(
        """
        - 輸入特徵：出生月份、出生日期。
        - 分類目標：常見西洋太陽星座。
        - 模型：隨機森林分類器（200 棵樹）。
        - 訓練資料：`data/zodiac_training.csv`，由 `prepare_data.py` 清理並產生。
        - 此範例只依日期區間分類，不使用出生時間、出生地或天文星曆，不能解讀上升星座、月亮星座或完整星盤。
        """
    )
