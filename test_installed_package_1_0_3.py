#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试从TestPyPI安装的district_py 1.0.3版本
"""

import sys
import os

print("Python版本:", sys.version)
print("当前路径:", os.getcwd())
print("Python路径:", sys.path)

print("\n===== 尝试导入district_py包 =====")

try:
    # 尝试直接导入包
    import district_py
    print("✓ 成功导入 district_py")
    print(f"  包路径: {district_py.__file__}")
    print(f"  版本: {getattr(district_py, '__version__', '未知')}")
except ImportError as e:
    print(f"✗ 导入 district_py 失败: {e}")

try:
    # 尝试导入DistrictManager类
    from district_py.core.district_manager import DistrictManager
    print("\n✓ 成功导入 DistrictManager 类")
    
    # 测试创建实例
    print("\n===== 测试创建DistrictManager实例 =====")
    manager = DistrictManager()
    print("✓ 成功创建DistrictManager实例")
    
    # 测试获取省份列表
    print("\n===== 测试获取省份列表 =====")
    provinces = manager.get_provinces()
    print(f"✓ 获取到 {len(provinces)} 个省份")
    print("前5个省份:", provinces[:5])
    
    # 测试获取某个省份的城市
    if provinces:
        print("\n===== 测试获取城市列表 =====")
        province_code = provinces[0]['code']
        cities = manager.get_cities(province_code)
        print(f"✓ 获取到 {province_code} 的 {len(cities)} 个城市")
        if cities:
            print("前3个城市:", cities[:3])
    
    # 测试搜索功能
    print("\n===== 测试搜索功能 =====")
    search_result = manager.search("北京")
    print(f"✓ 搜索'北京'得到 {len(search_result)} 个结果")
    if search_result:
        print("搜索结果示例:", search_result[:2])
    
    # 测试根据代码获取详情
    print("\n===== 测试根据代码获取详情 =====")
    try:
        detail = manager.get_detail("110000")  # 北京代码
        print("✓ 获取代码'110000'的详情成功")
        print("详情:", detail)
    except Exception as e:
        print(f"✗ 获取详情失败: {e}")
        
except ImportError as e:
    print(f"\n✗ 导入 DistrictManager 失败: {e}")
except Exception as e:
    print(f"\n✗ 测试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()

print("\n===== 测试完成 =====")
