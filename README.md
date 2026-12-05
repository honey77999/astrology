# 西元生日星座預測 Streamlit 範例

## 專案說明

這是以西元出生月日預測常見西洋太陽星座的教學範例，使用 Streamlit 建立網頁介面，並使用隨機森林分類器進行預測。

**資料集注意事項：** 使用者需求提到 seaborn 內建的 `star` 資料集，但 seaborn 官方範例資料清單中沒有 `star`。另外，天文星體資料也不包含人的生日與星座標籤，無法用來訓練生日星座分類。因此本專案採用明確標註的替代方案：依常見西洋星座日期區間建立月日與星座標籤，清理後輸出 CSV，再讀取 CSV 訓練模型。這個結果是日期規則的教學示範，不是天文計算的星盤。

## 安裝與執行

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python prepare_data.py
streamlit run app.py
```

產生的訓練檔位於 `data/zodiac_training.csv`。也可直接執行 Streamlit，程式會在 CSV 不存在時自動產生。
