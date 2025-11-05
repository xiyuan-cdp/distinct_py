from typing import Dict, Any, List


def format_district_info(district: Dict[str, Any]) -> str:
    """
    格式化行政区划信息为可读字符串
    
    Args:
        district: 行政区划信息字典
        
    Returns:
        格式化后的字符串
    """
    if not district:
        return "未找到该行政区划"
    
    lines = []
    lines.append(f"名称: {district['name']}{district['suffix']}")
    lines.append(f"代码: {district['code']}")
    lines.append(f"ID: {district['id']}")
    
    if 'area_code' in district and district['area_code']:
        lines.append(f"电话区号: {district['area_code']}")
    
    lines.append(f"拼音: {district['pinyin']}")
    lines.append(f"首字母: {district['initial']}")
    lines.append(f"全拼缩写: {district['initials']}")
    
    # 如果有父级信息，也打印出来
    if 'parent' in district:
        lines.append("\n层级关系:")
        parent = district['parent']
        level = 1
        while parent:
            indent = "  " * level
            lines.append(f"{indent}└─ {parent['name']}")
            if 'parent' in parent:
                parent = parent['parent']
                level += 1
            else:
                break
    
    return "\n".join(lines)


def format_district_tree(districts: List[Dict[str, Any]], level: int = 0) -> str:
    """
    格式化行政区划树为可读字符串
    
    Args:
        districts: 行政区划列表
        level: 当前层级
        
    Returns:
        格式化后的树状字符串
    """
    lines = []
    indent = "  " * level
    
    for i, district in enumerate(districts):
        prefix = "└─ " if i == len(districts) - 1 else "├─ "
        lines.append(f"{indent}{prefix}{district['name']}{district['suffix']} ({district['code']})")
    
    return "\n".join(lines)


def validate_district_code(code: str) -> bool:
    """
    验证行政区划代码格式是否正确
    
    Args:
        code: 行政区划代码
        
    Returns:
        是否是有效的行政区划代码
    """
    # 中国行政区划代码通常是6位数字
    if not isinstance(code, str):
        code = str(code)
    
    return len(code) == 6 and code.isdigit()