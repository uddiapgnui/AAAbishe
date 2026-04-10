import VueRouter from 'vue-router'
//引入组件
import Index from '../pages'
import Home from '../pages/home/home'
import Login from '../pages/login/login'
import Register from '../pages/register/register'
import Center from '../pages/center/center'
import Storeup from '../pages/storeup/list'
import AddrList from '../pages/shop-address/list'
import AddrAdd from '../pages/shop-address/addOrUpdate'
import Order from '../pages/shop-order/list'
import OrderConfirm from '../pages/shop-order/confirm'
import Cart from '../pages/shop-cart/list'
import payList from '../pages/pay'

import yonghuList from '../pages/yonghu/list'
import yonghuDetail from '../pages/yonghu/detail'
import yonghuAdd from '../pages/yonghu/add'
import shangjiaList from '../pages/shangjia/list'
import shangjiaDetail from '../pages/shangjia/detail'
import shangjiaAdd from '../pages/shangjia/add'
import shangpinfenleiList from '../pages/shangpinfenlei/list'
import shangpinfenleiDetail from '../pages/shangpinfenlei/detail'
import shangpinfenleiAdd from '../pages/shangpinfenlei/add'
import tousuleixingList from '../pages/tousuleixing/list'
import tousuleixingDetail from '../pages/tousuleixing/detail'
import tousuleixingAdd from '../pages/tousuleixing/add'
import shangpinxinxiList from '../pages/shangpinxinxi/list'
import shangpinxinxiDetail from '../pages/shangpinxinxi/detail'
import shangpinxinxiAdd from '../pages/shangpinxinxi/add'
import cuxiaohuodongList from '../pages/cuxiaohuodong/list'
import cuxiaohuodongDetail from '../pages/cuxiaohuodong/detail'
import cuxiaohuodongAdd from '../pages/cuxiaohuodong/add'
import tousufankuiList from '../pages/tousufankui/list'
import tousufankuiDetail from '../pages/tousufankui/detail'
import tousufankuiAdd from '../pages/tousufankui/add'
import tousuchuliList from '../pages/tousuchuli/list'
import tousuchuliDetail from '../pages/tousuchuli/detail'
import tousuchuliAdd from '../pages/tousuchuli/add'
import goodsinfoList from '../pages/goodsinfo/list'
import goodsinfoDetail from '../pages/goodsinfo/detail'
import goodsinfoAdd from '../pages/goodsinfo/add'
import commentinfoList from '../pages/commentinfo/list'
import commentinfoDetail from '../pages/commentinfo/detail'
import commentinfoAdd from '../pages/commentinfo/add'
import News from '../pages/news/news-list'
import NewsDetail from '../pages/news/news-detail'
import chatmessageList from '../pages/chatmessage/list'
import chatmessageDetail from '../pages/chatmessage/detail'
import chatmessageAdd from '../pages/chatmessage/add'
import friendList from '../pages/friend/list'
import friendDetail from '../pages/friend/detail'
import friendAdd from '../pages/friend/add'
import couponList from '../pages/coupon/list'
import couponDetail from '../pages/coupon/detail'
import couponAdd from '../pages/coupon/add'
import mycouponList from '../pages/mycoupon/list'
import mycouponDetail from '../pages/mycoupon/detail'
import mycouponAdd from '../pages/mycoupon/add'
import chargerecordList from '../pages/chargerecord/list'
import chargerecordDetail from '../pages/chargerecord/detail'
import chargerecordAdd from '../pages/chargerecord/add'
import discussshangpinxinxiList from '../pages/discussshangpinxinxi/list'
import discussshangpinxinxiDetail from '../pages/discussshangpinxinxi/detail'
import discussshangpinxinxiAdd from '../pages/discussshangpinxinxi/add'

const originalPush = VueRouter.prototype.push
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}

//配置路由
export default new VueRouter({
	routes:[
		{
      path: '/',
      redirect: '/index/home'
    },
		{
			path: '/index',
			component: Index,
			children:[
				{
					path: 'home',
					component: Home
				},
				{
					path: 'center',
					component: Center,
				},
				{
					path: 'pay',
					component: payList,
				},
				{
					path: 'storeup',
					component: Storeup
				},
                {
                    path: 'shop-address/list',
                    component: AddrList
                },
                {
                    path: 'shop-address/addOrUpdate',
                    component: AddrAdd
                },
				{
					path: 'shop-order/order',
					component: Order
				},
				{
					path: 'cart',
					component: Cart
				},
				{
					path: 'shop-order/orderConfirm',
					component: OrderConfirm
				},
				{
					path: 'yonghu',
					component: yonghuList
				},
				{
					path: 'yonghuDetail',
					component: yonghuDetail
				},
				{
					path: 'yonghuAdd',
					component: yonghuAdd
				},
				{
					path: 'shangjia',
					component: shangjiaList
				},
				{
					path: 'shangjiaDetail',
					component: shangjiaDetail
				},
				{
					path: 'shangjiaAdd',
					component: shangjiaAdd
				},
				{
					path: 'shangpinfenlei',
					component: shangpinfenleiList
				},
				{
					path: 'shangpinfenleiDetail',
					component: shangpinfenleiDetail
				},
				{
					path: 'shangpinfenleiAdd',
					component: shangpinfenleiAdd
				},
				{
					path: 'tousuleixing',
					component: tousuleixingList
				},
				{
					path: 'tousuleixingDetail',
					component: tousuleixingDetail
				},
				{
					path: 'tousuleixingAdd',
					component: tousuleixingAdd
				},
				{
					path: 'shangpinxinxi',
					component: shangpinxinxiList
				},
				{
					path: 'shangpinxinxiDetail',
					component: shangpinxinxiDetail
				},
				{
					path: 'shangpinxinxiAdd',
					component: shangpinxinxiAdd
				},
				{
					path: 'cuxiaohuodong',
					component: cuxiaohuodongList
				},
				{
					path: 'cuxiaohuodongDetail',
					component: cuxiaohuodongDetail
				},
				{
					path: 'cuxiaohuodongAdd',
					component: cuxiaohuodongAdd
				},
				{
					path: 'tousufankui',
					component: tousufankuiList
				},
				{
					path: 'tousufankuiDetail',
					component: tousufankuiDetail
				},
				{
					path: 'tousufankuiAdd',
					component: tousufankuiAdd
				},
				{
					path: 'tousuchuli',
					component: tousuchuliList
				},
				{
					path: 'tousuchuliDetail',
					component: tousuchuliDetail
				},
				{
					path: 'tousuchuliAdd',
					component: tousuchuliAdd
				},
				{
					path: 'goodsinfo',
					component: goodsinfoList
				},
				{
					path: 'goodsinfoDetail',
					component: goodsinfoDetail
				},
				{
					path: 'goodsinfoAdd',
					component: goodsinfoAdd
				},
				{
					path: 'commentinfo',
					component: commentinfoList
				},
				{
					path: 'commentinfoDetail',
					component: commentinfoDetail
				},
				{
					path: 'commentinfoAdd',
					component: commentinfoAdd
				},
				{
					path: 'news',
					component: News
				},
				{
					path: 'newsDetail',
					component: NewsDetail
				},
				{
					path: 'chatmessage',
					component: chatmessageList
				},
				{
					path: 'chatmessageDetail',
					component: chatmessageDetail
				},
				{
					path: 'chatmessageAdd',
					component: chatmessageAdd
				},
				{
					path: 'friend',
					component: friendList
				},
				{
					path: 'friendDetail',
					component: friendDetail
				},
				{
					path: 'friendAdd',
					component: friendAdd
				},
				{
					path: 'coupon',
					component: couponList
				},
				{
					path: 'couponDetail',
					component: couponDetail
				},
				{
					path: 'couponAdd',
					component: couponAdd
				},
				{
					path: 'mycoupon',
					component: mycouponList
				},
				{
					path: 'mycouponDetail',
					component: mycouponDetail
				},
				{
					path: 'mycouponAdd',
					component: mycouponAdd
				},
				{
					path: 'chargerecord',
					component: chargerecordList
				},
				{
					path: 'chargerecordDetail',
					component: chargerecordDetail
				},
				{
					path: 'chargerecordAdd',
					component: chargerecordAdd
				},
				{
					path: 'discussshangpinxinxi',
					component: discussshangpinxinxiList
				},
				{
					path: 'discussshangpinxinxiDetail',
					component: discussshangpinxinxiDetail
				},
				{
					path: 'discussshangpinxinxiAdd',
					component: discussshangpinxinxiAdd
				},
			]
		},
		{
			path: '/login',
			component: Login
		},
		{
			path: '/register',
			component: Register
		},
	]
})
