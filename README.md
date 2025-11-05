# 中国行政区划查询工具

一个用于查询和管理中国行政区划数据的Python库，支持按代码、ID、名称等多种方式查询行政区划信息。

## 项目特点

- 支持多种查询方式：按行政区划代码、ID、名称等进行查询
- 提供详细的层级关系：查询结果包含完整的父级行政区划信息
- 支持模糊搜索：可以按关键字搜索行政区划
- 面向对象设计：采用清晰的类结构和API设计
- 模块化架构：代码组织清晰，便于维护和扩展

## 项目结构

```
distinct_py/
├── core/               # 核心功能模块
│   ├── __init__.py
│   └── district_manager.py  # 行政区划管理类
├── data/               # 数据文件
│   ├── __init__.py
│   └── district.json   # 行政区划数据
├── utils/              # 工具函数
│   ├── __init__.py
│   └── format_utils.py # 格式化和验证工具
├── tests/              # 测试代码
│   ├── __init__.py
│   └── test_district_manager.py
├── example.py          # 使用示例
├── __init__.py         # 包初始化文件
└── README.md           # 项目文档
```

## 安装使用

### 直接使用

1. 克隆或下载本项目
2. 在您的Python代码中导入使用

```python
from distinct_py import DistrictManager

# 创建实例
manager = DistrictManager()

# 查询操作
```

### 作为子模块使用

可以将本项目作为子模块集成到您的项目中使用。

## 快速开始

以下是一些基本使用示例：

### 创建实例

```python
from distinct_py import DistrictManager

# 使用默认数据文件
manager = DistrictManager()

# 或者指定自定义数据文件路径
# manager = DistrictManager('path/to/your/district.json')
```

### 根据行政区划代码查询

```python
# 查询单个行政区划
beijing = manager.get_district_by_code("110000")
print(beijing['name'])  # 输出: 北京

# 查询带层级关系的详情
shanghai_detail = manager.get_district_detail_by_code("310101")
print(shanghai_detail['name'])  # 输出: 黄浦
print(shanghai_detail['parent']['name'])  # 输出: 上海
```

### 根据ID查询

```python
district = manager.get_district_by_id(1)  # 北京的ID
print(district['name'])  # 输出: 北京
```

### 根据名称查询

```python
# 根据名称查询可能返回多个结果
results = manager.get_districts_by_name("北京")
for item in results:
    print(f"{item['name']}{item['suffix']} - {item['code']}")
```

### 搜索功能

```python
# 根据关键字搜索
results = manager.search_districts("南京")
for item in results:
    print(f"{item['name']}{item['suffix']} - {item['code']}")

# 支持拼音搜索
results = manager.search_districts("nanjing")

# 支持首字母搜索
results = manager.search_districts("nj")
```

### 获取子级行政区划

```python
# 获取北京的所有区县
beijing_children = manager.get_children_by_id(1)
for child in beijing_children:
    print(f"{child['name']}{child['suffix']} - {child['code']}")
```

### 使用工具函数

```python
from distinct_py import format_district_info, validate_district_code

# 格式化输出行政区划信息
district = manager.get_district_by_code("110000")
print(format_district_info(district))

# 验证行政区划代码
is_valid = validate_district_code("110000")  # 返回: True
is_valid = validate_district_code("11000")   # 返回: False
```

## API 文档

### DistrictManager 类

#### 初始化

```python
DistrictManager(data_path=None)
```

- `data_path`: 行政区划数据文件路径，默认为项目的 `data/district.json`

#### 主要方法

1. **get_district_by_code(code)**
   - 根据行政区划代码获取实体
   - 参数: `code` (字符串或整数) - 行政区划代码
   - 返回: 行政区划实体字典，如果未找到则返回 None

2. **get_district_by_id(district_id)**
   - 根据ID获取实体
   - 参数: `district_id` (整数) - 行政区划ID
   - 返回: 行政区划实体字典，如果未找到则返回 None

3. **get_districts_by_name(name)**
   - 根据名称获取实体列表
   - 参数: `name` (字符串) - 行政区划名称
   - 返回: 行政区划实体字典列表

4. **get_district_detail_by_code(code)**
   - 获取包含父级信息的详细实体
   - 参数: `code` (字符串或整数) - 行政区划代码
   - 返回: 包含父级信息的行政区划实体字典，如果未找到则返回 None

5. **get_children_by_id(district_id)**
   - 获取指定ID的子级行政区划列表
   - 参数: `district_id` (整数) - 行政区划ID
   - 返回: 子级行政区划实体字典列表

6. **search_districts(keyword)**
   - 根据关键字搜索行政区划
   - 参数: `keyword` (字符串) - 搜索关键字
   - 返回: 匹配的行政区划实体字典列表

### 工具函数

1. **format_district_info(district)**
   - 格式化行政区划信息为可读字符串
   - 参数: `district` (字典) - 行政区划实体
   - 返回: 格式化后的字符串

2. **format_district_tree(districts, level=0)**
   - 格式化行政区划树为可读字符串
   - 参数: `districts` (列表) - 行政区划实体列表
   - 参数: `level` (整数) - 当前层级
   - 返回: 格式化后的树状字符串

3. **validate_district_code(code)**
   - 验证行政区划代码格式是否正确
   - 参数: `code` (字符串或整数) - 行政区划代码
   - 返回: 布尔值，表示是否是有效的行政区划代码

## 数据结构

行政区划数据实体包含以下字段：

- `id`: 唯一标识符
- `name`: 行政区划名称
- `parent_id`: 父级行政区划ID
- `initial`: 名称首字母
- `initials`: 名称拼音缩写
- `pinyin`: 名称全拼
- `extra`: 额外信息
- `suffix`: 行政区划级别后缀（如"省"、"市"、"区"等）
- `code`: 行政区划代码
- `area_code`: 电话区号
- `order`: 排序序号

## 运行示例

可以运行项目中的 `example.py` 文件查看基本功能演示：

```bash
python example.py
```

## 注意事项

- 数据文件 `district.json` 包含约3433条行政区划记录
- 使用时请确保数据文件路径正确
- 本库目前支持中国内地行政区划数据

## 许可证

MIT License