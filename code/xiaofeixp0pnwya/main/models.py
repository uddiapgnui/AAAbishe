#coding:utf-8
from django.db import models

from .model import BaseModel

from datetime import datetime



class yonghu(BaseModel):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='yonghuzhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='yonghuzhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    yonghuzhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='用户账号' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    yonghuxingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户姓名' )
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别' )
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    shoujihaoma=models.CharField ( max_length=255,null=False, unique=False, verbose_name='手机号码' )
    xueyuanmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学院名称' )
    zhuanyemingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='专业名称' )
    banji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='班级' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    money=models.FloatField   (  null=True, unique=False,default='0', verbose_name='余额' )
    '''
    yonghuzhanghao=VARCHAR
    mima=VARCHAR
    yonghuxingming=VARCHAR
    xingbie=VARCHAR
    touxiang=Text
    shoujihaoma=VARCHAR
    xueyuanmingcheng=VARCHAR
    zhuanyemingcheng=VARCHAR
    banji=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    money=Float
    '''
    class Meta:
        db_table = 'yonghu'
        verbose_name = verbose_name_plural = '用户'
class shangjia(BaseModel):
    __doc__ = u'''shangjia'''
    __tablename__ = 'shangjia'

    __loginUser__='shangjiazhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='shangjiazhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    shangjiazhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='商家账号' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    dianpumingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺名称' )
    fuzeren=models.CharField ( max_length=255,null=False, unique=False, verbose_name='负责人' )
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    lianxidianhua=models.CharField ( max_length=255, null=True, unique=False, verbose_name='联系电话' )
    dianpudizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺地址' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    money=models.FloatField   (  null=True, unique=False,default='0', verbose_name='余额' )
    '''
    shangjiazhanghao=VARCHAR
    mima=VARCHAR
    dianpumingcheng=VARCHAR
    fuzeren=VARCHAR
    touxiang=Text
    lianxidianhua=VARCHAR
    dianpudizhi=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    money=Float
    '''
    class Meta:
        db_table = 'shangjia'
        verbose_name = verbose_name_plural = '商家'
class shangpinfenlei(BaseModel):
    __doc__ = u'''shangpinfenlei'''
    __tablename__ = 'shangpinfenlei'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    shangpinfenlei=models.CharField ( max_length=255,null=False, unique=False, verbose_name='商品分类' )
    '''
    shangpinfenlei=VARCHAR
    '''
    class Meta:
        db_table = 'shangpinfenlei'
        verbose_name = verbose_name_plural = '商品分类'
class tousuleixing(BaseModel):
    __doc__ = u'''tousuleixing'''
    __tablename__ = 'tousuleixing'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    tousuleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='投诉类型' )
    '''
    tousuleixing=VARCHAR
    '''
    class Meta:
        db_table = 'tousuleixing'
        verbose_name = verbose_name_plural = '投诉类型'
class shangpinxinxi(BaseModel):
    __doc__ = u'''shangpinxinxi'''
    __tablename__ = 'shangpinxinxi'



    __authTables__={'shangjiazhanghao':'shangjia',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='是'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='用协'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='是'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    shangpinbianhao=models.CharField ( max_length=255, null=True,unique=True, verbose_name='商品编号' )
    dianpumingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺名称' )
    shangpinmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='商品名称' )
    shangpinfenlei=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品分类' )
    shangpintupian=models.TextField   (  null=True, unique=False, verbose_name='商品图片' )
    shangpinguige=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品规格' )
    shangpinpihao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品批号' )
    shengchanriqi=models.DateField   (  null=True, unique=False, verbose_name='生产日期' )
    shengchanchangjia=models.CharField ( max_length=255, null=True, unique=False, verbose_name='生产厂家' )
    shangpinxiangqing=models.TextField   (  null=True, unique=False, verbose_name='商品详情' )
    shangjiazhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商家账号' )
    onelimittimes=models.IntegerField  (  null=True, unique=False,default='-1', verbose_name='单限' )
    alllimittimes=models.IntegerField  (  null=True, unique=False,default='-1', verbose_name='库存' )
    price=models.FloatField   ( null=False, unique=False,default='0', verbose_name='价格' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    thumbsupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='赞' )
    crazilynum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='踩' )
    clicktime=models.DateTimeField  (auto_now=True,  null=True, unique=False, verbose_name='最近点击时间' )
    clicknum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='点击次数' )
    discussnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='评论数' )
    onshelves=models.IntegerField  (  null=True, unique=False,default='1', verbose_name='是否上架(1:上架，0:下架)' )
    storeupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='收藏数' )
    '''
    shangpinbianhao=VARCHAR
    dianpumingcheng=VARCHAR
    shangpinmingcheng=VARCHAR
    shangpinfenlei=VARCHAR
    shangpintupian=Text
    shangpinguige=VARCHAR
    shangpinpihao=VARCHAR
    shengchanriqi=Date
    shengchanchangjia=VARCHAR
    shangpinxiangqing=Text
    shangjiazhanghao=VARCHAR
    onelimittimes=Integer
    alllimittimes=Integer
    price=Float
    sfsh=VARCHAR
    shhf=Text
    thumbsupnum=Integer
    crazilynum=Integer
    clicktime=DateTime
    clicknum=Integer
    discussnum=Integer
    onshelves=Integer
    storeupnum=Integer
    '''
    class Meta:
        db_table = 'shangpinxinxi'
        verbose_name = verbose_name_plural = '商品信息'
class cuxiaohuodong(BaseModel):
    __doc__ = u'''cuxiaohuodong'''
    __tablename__ = 'cuxiaohuodong'



    __authTables__={'shangjiazhanghao':'shangjia',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    dianpumingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺名称' )
    huodongbiaoti=models.CharField ( max_length=255, null=True, unique=False, verbose_name='活动标题' )
    huodongfengmian=models.TextField   (  null=True, unique=False, verbose_name='活动封面' )
    kaishishijian=models.DateField   (  null=True, unique=False, verbose_name='开始时间' )
    jieshushijian=models.DateField   (  null=True, unique=False, verbose_name='结束时间' )
    huodongxiangqing=models.TextField   (  null=True, unique=False, verbose_name='活动详情' )
    fabushijian=models.DateField   (  null=True, unique=False, verbose_name='发布时间' )
    shangjiazhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商家账号' )
    fuzeren=models.CharField ( max_length=255, null=True, unique=False, verbose_name='负责人' )
    '''
    dianpumingcheng=VARCHAR
    huodongbiaoti=VARCHAR
    huodongfengmian=Text
    kaishishijian=Date
    jieshushijian=Date
    huodongxiangqing=Text
    fabushijian=Date
    shangjiazhanghao=VARCHAR
    fuzeren=VARCHAR
    '''
    class Meta:
        db_table = 'cuxiaohuodong'
        verbose_name = verbose_name_plural = '促销活动'
class tousufankui(BaseModel):
    __doc__ = u'''tousufankui'''
    __tablename__ = 'tousufankui'



    __authTables__={'yonghuzhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    dianpumingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺名称' )
    tousubiaoti=models.CharField ( max_length=255,null=False, unique=False, verbose_name='投诉标题' )
    tousufengmian=models.TextField   (  null=True, unique=False, verbose_name='投诉封面' )
    tousuleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='投诉类型' )
    tousuzhuangtai=models.CharField ( max_length=255, null=True, unique=False, verbose_name='投诉状态' )
    tousuneirong=models.TextField   (  null=True, unique=False, verbose_name='投诉内容' )
    tousushijian=models.DateField   (  null=True, unique=False, verbose_name='投诉时间' )
    yonghuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户账号' )
    yonghuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户姓名' )
    '''
    dianpumingcheng=VARCHAR
    tousubiaoti=VARCHAR
    tousufengmian=Text
    tousuleixing=VARCHAR
    tousuzhuangtai=VARCHAR
    tousuneirong=Text
    tousushijian=Date
    yonghuzhanghao=VARCHAR
    yonghuxingming=VARCHAR
    '''
    class Meta:
        db_table = 'tousufankui'
        verbose_name = verbose_name_plural = '投诉反馈'
class tousuchuli(BaseModel):
    __doc__ = u'''tousuchuli'''
    __tablename__ = 'tousuchuli'



    __authTables__={'yonghuzhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    dianpumingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺名称' )
    tousubiaoti=models.CharField ( max_length=255, null=True, unique=False, verbose_name='投诉标题' )
    tousuleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='投诉类型' )
    tousufengmian=models.TextField   (  null=True, unique=False, verbose_name='投诉封面' )
    yonghuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户账号' )
    yonghuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户姓名' )
    chulijieguo=models.CharField ( max_length=255, null=True, unique=False, verbose_name='处理结果' )
    chulixiangqing=models.TextField   (  null=True, unique=False, verbose_name='处理详情' )
    chulishijian=models.DateField   (  null=True, unique=False, verbose_name='处理时间' )
    '''
    dianpumingcheng=VARCHAR
    tousubiaoti=VARCHAR
    tousuleixing=VARCHAR
    tousufengmian=Text
    yonghuzhanghao=VARCHAR
    yonghuxingming=VARCHAR
    chulijieguo=VARCHAR
    chulixiangqing=Text
    chulishijian=Date
    '''
    class Meta:
        db_table = 'tousuchuli'
        verbose_name = verbose_name_plural = '投诉处理'
class goodsinfo(BaseModel):
    __doc__ = u'''goodsinfo'''
    __tablename__ = 'goodsinfo'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255, null=True, unique=False, verbose_name='标题' )
    imgurl=models.TextField   (  null=True, unique=False, verbose_name='图片' )
    jiage=models.FloatField   (  null=True, unique=False, verbose_name='价格' )
    procity=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发货地' )
    shopname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='店铺名称' )
    salesnum=models.IntegerField  (  null=True, unique=False, verbose_name='销售量' )
    salestext=models.CharField ( max_length=255, null=True, unique=False, verbose_name='销量描述' )
    nickname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商家昵称' )
    shoptag=models.CharField ( max_length=255, null=True, unique=False, verbose_name='标签' )
    isby=models.CharField ( max_length=255, null=True, unique=False, verbose_name='是否包邮' )
    canshu=models.TextField   (  null=True, unique=False, verbose_name='参数' )
    detailurl=models.TextField   (  null=True, unique=False, verbose_name='详情地址' )
    typename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='类型' )
    '''
    title=VARCHAR
    imgurl=Text
    jiage=Float
    procity=VARCHAR
    shopname=VARCHAR
    salesnum=Integer
    salestext=VARCHAR
    nickname=VARCHAR
    shoptag=VARCHAR
    isby=VARCHAR
    canshu=Text
    detailurl=Text
    typename=VARCHAR
    '''
    class Meta:
        db_table = 'goodsinfo'
        verbose_name = verbose_name_plural = '商品信息'
class commentinfo(BaseModel):
    __doc__ = u'''commentinfo'''
    __tablename__ = 'commentinfo'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    auctiontitle=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品标题' )
    skuvalue=models.CharField ( max_length=255, null=True, unique=False, verbose_name='已购' )
    pluser=models.CharField ( max_length=255, null=True, unique=False, verbose_name='评论人' )
    plcontent=models.TextField   (  null=True, unique=False, verbose_name='评论内容' )
    pldate=models.CharField ( max_length=255, null=True, unique=False, verbose_name='评论日期' )
    '''
    auctiontitle=VARCHAR
    skuvalue=VARCHAR
    pluser=VARCHAR
    plcontent=Text
    pldate=VARCHAR
    '''
    class Meta:
        db_table = 'commentinfo'
        verbose_name = verbose_name_plural = '评论信息'
class orders(BaseModel):
    __doc__ = u'''orders'''
    __tablename__ = 'orders'



    __authTables__={'shangjiazhanghao':'shangjia',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    orderid=models.CharField ( max_length=255,null=False,unique=True, verbose_name='订单编号' )
    goodid=models.BigIntegerField  ( null=False, unique=False, verbose_name='商品id' )
    goodname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品名称' )
    goodtype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商品类型' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片' )
    buynumber=models.IntegerField  (  null=True, unique=False, verbose_name='购买数量' )
    price=models.FloatField   (  null=True, unique=False, verbose_name='单价' )
    total=models.FloatField   (  null=True, unique=False, verbose_name='总价' )
    type=models.IntegerField  (  null=True, unique=False, verbose_name='支付类型' )
    status=models.CharField ( max_length=255, null=True, unique=False, verbose_name='订单状态' )
    address=models.CharField ( max_length=255, null=True, unique=False, verbose_name='地址' )
    tel=models.CharField ( max_length=255, null=True, unique=False, verbose_name='电话' )
    consignee=models.CharField ( max_length=255, null=True, unique=False, verbose_name='收货人' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    userid=models.BigIntegerField  (  null=True, unique=False, verbose_name='用户id' )
    tablename=models.CharField ( max_length=255, null=True, unique=False,default='shangpinxinxi', verbose_name='商品表名' )
    logistics=models.TextField   (  null=True, unique=False, verbose_name='物流' )
    shangjiazhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商户名称' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    role=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户角色' )
    couponnumber=models.CharField ( max_length=255, null=True, unique=False, verbose_name='券编号' )
    discountamount=models.FloatField   (  null=True, unique=False,default='0', verbose_name='优惠额' )
    orderno=models.CharField ( max_length=255, null=True, unique=False, verbose_name='统一订单编号' )
    returnreason=models.CharField ( max_length=255, null=True, unique=False, verbose_name='退货原因' )
    '''
    orderid=VARCHAR
    goodid=BigInteger
    goodname=VARCHAR
    goodtype=VARCHAR
    picture=Text
    buynumber=Integer
    price=Float
    total=Float
    type=Integer
    status=VARCHAR
    address=VARCHAR
    tel=VARCHAR
    consignee=VARCHAR
    remark=VARCHAR
    addtime=DateTime
    userid=BigInteger
    tablename=VARCHAR
    logistics=Text
    shangjiazhanghao=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    role=VARCHAR
    couponnumber=VARCHAR
    discountamount=Float
    orderno=VARCHAR
    returnreason=VARCHAR
    '''
    class Meta:
        db_table = 'orders'
        verbose_name = verbose_name_plural = '订单'
class news(BaseModel):
    __doc__ = u'''news'''
    __tablename__ = 'news'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题' )
    introduction=models.TextField   (  null=True, unique=False, verbose_name='简介' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片' )
    content=models.TextField   ( null=False, unique=False, verbose_name='内容' )
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发布人' )
    headportrait=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    '''
    title=VARCHAR
    introduction=Text
    picture=Text
    content=Text
    name=VARCHAR
    headportrait=Text
    '''
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = '公告资讯'
class chatmessage(BaseModel):
    __doc__ = u'''chatmessage'''
    __tablename__ = 'chatmessage'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    uid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户ID' )
    fid=models.BigIntegerField  ( null=False, unique=False, verbose_name='好友用户ID' )
    content=models.CharField ( max_length=255, null=True, unique=False, verbose_name='内容' )
    format=models.IntegerField  (  null=True, unique=False, verbose_name='格式(1:文字，2:图片)' )
    isread=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='消息已读(0:未读，1:已读)' )
    '''
    uid=BigInteger
    fid=BigInteger
    content=VARCHAR
    format=Integer
    isread=Integer
    '''
    class Meta:
        db_table = 'chatmessage'
        verbose_name = verbose_name_plural = '消息表'
class friend(BaseModel):
    __doc__ = u'''friend'''
    __tablename__ = 'friend'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    uid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户ID' )
    fid=models.BigIntegerField  ( null=False, unique=False, verbose_name='好友用户ID' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片' )
    role=models.CharField ( max_length=255, null=True, unique=False, verbose_name='角色' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名' )
    alias=models.CharField ( max_length=255, null=True, unique=False, verbose_name='别名' )
    type=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='类型(0:好友申请，1:好友，2:消息)' )
    '''
    uid=BigInteger
    fid=BigInteger
    name=VARCHAR
    picture=Text
    role=VARCHAR
    tablename=VARCHAR
    alias=VARCHAR
    type=Integer
    '''
    class Meta:
        db_table = 'friend'
        verbose_name = verbose_name_plural = '好友表'
class syslog(BaseModel):
    __doc__ = u'''syslog'''
    __tablename__ = 'syslog'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户名' )
    operation=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户操作' )
    method=models.CharField ( max_length=255, null=True, unique=False, verbose_name='请求方法' )
    params=models.TextField   (  null=True, unique=False, verbose_name='请求参数' )
    time=models.BigIntegerField  (  null=True, unique=False, verbose_name='请求时长(毫秒)' )
    ip=models.CharField ( max_length=255, null=True, unique=False, verbose_name='IP地址' )
    '''
    username=VARCHAR
    operation=VARCHAR
    method=VARCHAR
    params=Text
    time=BigInteger
    ip=VARCHAR
    '''
    class Meta:
        db_table = 'syslog'
        verbose_name = verbose_name_plural = '系统日志'
class cart(BaseModel):
    __doc__ = u'''cart'''
    __tablename__ = 'cart'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    tablename=models.CharField ( max_length=255, null=True, unique=False,default='shangpinxinxi', verbose_name='商品表名' )
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    goodid=models.BigIntegerField  ( null=False, unique=False, verbose_name='商品id' )
    goodname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='名称' )
    picture=models.TextField   (  null=True, unique=False, verbose_name='图片' )
    buynumber=models.IntegerField  ( null=False, unique=False, verbose_name='购买数量' )
    price=models.FloatField   (  null=True, unique=False, verbose_name='单价' )
    shangjiazhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商户名称' )
    goodtype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='类型' )
    '''
    tablename=VARCHAR
    userid=BigInteger
    goodid=BigInteger
    goodname=VARCHAR
    picture=Text
    buynumber=Integer
    price=Float
    shangjiazhanghao=VARCHAR
    goodtype=VARCHAR
    '''
    class Meta:
        db_table = 'cart'
        verbose_name = verbose_name_plural = '购物车表'
class address(BaseModel):
    __doc__ = u'''address'''
    __tablename__ = 'address'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    address=models.CharField ( max_length=255,null=False, unique=False, verbose_name='地址' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='收货人' )
    phone=models.CharField ( max_length=255,null=False, unique=False, verbose_name='电话' )
    isdefault=models.CharField ( max_length=255,null=False, unique=False, verbose_name='是否默认地址[是/否]' )
    '''
    userid=BigInteger
    address=VARCHAR
    name=VARCHAR
    phone=VARCHAR
    isdefault=VARCHAR
    '''
    class Meta:
        db_table = 'address'
        verbose_name = verbose_name_plural = '地址'
class coupon(BaseModel):
    __doc__ = u'''coupon'''
    __tablename__ = 'coupon'



    __authTables__={'shangjiazhanghao':'shangjia',}
    __authSeparate__='是'#后台列表权限
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称' )
    type=models.CharField ( max_length=255,null=False, unique=False, verbose_name='券类型' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名' )
    fullamount=models.FloatField   ( null=False, unique=False,default='0', verbose_name='满额' )
    discountamount=models.FloatField   ( null=False, unique=False,default='0', verbose_name='优惠额' )
    startime=models.DateTimeField  ( null=False, unique=False, verbose_name='生效时间' )
    endtime=models.DateTimeField  ( null=False, unique=False, verbose_name='过期时间' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    shangjiazhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商户名称' )
    '''
    userid=BigInteger
    name=VARCHAR
    type=VARCHAR
    tablename=VARCHAR
    fullamount=Float
    discountamount=Float
    startime=DateTime
    endtime=DateTime
    remark=VARCHAR
    shangjiazhanghao=VARCHAR
    '''
    class Meta:
        db_table = 'coupon'
        verbose_name = verbose_name_plural = '优惠券'
class mycoupon(BaseModel):
    __doc__ = u'''mycoupon'''
    __tablename__ = 'mycoupon'



    __authTables__={'shangjiazhanghao':'shangjia',}
    __authSeparate__='是'#后台列表权限
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    couponid=models.BigIntegerField  ( null=False, unique=False, verbose_name='优惠券id' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称' )
    couponnumber=models.CharField ( max_length=255,null=False, unique=False, verbose_name='券编号' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名' )
    fullamount=models.FloatField   ( null=False, unique=False,default='0', verbose_name='满额' )
    discountamount=models.FloatField   ( null=False, unique=False,default='0', verbose_name='优惠额' )
    startime=models.DateTimeField  (  null=True, unique=False, verbose_name='生效时间' )
    endtime=models.DateTimeField  (  null=True, unique=False, verbose_name='过期时间' )
    type=models.CharField ( max_length=255, null=True, unique=False, verbose_name='优惠券类型' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    status=models.CharField ( max_length=255, null=True, unique=False, verbose_name='状态' )
    shangjiazhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='商户名称' )
    '''
    userid=BigInteger
    couponid=BigInteger
    name=VARCHAR
    couponnumber=VARCHAR
    tablename=VARCHAR
    fullamount=Float
    discountamount=Float
    startime=DateTime
    endtime=DateTime
    type=VARCHAR
    remark=VARCHAR
    status=VARCHAR
    shangjiazhanghao=VARCHAR
    '''
    class Meta:
        db_table = 'mycoupon'
        verbose_name = verbose_name_plural = '我的优惠券'
class chargerecord(BaseModel):
    __doc__ = u'''chargerecord'''
    __tablename__ = 'chargerecord'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户名' )
    role=models.CharField ( max_length=255,null=False, unique=False, verbose_name='角色' )
    amount=models.FloatField   ( null=False, unique=False, verbose_name='金额' )
    '''
    userid=BigInteger
    username=VARCHAR
    role=VARCHAR
    amount=Float
    '''
    class Meta:
        db_table = 'chargerecord'
        verbose_name = verbose_name_plural = '充值记录表'
class storeup(BaseModel):
    __doc__ = u'''storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    refid=models.BigIntegerField  (  null=True, unique=False, verbose_name='商品id' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称' )
    picture=models.TextField   (  null=True, unique=False, verbose_name='图片' )
    type=models.CharField ( max_length=255, null=True, unique=False,default='1', verbose_name='类型' )
    inteltype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='推荐类型' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    '''
    userid=BigInteger
    refid=BigInteger
    tablename=VARCHAR
    name=VARCHAR
    picture=Text
    type=VARCHAR
    inteltype=VARCHAR
    remark=VARCHAR
    '''
    class Meta:
        db_table = 'storeup'
        verbose_name = verbose_name_plural = '收藏表'
class users(BaseModel):
    __doc__ = u'''users'''
    __tablename__ = 'users'



    __authTables__={}
    __authPeople__ = '是'
    __isAdmin__ = '是'
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户名' )
    password=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    role=models.CharField ( max_length=255, null=True, unique=False,default='管理员', verbose_name='角色' )
    image=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    '''
    username=VARCHAR
    password=VARCHAR
    role=VARCHAR
    image=Text
    '''
    class Meta:
        db_table = 'users'
        verbose_name = verbose_name_plural = '管理员'
class discussshangpinxinxi(BaseModel):
    __doc__ = u'''discussshangpinxinxi'''
    __tablename__ = 'discussshangpinxinxi'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=True, verbose_name=u'创建时间')
    refid=models.BigIntegerField  ( null=False, unique=False, verbose_name='关联表id' )
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    avatarurl=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    nickname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名' )
    content=models.TextField   ( null=False, unique=False, verbose_name='评论内容' )
    reply=models.TextField   (  null=True, unique=False, verbose_name='回复内容' )
    thumbsupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='赞' )
    crazilynum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='踩' )
    istop=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='置顶(1:置顶,0:非置顶)' )
    tuserids=models.TextField   (  null=True, unique=False, verbose_name='赞用户ids' )
    cuserids=models.TextField   (  null=True, unique=False, verbose_name='踩用户ids' )
    '''
    refid=BigInteger
    userid=BigInteger
    avatarurl=Text
    nickname=VARCHAR
    content=Text
    reply=Text
    thumbsupnum=Integer
    crazilynum=Integer
    istop=Integer
    tuserids=Text
    cuserids=Text
    '''
    class Meta:
        db_table = 'discussshangpinxinxi'
        verbose_name = verbose_name_plural = '商品信息评论'
