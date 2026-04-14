# coding:utf-8
"""
【核心计算类】MapReduce 数据分析与自动化处理模块 (MapReduce Engine)
主要功能：
1. 离线计算：基于 mrjob 框架实现经典的 MapReduce 算法，对海量消费数据进行聚合统计（如总额计算）。
2. 数据清洗：实现从 MySQL 数据库到本地文本的数据抽取 (ETL) 与格式化处理。
3. 自动化流水线：集成“数据库查询 -> 分布式计算 -> HDFS 上传”的完整数据处理路径。
4. 资源同步：计算完成后，自动将生成的分析报表同步至 Hadoop 临时目录，供后续 Hive 建模使用。

使用场景：作为项目的“大脑”，负责对用户消费行为（如价格分布、类别占比）进行深度挖掘与汇总。
"""

import os

import pymysql
from mrjob.job import MRJob
from util.hdfs_func import upload_file_to_hdfs

class MySQLMapReduce(MRJob):

    def mapper(self, _, line):
        ret = line.split(",")
        yield (ret[0], float(ret[1]))

    def reducer(self, key, values):
        yield key, sum(values)


def query(host: str, port: int, user: str, passwd: str, database: str, table: str, col: str,  statement: str):
    data_list = []
    try:
        con = pymysql.connect(
            host=host,
            port=port,
            user=user,
            passwd=passwd,
            database=database,
            charset='utf8',
        )
    except pymysql.Error as e:
        print(f"read_data_from_mysql error : {e}")
        return

    cur = con.cursor()

    cur.execute(statement)
    raw_data = cur.fetchall()
    for data in raw_data:
        try:
            val=float(data[0])
        except:
            val=1
        data_list.append(val)
    cur.close()
    con.close()

    filename = f"{table}_{col}_mr.txt"
    if os.path.exists(filename) == True:
        os.remove(filename)
    with open(filename, "a", encoding="utf-8") as f:
        for data in data_list:
            f.write(f"{col},{data}\n")

def run_mapreduce_work(host: str, port: int, user: str, passwd: str, database: str, table: str, col: str, statement: str):
    query(host,
          port,
          user,
          passwd,
          database,
          table,
          col,
          statement,
          )
    mr = MySQLMapReduce(args=["-r", "inline", "-o", table, f"{table}_{col}_mr.txt", ])
    runner = mr.make_runner()
    runner.run()
    port = 50070
    tmp_dir = "tmp"
    hdfs_url = f"http://localhost:{port}/"
    for _,_,files in os.walk(f"./{table}"):
        for filename in files:
            filepath = f"./{table}/{filename}"
            upload_file_to_hdfs(hdfs_url,tmp_dir,filepath)

if __name__ == "__main__":
    host = "127.0.0.1"
    port = 3306
    user = "root"
    passwd = "123456"
    database = "django0fwj8"
    table = "naikexiezi"
    col = 'jiage'

    run_mapreduce_work(
        host,
        port,
        user,
        passwd,
        database,
        table,
        col,
        f'''select {col} from {table} where {col} is not null ''',
    )
