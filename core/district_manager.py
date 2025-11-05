import json
import os
from typing import Dict, List, Optional, Any

class DistrictManager:
    """
    行政区划管理器类
    
    用于管理和查询中国行政区划数据，提供基于行政区划代码、ID、名称等多种查询方式。
    支持查询单个行政区划及其层级关系。
    """
    
    def __init__(self, data_path: str = None):
        """
        初始化行政区划管理器
        
        Args:
            data_path: 行政区划数据文件路径，如果不提供则使用默认路径
        """
        # 如果未提供数据路径，使用默认路径
        if data_path is None:
            # 获取当前文件的父目录，然后导航到data目录
            current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            data_path = os.path.join(current_dir, 'data', 'district.json')
        
        self.data_path = data_path
        self.data = []  # 原始行政区划数据列表
        self._district_dict = {}  # 行政区划代码与实体的映射
        self._district_id_dict = {}  # id和实体的映射
        self._district_name_dict = {}  # 名称和实体列表的映射
        
        # 加载并构建数据
        self._load_data()
        self._build_indexes()
    
    def _load_data(self) -> None:
        """
        从JSON文件加载行政区划数据
        """
        try:
            with open(self.data_path, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"行政区划数据文件不存在: {self.data_path}")
        except json.JSONDecodeError:
            raise json.JSONDecodeError("行政区划数据文件格式不正确", "", 0)
    
    def _build_indexes(self) -> None:
        """
        构建各种查询索引
        """
        for item in self.data:
            # 构建代码索引
            self._district_dict[item['code']] = item
            
            # 构建ID索引
            self._district_id_dict[item['id']] = item
            
            # 构建名称索引（可能有重名，所以使用列表）
            name = item['name']
            if name not in self._district_name_dict:
                self._district_name_dict[name] = []
            self._district_name_dict[name].append(item)
    
    def get_district_by_code(self, code: str) -> Optional[Dict[str, Any]]:
        """
        根据行政区划代码获取实体
        """
        # 确保code是字符串类型
        code = str(code)
        return self._district_dict.get(code)
    
    def get_district_by_id(self, district_id: int) -> Optional[Dict[str, Any]]:
        """
        根据ID获取实体
        """
        return self._district_id_dict.get(district_id)
    
    def get_districts_by_name(self, name: str) -> List[Dict[str, Any]]:
        """
        根据名称获取实体列表
        """
        return self._district_name_dict.get(name, [])
    
    def get_district_detail_by_code(self, code: str) -> Optional[Dict[str, Any]]:
        """
        根据行政区划代码获取实体详情，包括所有父级信息
        """
        # 确保code是字符串类型
        code = str(code)
        data = self._district_dict.get(code)
        
        if not data:
            return None
        
        # 深拷贝数据，避免修改原始数据
        import copy
        result = copy.deepcopy(data)
        temp = result
        
        # 递归查找父级
        while temp['parent_id'] != 0:
            parent_data = self._district_id_dict.get(temp['parent_id'])
            if parent_data:
                # 深拷贝父级数据
                parent_copy = copy.deepcopy(parent_data)
                # 只添加必要的信息，避免循环引用
                parent_info = {
                    'id': parent_copy['id'],
                    'name': parent_copy['name'],
                    'code': parent_copy['code'],
                    'parent_id': parent_copy['parent_id']
                }
                temp['parent'] = parent_info
                temp = parent_info
            else:
                break
                
        return result
    
    def get_children_by_id(self, district_id: int) -> List[Dict[str, Any]]:
        """
        获取指定ID的子级行政区划列表
        """
        return [item for item in self.data if item['parent_id'] == district_id]
    
    def search_districts(self, keyword: str) -> List[Dict[str, Any]]:
        """
        根据关键字搜索行政区划
        """
        keyword = str(keyword).lower()
        results = []
        
        for item in self.data:
            # 在名称、拼音、代码中搜索
            if (keyword in item['name'].lower() or 
                keyword in item['pinyin'].lower() or 
                keyword in str(item['code']) or
                keyword in item['initials'].lower()):
                results.append(item)
                
        return results

    def get_all_provinces(self) -> List[str]:
        """
        获取所有省份名称
        
        Returns:
            省份名称列表
        """
        provinces = self.get_children_by_id(0)
        return [province['name'] for province in provinces]
    
    def get_cities_by_province(self, province_name: str) -> List[str]:
        """
        根据省份名称获取城市列表
        
        Args:
            province_name: 省份名称
            
        Returns:
            城市名称列表
        """
        # 先找到省份ID
        province_data = self.get_districts_by_name(province_name)
        if not province_data:
            return []
        
        # 取第一个匹配的省份
        province_id = province_data[0]['id']
        
        # 获取该省份的城市
        cities = self.get_children_by_id(province_id)
        return [city['name'] for city in cities]
    
    def get_districts_by_city(self, province_name: str, city_name: str) -> List[str]:
        """
        根据省份和城市名称获取区县列表
        
        Args:
            province_name: 省份名称
            city_name: 城市名称
            
        Returns:
            区县名称列表
        """
        # 先找到城市ID
        # 1. 获取省份ID
        province_data = self.get_districts_by_name(province_name)
        if not province_data:
            return []
        
        province_id = province_data[0]['id']
        
        # 2. 获取城市ID
        cities = self.get_children_by_id(province_id)
        city_data = None
        for city in cities:
            if city['name'] == city_name:
                city_data = city
                break
        
        if not city_data:
            return []
        
        # 3. 获取区县列表
        districts = self.get_children_by_id(city_data['id'])
        return [district['name'] for district in districts]

# 为了保持向后兼容性，保留District类的名称
District = DistrictManager