# CICD Practice

一個拿來練習 GitHub Actions CI/CD 的最小可行專案：FastAPI 服務 + pytest 測試 + Docker 打包。

## 專案結構

```
cicd_project/
├── app/
│   ├── calculator.py     # 純邏輯（好測試）
│   └── main.py           # FastAPI 服務
├── tests/                # pytest 測試
├── .github/workflows/
│   ├── ci.yml            # CI：lint + 測試（push / PR 觸發）
│   └── cd.yml            # CD：build Docker image 推到 ghcr.io
├── Dockerfile
├── requirements.txt      # 執行所需
├── requirements-dev.txt  # 開發/測試所需
└── pyproject.toml        # ruff + pytest 設定
```

## 本地開發

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

ruff check .          # 風格檢查
ruff format .         # 自動格式化
pytest                # 跑測試 + 覆蓋率
uvicorn app.main:app --reload   # 啟動服務 → http://127.0.0.1:8000/docs
```

## CI / CD 流程

| 動作 | 觸發 workflow | 會發生什麼 |
|------|--------------|-----------|
| 對 main 發 PR | CI | 在 Python 3.11 / 3.12 上跑 lint + 測試 |
| push 到 main | CI + CD | 測試通過後，建 Docker image 推到 ghcr.io |
| 打 tag `v*` | CD | 用版本號當 image 標籤 |

## 本地用 Docker 跑

```bash
docker build -t cicd-practice .
docker run -p 8000:8000 cicd-practice
# → http://127.0.0.1:8000/health
```
