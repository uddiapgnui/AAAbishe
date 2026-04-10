<template>
	<div :style='{"padding":"22px 28px"}'>
		<el-form
			:style='{"border":"1px solid  #FFFFFF","padding":"50px 30px","boxShadow":"none","borderRadius":"32px","flexWrap":"wrap","background":"#f1f7fd","display":"flex"}'
			class="add-update-preview"
			ref="ruleForm"
			:model="ruleForm"
			label-width="180px"
		>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='yonghu'"  label="用户账号" prop="yonghuzhanghao">
					<el-input v-model="ruleForm.yonghuzhanghao" :readonly="ro.yonghuzhanghao" placeholder="用户账号" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='yonghu'"  label="用户姓名" prop="yonghuxingming">
					<el-input v-model="ruleForm.yonghuxingming" :readonly="ro.yonghuxingming" placeholder="用户姓名" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}' v-if="flag=='yonghu'"  label="性别" prop="xingbie">
					<el-select filterable v-model="ruleForm.xingbie" :disabled="ro.xingbie" placeholder="请选择性别">
						<el-option
							v-for="(item,index) in yonghuxingbieOptions"
							v-bind:key="index"
							:label="item"
							:value="item">
						</el-option>
					</el-select>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}' v-if="flag=='yonghu'" label="头像" prop="touxiang">
					<file-upload
						tip="点击上传头像"
						action="file/upload"
						:limit="1"
						:multiple="false"
						:fileUrls="ruleForm.touxiang?ruleForm.touxiang:''"
						@change="yonghutouxiangUploadChange"
					></file-upload>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='yonghu'"  label="手机号码" prop="shoujihaoma">
					<el-input v-model="ruleForm.shoujihaoma" :readonly="ro.shoujihaoma" placeholder="手机号码" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='yonghu'"  label="学院名称" prop="xueyuanmingcheng">
					<el-input v-model="ruleForm.xueyuanmingcheng" :readonly="ro.xueyuanmingcheng" placeholder="学院名称" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='yonghu'"  label="专业名称" prop="zhuanyemingcheng">
					<el-input v-model="ruleForm.zhuanyemingcheng" :readonly="ro.zhuanyemingcheng" placeholder="专业名称" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='yonghu'"  label="班级" prop="banji">
					<el-input v-model="ruleForm.banji" :readonly="ro.banji" placeholder="班级" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='shangjia'"  label="商家账号" prop="shangjiazhanghao">
					<el-input v-model="ruleForm.shangjiazhanghao" :readonly="ro.shangjiazhanghao" placeholder="商家账号" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='shangjia'"  label="店铺名称" prop="dianpumingcheng">
					<el-input v-model="ruleForm.dianpumingcheng" :readonly="ro.dianpumingcheng" placeholder="店铺名称" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='shangjia'"  label="负责人" prop="fuzeren">
					<el-input v-model="ruleForm.fuzeren" :readonly="ro.fuzeren" placeholder="负责人" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}' v-if="flag=='shangjia'" label="头像" prop="touxiang">
					<file-upload
						tip="点击上传头像"
						action="file/upload"
						:limit="1"
						:multiple="false"
						:fileUrls="ruleForm.touxiang?ruleForm.touxiang:''"
						@change="shangjiatouxiangUploadChange"
					></file-upload>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='shangjia'"  label="联系电话" prop="lianxidianhua">
					<el-input v-model="ruleForm.lianxidianhua" :readonly="ro.lianxidianhua" placeholder="联系电话" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}'   v-if="flag=='shangjia'"  label="店铺地址" prop="dianpudizhi">
					<el-input v-model="ruleForm.dianpudizhi" :readonly="ro.dianpudizhi" placeholder="店铺地址" clearable></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}' v-if="flag=='users'" label="用户名" prop="username">
					<el-input v-model="ruleForm.username" placeholder="用户名"></el-input>
				</el-form-item>
				<el-form-item :style='{"width":"50%","margin":"10px 0px 10px 0 ","display":"flex"}' v-if="flag=='users'" label="头像" prop="image">
					<file-upload
						tip="点击上传头像"
						action="file/upload"
						:limit="1"
						:multiple="false"
						:fileUrls="ruleForm.image?ruleForm.image:''"
						@change="usersimageUploadChange"
					></file-upload>
				</el-form-item>
				<el-form-item :style='{"padding":"0 30px","margin":"30px  auto 0 auto","flexWrap":"wrap","background":"none","display":"flex","width":"auto","justifyContent":"center"}'>
					<el-button class="btn3" type="primary" @click="onUpdateHandler">
						<span class="icon iconfont icon-queren15"></span>
						确定 
					</el-button>
				</el-form-item>
		</el-form>
	</div>
</template>
<script>
// 校验引入
	import { 
		isNumber,
		isMobile,
	} from "@/utils/validate";

	export default {
		data() {
			return {
				ruleForm: {},
				ro: {},
				flag: '',
				usersFlag: false,
				yonghuxingbieOptions: [],
			};
		},
		mounted() {
			var table = this.$storage.get("sessionTable");
			this.flag = table;
			this.$http({
				url: `${this.$storage.get("sessionTable")}/session`,
				method: "get"
			}).then(({ data }) => {
				if (data && data.code === 0) {
					if(table == 'yonghu') {
						this.ro = {
							yonghuzhanghao: false,
							mima: false,
							yonghuxingming: false,
							xingbie: false,
							touxiang: false,
							shoujihaoma: false,
							xueyuanmingcheng: false,
							zhuanyemingcheng: false,
							banji: false,
							sfsh: false,
							shhf: false,
							money: false,
						}
					}
					if(table == 'shangjia') {
						this.ro = {
							shangjiazhanghao: false,
							mima: false,
							dianpumingcheng: false,
							fuzeren: false,
							touxiang: false,
							lianxidianhua: false,
							dianpudizhi: false,
							sfsh: false,
							shhf: false,
							money: false,
						}
					}

					this.ruleForm = data.data;
				} else {
					this.$message.error(data.msg);
				}
			});
			this.yonghuxingbieOptions = "男,女".split(',')
		},
		methods: {
			yonghutouxiangUploadChange(fileUrls) {
				this.ruleForm.touxiang = fileUrls;
			},
			shangjiatouxiangUploadChange(fileUrls) {
				this.ruleForm.touxiang = fileUrls;
			},
			usersimageUploadChange(fileUrls) {
				this.ruleForm.image = fileUrls;
			},
			onUpdateHandler() {
				if((!this.ruleForm.yonghuzhanghao)&& 'yonghu'==this.flag){
					this.$message.error('用户账号不能为空');
					return
				}
				if((!this.ruleForm.mima)&& 'yonghu'==this.flag){
					this.$message.error('密码不能为空');
					return
				}
				if((!this.ruleForm.yonghuxingming)&& 'yonghu'==this.flag){
					this.$message.error('用户姓名不能为空');
					return
				}
				if(this.ruleForm.touxiang!=null) {
					this.ruleForm.touxiang = this.ruleForm.touxiang.replace(new RegExp(this.$base.url,"g"),"");
				}
				if((!this.ruleForm.shoujihaoma)&& 'yonghu'==this.flag){
					this.$message.error('手机号码不能为空');
					return
				}
				if('yonghu' ==this.flag && this.ruleForm.shoujihaoma&&(!isMobile(this.ruleForm.shoujihaoma))){
					this.$message.error(`手机号码应输入手机格式`);
					return
				}
				if('yonghu' ==this.flag && this.ruleForm.money&&(!isNumber(this.ruleForm.money))){
					this.$message.error(`余额应输入数字`);
					return
				}
				if((!this.ruleForm.shangjiazhanghao)&& 'shangjia'==this.flag){
					this.$message.error('商家账号不能为空');
					return
				}
				if((!this.ruleForm.mima)&& 'shangjia'==this.flag){
					this.$message.error('密码不能为空');
					return
				}
				if((!this.ruleForm.fuzeren)&& 'shangjia'==this.flag){
					this.$message.error('负责人不能为空');
					return
				}
				if(this.ruleForm.touxiang!=null) {
					this.ruleForm.touxiang = this.ruleForm.touxiang.replace(new RegExp(this.$base.url,"g"),"");
				}
				if('shangjia' ==this.flag && this.ruleForm.lianxidianhua&&(!isMobile(this.ruleForm.lianxidianhua))){
					this.$message.error(`联系电话应输入手机格式`);
					return
				}
				if('shangjia' ==this.flag && this.ruleForm.money&&(!isNumber(this.ruleForm.money))){
					this.$message.error(`余额应输入数字`);
					return
				}
				if('users'==this.flag && this.ruleForm.username.trim().length<1) {
					this.$message.error(`用户名不能为空`);
					return	
				}
				if(this.flag=='users'){
					this.ruleForm.image = this.ruleForm.image.replace(new RegExp(this.$base.url,"g"),"")
				}
				this.$http({
					url: `${this.$storage.get("sessionTable")}/update`,
					method: "post",
					data: this.ruleForm
				}).then(({ data }) => {
					if (data && data.code === 0) {
						if(this.flag=='users'){
							this.$storage.set('headportrait',this.ruleForm.image)
						}else {
							if(this.flag == 'yonghu') {
								this.$storage.set('headportrait',this.ruleForm.touxiang)
							}
							if(this.flag == 'shangjia') {
								this.$storage.set('headportrait',this.ruleForm.touxiang)
							}
						}
						this.$message({
							message: "修改信息成功",
							type: "success",
							duration: 1500,
							onClose: () => {
								window.location.reload();
							}
						});
					} else {
						this.$message.error(data.msg);
					}
				});
			},
		}
	};
</script>
<style lang="scss" scoped>
	.el-date-editor.el-input {
		width: auto;
	}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__label {
				padding: 0 10px;
				color: #365E77;
				white-space: nowrap;
				font-weight: 400;
				width: 180px;
				font-size: 16px;
				line-height: 40px;
				text-align: right;
			}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__content {
		margin-left: auto !important;
		margin: auto !important;
		align-content: flex-start;
		display: flex;
		width: 100%;
		justify-content: flex-start;
		align-items: flex-start;
		flex-wrap: wrap;
		height: 100%;
	}
	
	.add-update-preview .el-input /deep/ .el-input__inner {
				border: 1px solid #6579FE30;
				border-radius: 4px;
				padding: 0 12px;
				outline: none;
				color: #6579FE;
				background: none;
				width: 100%;
				font-size: 16px;
				height: 41px;
			}
	
	.add-update-preview .el-select /deep/ .el-input__inner {
				border: 1px solid #6579FE30;
				border-radius: 4px;
				padding: 0 12px;
				outline: none;
				color: #6579FE;
				background: none;
				width: 100%;
				font-size: 16px;
				height: 41px;
			}
	
	.add-update-preview .el-date-editor /deep/ .el-input__inner {
				border: 1px solid #6579FE30;
				border-radius: 4px;
				padding: 0 30px;
				outline: none;
				color: #6579FE;
				background: none;
				width: 100%;
				font-size: 16px;
				height: 41px;
			}
	
	.add-update-preview /deep/ .el-upload--picture-card {
		background: transparent;
		border: 0;
		border-radius: 0;
		width: auto;
		height: auto;
		line-height: initial;
		vertical-align: middle;
	}
	
	.add-update-preview /deep/ .el-upload-list .el-upload-list__item {
				border: 1px solid #6579FE30;
				cursor: pointer;
				border-radius: 4px;
				color: #6579FE;
				background: none;
				font-weight: 600;
				width: 100px;
				font-size: 30px;
				line-height: 100px;
				text-align: center;
				height: 100px;
			}
	
	.add-update-preview /deep/ .el-upload .el-icon-plus {
				border: 1px solid #6579FE30;
				cursor: pointer;
				border-radius: 4px;
				color: #6579FE;
				background: none;
				font-weight: 600;
				width: 100px;
				font-size: 30px;
				line-height: 100px;
				text-align: center;
				height: 100px;
			}
	
	.add-update-preview .el-textarea /deep/ .el-textarea__inner {
				border: 1px solid #6579FE30;
				border-radius: 4px;
				padding: 12px;
				outline: none;
				color: #6579FE;
				background: none;
				width: 100%;
				font-size: 16px;
				height: auto;
			}
	
	.add-update-preview .btn3 {
				border: 0px solid #206cb4;
				cursor: pointer;
				padding: 0 24px;
				margin: 4px;
				color: #fff;
				font-weight: bold;
				font-size: 16px;
				border-radius: 24px;
				outline: none;
				background: #6579FE;
				width: auto;
				min-width: 176px;
				height: 47px;
				.iconfont {
						margin: 0 2px;
						color: #fff;
						display: none;
						font-size: 16px;
						height: 40px;
					}
	}
	
	.add-update-preview .btn3:hover {
				opacity: 0.8;
			}
	.editor>.avatar-uploader {
		line-height: 0;
		height: 0;
	}
</style>
