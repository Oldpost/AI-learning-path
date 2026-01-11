云服务器：选择CentOS 7.6

安装：
finalshell

打开https://dev.mysql.com/downloads/file/?id=542360 

复制下载地址
https://dev.mysql.com/get/mysql84-community-release-el7-2.noarch.rpm

```
<!-- 下载mysql -->
https://dev.mysql.com/get/mysql84-community-release-el7-2.noarch.rpm

<!-- 安装文件,指定mysql下载路径 -->
rpm -ivh mysql84-community-release-el7-2.noarch.rpm

<!-- 可以通过指令查看安装的文件 -->
rpm -ql mysql84-community-release

<!-- 安装mysql -->
yum install mysql-server

<!-- 查看安装 -->
rpm -qa | grep mysql

<!-- 启动 -->
systemctl start mysqld

<!-- 重启 -->
systemctl restart mysqld

<!-- 停止 -->
systemctl stop mysqld

<!-- 查看mysql进程 -->
ps -efww | grep mysql

<!-- 查看3306端口 -->
netstat -ant | grep 3306

<!-- 查看登录密码 -->
cat /var/log/mysqld.log | grep -i password
<!-- 乱码 -->

<!-- 链接主机 -->
mysql -u root -p

<!-- 修改root登录密码 -->
alter user 'root'@'localhost' identified by 'xxxxx';

<!-- 设置MySQL 密码等级为最低级 -->
set global validate_password.policy = 0;

<!-- 创建用户，用于远程控制 -->
create user 'root'@'%' identified with caching_sha2_password by 'Dev..123456';
```