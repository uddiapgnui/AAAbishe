# coding:utf-8
"""
【工具类】身份认证与鉴权模块 (Authentication & Authorization)
主要功能：
1. 登录认证 (authenticate)：验证用户信息并生成基于 Base64 编码的 Token 令牌。
2. 身份识别 (identify)：拦截请求并解析 Header 中的 Token，通过数据库匹配校验用户合法性。
3. 状态维护：验证通过后将用户信息及所属表名存入 session，供后续视图调用。
4. 信息提取 (getTokenInfo)：解析 Token 密文并还原为原始的用户参数字典。

技术实现：采用自定义 Token 机制，通过 Django 动态模型获取 (apps.get_models) 实现跨表的通用鉴权。
"""
import base64, copy
from django.http import JsonResponse
from django.apps import apps

from util.codes import *
from util import message as mes


class Auth(object):
    def authenticate(self, model, req_dict):
        """
        用户登录，登录成功返回token；登录失败返回失败原因
        :param username:账号
        :param password:密码
        :return: json
        """
        msg = {'code': normal_code, 'msg': mes.normal_code, 'data': {}}
        tablename = model.__tablename__
        encode_dict = {"tablename": tablename, "params": req_dict}

        encode_str = base64.b64encode(str(encode_dict).encode("utf-8"))
        msg['data']["id"] = req_dict.get("id")
        msg["id"] = req_dict.get("id")
        msg["username"] = req_dict.get("username")
        msg['token'] = encode_str.decode('utf-8')
        return JsonResponse(msg)

    def get_token(self, model, req_dict):
        tablename=model.__tablename__
        encode_dict = {"tablename":tablename, "params": req_dict}

        encode_str = base64.b64encode(str(encode_dict).encode("utf8"))
        return encode_str.decode('utf-8')

    def identify(self, request):
        """
        用户鉴权
        :param request:本次请求对象
        :return: list
        """

        msg = {'code': normal_code, 'msg': mes.normal_code, 'data': {}}
        # django的header被处理过了
        token = request.META.get('HTTP_TOKEN')

        if token  and token !="null":

            auth_token = copy.deepcopy(token)

            decode_str = base64.b64decode(auth_token).decode("utf8")
            decode_str=decode_str.replace('"null"','""').replace('null','""')
            decode_dict = eval(decode_str)

            tablename2 = decode_dict.get("tablename")

            params2 = decode_dict.get("params",{})

            datas=None
            allModels = apps.get_app_config('main').get_models()
            for model in allModels:
                if model.__tablename__ == tablename2:
                    datas = model.getbyparams(model, model, params2)

            if not datas:
                msg['code'] = 401
                msg['msg'] = '找不到该用户信息'
                result = msg
            else:
                request.session['tablename'] = tablename2
                request.session['params'] = params2
                msg['msg'] = '身份验证通过。'
                result = msg
        else:
            msg['code'] = 401
            msg['msg'] = 'headers未包含认证信息。'
            result = msg
        return result

    def getTokenInfo(self, request):
        try:
            token = request.META.get('HTTP_TOKEN')
            decode_str = eval(base64.b64decode(token).decode("utf8"))
            return decode_str
        except:
            return {}