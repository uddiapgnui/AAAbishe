# 数据容器文件

import scrapy

class SpiderItem(scrapy.Item):
    pass

class GoodsinfoItem(scrapy.Item):
    # 标题
    title = scrapy.Field()
    # 图片
    imgurl = scrapy.Field()
    # 价格
    jiage = scrapy.Field()
    # 发货地
    procity = scrapy.Field()
    # 店铺名称
    shopname = scrapy.Field()
    # 销售量
    salesnum = scrapy.Field()
    # 销量描述
    salestext = scrapy.Field()
    # 商家昵称
    nickname = scrapy.Field()
    # 标签
    shoptag = scrapy.Field()
    # 是否包邮
    isby = scrapy.Field()
    # 参数
    canshu = scrapy.Field()
    # 详情地址
    detailurl = scrapy.Field()
    # 类型
    typename = scrapy.Field()

class CommentinfoItem(scrapy.Item):
    # 商品标题
    auctiontitle = scrapy.Field()
    # 已购
    skuvalue = scrapy.Field()
    # 评论人
    pluser = scrapy.Field()
    # 评论内容
    plcontent = scrapy.Field()
    # 评论日期
    pldate = scrapy.Field()

