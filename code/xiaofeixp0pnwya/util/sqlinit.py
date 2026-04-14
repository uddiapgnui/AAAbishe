# coding:utf-8
"""
【核心工具类】数据库自动化初始化模块 (SQL Initialization Handler)
主要功能：
1. 自动化环境搭建：负责从零开始构建项目所需的 MySQL 数据库及其配套数据表结构。
2. 配置驱动：深度集成 config_read 模块，支持根据不同环境配置动态连接目标数据库。
3. 容错执行：内置批量 SQL 执行逻辑与异常捕获机制，支持“存在即跳过”的断点执行模式。
4. 资源管理：规范化管理数据库连接与游标的开启与关闭，确保系统资源安全释放。

使用场景：通常在项目首次部署或数据库迁移时运行，是确保后端 Django 服务能够正常读写数据的前提。
"""
from configparser import ConfigParser
import logging, sys, os
import pymysql

from util.configread import config_read


class Create(object):
    def __init__(self, dbtype, host, port, user, passwd, dbName, charset):
        self.dbtype, self.host, self.port, self.user, self.passwd, self.dbName, self.charset = dbtype, host, port, user, passwd, dbName, charset
        self.conn = pymysql.connect(host=self.host, user=self.user, passwd=self.passwd, port=self.port,
                                    charset=self.charset)
        self.cur = self.conn.cursor()

    def create_db(self, sql):
        self.cur.execute(sql)
        self.conn.commit()

    def create_tables(self, sqls):
        use_sql = '''use `{}`;'''.format(self.dbName)
        self.cur.execute(use_sql)

        for sql in sqls:
            try:
                self.cur.execute(sql)
                self.conn.commit()
            except Exception as e:
                print(e)

    def conn_close(self):
        self.cur.close()
        self.conn.close()
