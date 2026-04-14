# coding:utf-8
"""
【工具类】环境配置读取模块 (Configuration Loader)
主要功能：
1. 配置解析：基于 configparser 库读取外部 .ini 配置文件（如 config.ini）。
2. 参数提取：从 [sql] 节点中自动解析数据库连接元数据（主机、端口、账号、密码、字符集等）。
3. 项目适配：支持读取 hasHadoop 标志位，用于动态控制 Hadoop 大数据组件的加载状态。
4. 解耦维护：实现数据库参数与程序逻辑的分离，方便在不同环境（开发/生产）间快速切换。

使用说明：调用 config_read(filePath) 函数将返回包含所有连接参数的元组。
"""
from configparser import ConfigParser

def config_read(filePath:str):
    cfg=ConfigParser()
    cfg.read(filePath, encoding="utf-8-sig")
    if "sql" in cfg.sections():
        dbType=cfg.get('sql','type')
        host=cfg.get('sql','host')
        port=cfg.getint('sql','port')
        user=cfg.get('sql','user')
        passwd=cfg.get('sql','passwd')
        dbName=cfg.get('sql','db')
        charset=cfg.get('sql','charset')
        hasHadoop=cfg.get('sql','hasHadoop')
        return dbType,host,port,user,passwd,dbName,charset,hasHadoop
    else:
        return None,None,None,None,None,None,None,None