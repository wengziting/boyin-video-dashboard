# 博音影片數據儀表板（PWA）

[![Deploy PWA to GitHub Pages](https://github.com/wengziting/boyin-video-dashboard/actions/workflows/pages.yml/badge.svg)](https://github.com/wengziting/boyin-video-dashboard/actions/workflows/pages.yml)

博音（Brian Tseng）YouTube 長影片的探索式數據分析儀表板，打包成可安裝、可離線使用的 PWA，並以 GitHub 做版本管理。

- **固定連結（GitHub Pages）**：https://wengziting.github.io/boyin-video-dashboard/
- **資料快照**：100 支已逐支核對的公開長影片（2025-01-02 ～ 2026-12-07），含關鍵字／日期／分類／觀看數／片長篩選、KPI、趨勢、排行（含主題去重複）、相關性分析，以及可排序、可下載 CSV 的資料表。資料內嵌在 `index.html`，不需後端。
- **來源**：由 Muse Space「博音影片數據儀表板」匯出後加上 PWA 外殼（manifest + service worker + 圖示）。

## 安裝成 App

用手機或電腦瀏覽器打開固定連結：

- Android / Chrome：選單 →「安裝應用程式」或「加到主畫面」
- iPhone / Safari：分享 →「加入主畫面」

安裝後可離線開啟（第一次載入後會快取整個儀表板）。

## 檔案結構

| 檔案 | 說明 |
| --- | --- |
| `index.html` | 儀表板本體（資料內嵌，單檔） |
| `manifest.webmanifest` | PWA 名稱、圖示、顯示方式 |
| `sw.js` | Service worker：離線快取，改版時調高 `CACHE_VERSION` |
| `icon.svg` | 圖示設計稿 |
| `scripts/make_icons.py` | 由設計稿產生 PNG 圖示（192 / 512 / maskable / apple-touch） |
| `.github/workflows/pages.yml` | push 到 `main` 後自動產生圖示並部署到 GitHub Pages |

PNG 圖示不進版控，部署時由 GitHub Actions 產生；本機預覽可跑 `pip install pillow && python3 scripts/make_icons.py`。

## 本機預覽

```bash
python3 -m http.server 8000
# 打開 http://localhost:8000
```

（Service worker 需要 https 或 localhost，直接開檔案不會註冊。）

## 更新資料

1. 在 Muse Space 更新儀表板後重新匯出，覆蓋 `index.html`（保留檔頭的 manifest 連結與檔尾的 service worker 註冊段）。
2. 把 `sw.js` 的 `CACHE_VERSION` 往上加一版，讓已安裝的使用者拿到新版。
3. commit 並 push 到 `main`，GitHub Actions 會自動部署，固定連結不變。
