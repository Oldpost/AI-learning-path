## 一、安装以及概述

### 数据库：
泛指关系型数据库管理系统(RDBMS)
面向关系
关系结构模型数据库：使用二维表格来存储数据（关系型）

### 常见的关系型数据库：<br>
Oracle(神喻)：甲骨文（市场占有率最高）<br>
DB2：IBM<br>
SQL Server：微软<br>
Sybase：赛尔斯<br>
MySQL：甲骨文

### 理解数据库：
- RDBMS = 管理员(manager) + 仓库(database)
- database = 数据库 (DB)
- table:
    1. 表结构：定义表的列名和列类型  
    2. 表记录：一行一行的记录

## 二、SQL：操作关系型数据库的编程语言
### 安装
下载最新的社区版本，能安装development 版本最好，否则安装full版本
#### Mysql 启动和停止：
>net start mysql80  
>net stop mysql80


### 客户端连接(需要先启动MySQL80)  
1. 客户端命令行工具：MySQL8.0 command Line Client
2. 命令行指令执行:   
    先配置环境变量，确保能执行指令:  
    ``C:\Program Files\MySQL\MySQL Server 8.0\bin  ``
    
    命令行执行指令：  
    ``mysql [-h 127.0.0.1] [-P 3306] -u root -p  或者 mysql -u root -p``

