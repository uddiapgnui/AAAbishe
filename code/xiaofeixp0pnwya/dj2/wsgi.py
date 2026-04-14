"""
WSGI 配置说明：
1. 本文件是 Django 项目与 Web 服务器（如 Gunicorn, uWSGI, Nginx）之间的桥梁。
2. 它定义了 WSGI 协议标准的入口点 'application'，使服务器能够调用 Django 处理 HTTP 请求。
3. 它负责加载项目设置（settings.py），初始化整个 Django 运行环境。
4. 在生产环境部署时，Web 服务器会直接指向并执行此文件。
"""
"""
WSGI config for dj2 project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/2.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dj2.settings")

application = get_wsgi_application()
