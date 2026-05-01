"""
核心逻辑模块
与Web层解耦，可独立测试
"""
import json


class JSONProcessor:
    @staticmethod
    def validate(json_str: str):
        try:
            json.loads(json_str)
            return True, ""
        except json.JSONDecodeError as e:
            return False, str(e)

    @staticmethod
    def format(json_str: str, indent: int = 2) -> str:
        parsed = json.loads(json_str)
        return json.dumps(parsed, ensure_ascii=False, indent=indent)

    @staticmethod
    def minify(json_str: str) -> str:
        parsed = json.loads(json_str)
        return json.dumps(parsed, ensure_ascii=False, separators=(',', ':'))
