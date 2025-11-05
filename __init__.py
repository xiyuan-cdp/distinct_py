"""
中国行政区划查询工具包

提供对中国行政区划数据的查询、管理和操作功能。
"""

# 导入核心类
from .core.district_manager import DistrictManager, District

# 导入工具函数
from .utils.format_utils import format_district_info, format_district_tree, validate_district_code

# 版本信息
__version__ = "1.0.4"

# 导出的主要组件
__all__ = [
    "DistrictManager",
    "District",  # 为了向后兼容
    "format_district_info",
    "format_district_tree",
    "validate_district_code"
]