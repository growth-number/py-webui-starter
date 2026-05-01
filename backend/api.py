from fastapi import APIRouter
from backend.core_logic import JSONProcessor

router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "ok",
        "powered_by": "Python + Webview",
        "author": "growth-number"
    }


@router.post("/format-json")
def format_json(data: dict):
    try:
        result = JSONProcessor.format(data.get("json", ""))
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "error": str(e)}


@router.post("/minify-json")
def minify_json(data: dict):
    try:
        result = JSONProcessor.minify(data.get("json", ""))
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "error": str(e)}
