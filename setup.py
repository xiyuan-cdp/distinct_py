from setuptools import setup, find_packages
import os

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 从README.md读取描述
with open(os.path.join(BASE_DIR, 'README.md'), 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    # 包名称 - 用户将使用这个名称安装你的包
    name='district_py',
    
    # 版本号
    version='1.0.4',
    
    # 包的描述
    description='中国行政区划查询工具包',
    
    # 详细描述（从README.md读取）
    long_description=long_description,
    
    # 详细描述格式
    long_description_content_type='text/markdown',
    
    # 作者信息
    author='Your Name',  # 请替换为实际作者名
    author_email='your.email@example.com',  # 请替换为实际邮箱
    
    # 项目URL（如GitHub仓库）
    url='https://github.com/yourusername/district_py',  # 请替换为实际URL
    
    # 包的分类
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',  # 请确认实际许可证
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Utilities',
    ],
    
    # 搜索包
    packages=find_packages(include=['district_py', 'district_py.*']),
    
    # 安装依赖
    install_requires=[],  # 这个项目似乎没有外部依赖
    
    # Python版本要求
    python_requires='>=3.6',
    
    # 包含非Python文件
    package_data={
        '': ['data/district.json'],
    },
    
    # 包含数据文件
    include_package_data=True,
    
    # 入口点（如果有命令行工具）
    # entry_points={
    #     'console_scripts': [
    #         'district_py=district_py.cli:main',
    #     ],
    # },
)
