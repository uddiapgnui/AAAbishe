# coding:utf-8
"""
【工具类】HDFS 分布式文件系统操作模块 (HDFS Integration)
主要功能：
1. 文件同步：实现本地数据文件（如 SQL 脚本、CSV 日志）与 Hadoop HDFS 集群的异步上传。
2. 配置联动：自动解析 config.ini 环境变量，动态构建 HDFS NameNode 连接地址。
3. 性能优化：采用分块上传机制 (Chunking) 与自动覆盖模式，确保大数据传输的稳定性与一致性。
4. 目录管理：默认将数据推送至 HDFS 临时目录 (/tmp)，为后续 MapReduce 或 Hive 分析任务提供源数据。

使用说明：配合 Hadoop 分析流程使用，是数据从关系型数据库流向分布式计算平台的关键纽带。
"""
import configparser
from hdfs.client import Client
def upload_to_hdfs(filename):
    try:
        port = 50070
        cp = configparser.ConfigParser()
        cp.read('config.ini')

        client = Client(f"http://{cp.get('sql','host')}:{port}/")
        user_dir = "tmp"
        client.upload(hdfs_path=f'/{user_dir}/{filename}', local_path=filename, chunk_size=2 << 19, overwrite=True)
    except Exception as e:
        print(f'upload_to_hdfs eror : {e}')

def upload_file_to_hdfs(hdfs_url,dir,filename):
    try:

        client = Client(hdfs_url)

        client.upload(hdfs_path=f'/{dir}/{filename}', local_path=filename, chunk_size=2 << 19, overwrite=True)
    except Exception as e:
        print(f'upload_to_hdfs eror : {e}')

if __name__=='__main__':
    port = 50070
    tmp_dir = "tmp"
    hdfs_url=f"http://localhost:{port}/"
    filepath="./naikexiezi/part-00000"
    upload_file_to_hdfs(hdfs_url,tmp_dir,filepath)
