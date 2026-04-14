# coding:utf-8
"""
【工具类】逆地理编码查询模块 (Reverse Geocoding Utility)
主要功能：
1. 坐标转换：将经纬度坐标 (Latitude/Longitude) 转换为结构化的行政区划地址。
2. 接口集成：对接百度地图开放平台 Web API，实现地理信息的自动化检索。
3. 数据提取：精准解析 API 返回的 JSON 数据，提取省、市、区、街道等详细位置组件。

使用场景：在消费行为分析中，用于将用户的 GPS 位置数据转化为具体的城市或商圈信息，辅助进行地域分布维度的统计。
"""
__author__ = "ila"
import requests
def geocoding(ak,lat, lon):
    lat_lon = '{},{}'.format(lat, lon)
    # address=str(i[0])+','+str(i[1])
    url = 'http://api.map.baidu.com/geocoder?output=json&key={}&location={}'.format(ak, str(lat_lon))
    r = requests.get(url)
    contents = r.json()
    print(contents)
    address = contents.get("result").get("addressComponent")
    # print(address)
    return address

if __name__=='__main__':
    address=geocoding("QvMZVORsL7sGzPyTf5ZhawntyjiWYCif",24.2943350100,116.1287866600)
    print(address)