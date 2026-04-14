# coding:utf-8
"""
【工具类】全局业务状态码定义 (Business Logic Response Codes)

主要功能：
1. 统一标准：定义了项目中前后端通信所遵循的自定义错误码，规范返回数据格式。
2. 异常分类：涵盖了参数校验(10xxx)、业务逻辑/数据库异常(10xxx)、身份认证与权限(20xxx)以及系统级错误(40xxx)。
3. 解耦维护：将硬编码的数字常量化，方便在 Views 和 Utils 中引用，提高代码的可读性和维护性。

使用说明：通常配合 JsonResponse 返回给前端，用于指导前端 UI 根据不同 code 弹出相应的提示信息。
"""
normal_code = 0  # 正常
redirect_code = 301  # 跳转
temporary_redirect_code = 302  # 暂时跳转

empty_param_code = 10001  # 请求参数为空或错误
validate_param_code = 10002  # 请求参数不规范
is_not_json_code = 10003  # 数据格式不是json

other_code = 10020  # 其它错误
crud_error_code = 10021  # 数据库操作失败
header_error_code = 10023  # 头部错误
captcha_error_code = 10024  # 验证码错误
id_exist_code = 10025  # id或用户名已存在
id_notexist_code = 10026  # id或用户名不存在
username_error_code = 10027  # 用户名错误
password_error_code = 10028  # 密码错误
file_notexist_code = 10029  # 上传文件不存在

token_error_code = 20001  # token错误
token_expired_code = 20002  # token错误
non_authorized_code = 20003  # 无权限

system_error_code = 40001  # 系统级错误
request_expired_code = 40002  # 请求已过期
repeated_request_code = 40003  # 重复请求
