"""一個小型 FastAPI 服務，示範如何被 CI 測試、被 CD 打包成 Docker image。"""

from fastapi import FastAPI, HTTPException

from app import calculator

app = FastAPI(title="CICD Practice API")


@app.get("/health")
def health() -> dict:
    """健康檢查端點，部署後可用來確認服務存活。"""
    return {"status": "ok"}


@app.get("/calc/{op}")
def calc(op: str, a: float, b: float) -> dict:
    ops = {
        "add": calculator.add,
        "subtract": calculator.subtract,
        "multiply": calculator.multiply,
        "divide": calculator.divide,
        "power": calculator.power,
    }
    if op not in ops:
        raise HTTPException(status_code=404, detail=f"未知的運算：{op}")
    try:
        result = ops[op](a, b)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"op": op, "a": a, "b": b, "result": result}
