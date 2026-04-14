# coding:utf-8
"""
【核心逻辑类】Hive 指令自动化执行模块 (Hive Execution Engine)
主要功能：
1. 语法桥接：调用 ConvertMySQLToHive 将原始 MySQL 语句实时转换为 HiveQL 兼容格式。
2. 自动化执行：通过 impala.dbapi 驱动连接 HiveServer2，实现 SQL 指令在 Hadoop 集群的批量运行。
3. 鲁棒性管理：内置异常处理机制，针对单条 SQL 的执行失败进行捕获与日志记录，确保任务流持续运行。
4. 资源控制：负责 Hive 数据库连接的开启、游标管理及会话关闭。

使用场景：作为数据同步的关键路径，将 Django 端的业务模型定义或数据记录同步到大数据计算平台。
"""
from impala.dbapi import connect

from dj2.settings import dbName
from util.convert_mysql_to_hive import ConvertMySQLToHive


def hive_func(sql_list: list):
    cv = ConvertMySQLToHive(dbName)
    for sql_str in sql_list:
        hive_list = cv.convert_mysql_to_hive(sql_str)
        if len(hive_list) > 0:
            hive_execute(hive_list)


def hive_execute(hive_list: list):
    try:
        conn = connect(host='127.0.0.1', port=10086, user="", password="")
    except Exception as e:
        print(f"{hive_execute} error : {e}")
        return
    
    cur = conn.cursor()

    for hive_sql in hive_list:
        try:
            cur.execute(hive_sql)
        except Exception as e:
            print("Exception======>", e)
            print("hive_sql=====>", hive_sql)

    conn.close()
