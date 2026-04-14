"""
【工具类】扩展 JSON 编码器 (Custom JSON Encoder)

主要功能：
1. 兼容性支持：解决标准 json 库无法处理 datetime、date、time 以及 Decimal 类型的问题。
2. 自动化转换：将时间对象转化为标准格式字符串，将 Decimal 金额转化为 int 或 float。
3. 接口优化：确保 Django 后端在返回包含日期和金额的分析结果时，能够稳定序列化而不报错。
"""
from datetime import datetime, date, time
import json
from decimal import Decimal

class CustomJsonEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('%Y-%m-%d %H:%M:%S')
        if isinstance(obj, time):
            return obj.strftime('%H:%M:%S')
        if isinstance(obj, date):
            return obj.strftime('%Y-%m-%d')
        if isinstance(obj, Decimal):
            # 如果是整数，返回整数
            if obj % 1 == 0:
                return int(obj)
            # 否则返回浮点数
            return float(obj)
        return super().default(obj)