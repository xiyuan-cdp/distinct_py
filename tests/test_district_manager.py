import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.district_manager import DistrictManager
from utils.format_utils import validate_district_code

def test_basic_functions():
    """
    基本功能测试
    """
    print("开始测试基本功能...")
    
    # 初始化测试
    manager = DistrictManager()
    print(f"数据加载成功，共 {len(manager.data)} 条记录")
    
    # 测试根据代码获取
    beijing = manager.get_district_by_code("110000")
    print(f"根据代码查询北京: {beijing['name'] if beijing else '未找到'}")
    
    # 测试根据ID获取
    shanghai = manager.get_district_by_id(3)
    print(f"根据ID查询上海: {shanghai['name'] if shanghai else '未找到'}")
    
    # 测试获取详情
    detail = manager.get_district_detail_by_code("440705")
    print(f"获取新会区详情: {detail['name'] if detail else '未找到'}")
    if detail and 'parent' in detail:
        print(f"  父级城市: {detail['parent']['name']}")
    
    # 测试搜索功能
    results = manager.search_districts("南京")
    print(f"搜索南京结果: {len(results)} 条")
    
    print("基本功能测试完成")

if __name__ == "__main__":
    test_basic_functions()