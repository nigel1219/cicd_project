# 用官方 slim image，體積小、夠用
FROM python:3.12-slim

WORKDIR /code

# 先只複製需求檔，利用 Docker layer cache：
# 只要 requirements.txt 沒變，就不用重裝套件
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 再複製程式碼
COPY app/ ./app/

EXPOSE 8000

# 0.0.0.0 讓容器外可連入
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
