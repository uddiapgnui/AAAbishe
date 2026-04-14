# coding:utf-8
"""
【工具类】通用安全与加密模块 (Common Security Utilities)
主要功能：
1. 数据哈希：提供 MD5 等不可逆加密算法，常用于用户密码的加盐存储及文件校验。
2. 对称加密预留：导入了 AES/DES 算法标准库，支持后续扩展高强度的双向数据加解密功能。
3. 编码转换：配合 base64 库处理加密后的二进制流数据，确保数据在网络传输中的兼容性。

使用建议：涉及用户敏感信息（如密码、身份证号）的脱敏处理时，应优先调用此类中的方法。
"""
import hashlib
import base64
from Crypto.Cipher import DES,AES
from Crypto.Util.Padding import pad,unpad

class Common(object):

    def md5(self, pwd):
        md5 = hashlib.md5()
        md5.update(pwd.encode())
        return md5.hexdigest()



