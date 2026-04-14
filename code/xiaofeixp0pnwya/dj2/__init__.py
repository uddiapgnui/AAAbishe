# coding:utf-8
"""
【配置类】数据库驱动适配模块 (Database Driver Adapter)
主要功能：
1. 环境兼容：解决 Django 默认搜索 MySQLdb 驱动而导致的 `ModuleNotFoundError`。
2. 动态替换：利用 PyMySQL 动态伪装成 MySQLdb，确保 Django ORM 能够正常在 Python 3 环境下操作 MySQL。
3. 简化依赖：无需在 Linux 环境中安装复杂的 MySQL 开发版依赖库（mysql-client）。

使用场景：必须放置在项目的主包或应用包的 __init__.py 中，确保在 Django 启动的最早期完成驱动替换。
"""
import pymysql

pymysql.install_as_MySQLdb()