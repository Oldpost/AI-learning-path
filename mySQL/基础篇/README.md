
# SQL通用语言

1. 单行或多行书写，以分号结尾;
2. SQL可以使用空格/缩进增强语句的可读性
3. MySQL数据库的SQL语句**不区分大小写**,关键字建议使用大小写
4. 注释：
    - 单行注释：-- 注释内容 或 # 注释内容 (MySQL特有)
    - 多行注释：/* 注释内容 */

## SQL分类
- DDL：数据定义语言，用来定义数据库对象(数据库、表、字段)
- DML：数据操作语言，对数据库表中的数据进行增删改
- DQL：数据查询语言，查询数据库中表的记录
- DCL：数据控制语言，创建数据库用户、控制数据库的访问权限

### DDL-定义数据库对象
- DDL-数据库操作

    查询：  
    ``SHOW DATABASES;``

    查询当前数据库：  
    ``SELECT DATABASE();``

    创建：（[]里面的内容是可选的）  
    ``CREATE DATABASE [IF NOT EXISTS] 数据库名 [DEFAULT CHARSET 字符集] [COLLATE 排序规则];``

    **注意：utf8为3字节,所以字符集推荐:utf8mb4（4字节）**

    例子  
    ``create database if not exists itheima default charset utf8mb4;``

    删除：  
    ``DROP DATABASE [IF EXISTS] 数据库名;``

    使用：  
    ``USE 数据库;``

- DDL-操作表

    查询当前数据库所有表:
    ``SHOW TABLES;``

    查询表结构：
    ``DESC 表名；``

    查询指定表的建表语句：
    ``SHOW CREATE TABLE 表名;``

    创建表
    ```
    CREATE TABLE 表名(  
       字段1 字段1类型 [COMMENT 字段1注释],  
       字段2 字段2类型 [COMMENT 字段2注释],    
       ....  
    )[COMMENT 表注释];

    例子：  
    create table tb_user(  
        id int comment '编号',  
        name varchar(50) comment '姓名',  
        age int comment '年龄',  
        gender varchar(1) comment '性别'  
    ) comment '用户表';
    ```
    **最后一个字段后面没有逗号**

- DDL-表操作-数据类型

    **数值类型**
    ![数值类型](/static/images/数值类型.png "数值类型图")
    **精度指全部数值的长度，标度指小数点后的位数，eg: 123.45 精度就是5，标度就是2**

    ```
    例子:
    年龄age:可以用int,但是int占用的字节比较多，建议使用tinyint unsigned 表示0-255
    
    分数score：0-100之间，最多1位小数 可以用double: score double(4,1)
    ```

    **字符串类型**  
    ![字符串类型](/static/images/字符串.png "字符串类型图")
    定长和边长类型都要在后面加上参数，表示最多存储的字符长度  
    ``eg: varchar(20) 最多20``

    **定长是指当指定了字符存储长度，存储多少字符，也会占用指定的字符长度的空间，未占用的用空格进行补位**

    **日期时间类型**
    ![日期时间类型](/static/images/日期时间.png "日期时间类型图")

    ``birthday date``

    例子：
    ```
    create table emp(
        id int comment '编号',
        work_no varchar(10) comment '工号',
        name varchar(10) comment '姓名',
        gender char(1) comment '性别',
        age tinyint unsigned comment '年龄',
        idcard char(18) comment '身份证号',
        entry_date date comment '入职时间'
    ) comment '员工表'；
    ```

- DDL-表操作-修改

    添加字段  
    ``ALTER TABLE 表名 ADD 字段名 类型(长度) [COMMENT 注释] [约束];``

    修改:  
    - 修改数据类型：  
    ``ALTER TABLE 表名 MODIFY 字段名 新数据类型(长度); ``
    - 修改字段名和字段类型：  
    ``ALTER TABLE 表名 CHANGE 旧字段名 新字段名 类型(长度) [COMMENT 注释] [约束]; ``
    - 删除字段：  
    ``ALTER TABLE 表名 DROP 字段名;``
    - 修改表名：  
    ``ALTER TABLE 表名 RENAME TO 新表名;``
    - 删除指定表：  
    ``DROP TABLE [IF EXISTS] 表名;``
    - 删除指定表，并重新创建该表 ：（删除表数据，只留下表结构）  
    ``TRUNCATE TABLE 表名;``

### DML-数据库表中的数据进行
- DML-添加数据
    1. 给指定字段添加数据：  
    ``INSERT INTO 表名(字段名1,字段名2,...) VALUES(值1,值2,...)``
    2. 给全部字段添加数据：  
    ``INSERT INTO 表名 VALUES(值1,值2,...)``
    3. 批量添加数据：  
    ``INSERT INTO 表名(字段名1,字段名2,...) VALUES(值1,值2,...),(值1,值2,...),...;``  
    ``INSERT INTO 表名 VALUES(值1,值2,...),(值1,值2,...),...;``

    注意：
    >- 插入数据时，指定的字段顺序需要与值的顺序一一对应
    >- 字符串和日期类型数据应该包含在引号中
    >- 插入的数据大小，应该在字段的规定范围内

- DML-修改数据

    ``UPDATE 表名 SET 字段1=值1,字段2=值2,... [WHERE 条件];``

    注意：
    >update 语句条件可以有，没有条件时，修改整张表的指定字段对应的值数据

- DML-删除数据

    ``DELETE FROM 表名 [WHERE 条件];``   

    注意：
    >- delete 语句条件可以有，没有条件时，删除整张表的所有数据
    >- delete 语句不能删除某一个字段的值(可以用update设置为null)

### DQL-查询数据库中表的记录
<!-- 语法：SELECT FROM 表名 [WHERE 条件] [GROUP BY 分组字段列表] [HAVING 分组后条件列表] [ORDER BY 排序字段列表] [LIMIT 分页查询] -->

- 基本查询
    1. 查询多个字段：  
    ``SELECT 字段1,字段2... FROM 表名``  
    查询返回所有字段：  
    ``SELECT * FROM 表名``
    2. 设置别名(as 也可以省略)：  
    ``SELECT 字段1[AS 别名1],字段2[AS 别名2]... 表名[AS 别名]``
    3. 去除重复记录：  
    ``SELECT DISTINCT 字段1,字段2... FROM 表名``

- 条件查询：
    1. 语句:  
    ``SELECT 字段列表 FROM 表名 WHERE 条件列表``
    2. 条件：  
    ![DQL-条件](/static/images/dql-条件.png "条件及说明")
    例子：  
        ```
        select * from employee where age <= 20 && gender='女';
        <!-- 新版本between 没有了 -->
        select * from employee where between 15 and 20;
        <!-- 搜索姓名为2个字的，用两个下划线_表示占位2个 -->
        select * from employee where name like '__';
        <!-- 搜索身份证最后一位是x -->
        select * from employee where idcard like '%x';
        ```

- 聚合函数：
    1. 介绍  
    将一列数据作为一个整体，进行纵向计算
    2. 常见的聚合函数：  
    ![聚合函数](/static/images/聚合函数.png "聚合函数")
    3. 语法：  
    ``SELECT 聚合函数(字段列表) FROM 表名;``  
    **注意：null值不参与所有聚合函数运算**  
    例子：
        ```
        <!-- 统计员工数量 -->
        select count(*) from employee;
        <!-- 统计员工平均年龄 -->
        select avg(age) from employee;
        ```

- 分组查询：
    1. 语法：  
    ``SELECT 字段列表 FROM 表名 [WHERE 条件] GROUP BY 分组字段名 [HAVING 分组后过滤条件];``
    2. where 和 having 条件的区别：  
       - 执行时机不同：where是分组之前进行过滤，不满足where条件不参与分组，hanving是分组之后对结果进行过滤;
       - 判断条件不同：where不能对聚合函数进行判断，having可以；  

        例子：  
        ```
        <!-- 按性别分组，统计男性员工和女性员工数量 -->
        select gender,count(*) from employee group by gender;
        <!-- 查询年龄小于30的员工，根据性别分组，获取员工数量大于等于2的性别 -->
        select gender,count(*) from employee where age < 30 group by gender having count(*) >= 2;
        <!-- 给count(*) 起别名 -->
        select gender,count(*) gender_count from employee where age < 30 group by gender having gender_count >= 2;
        ```  
        **注意：执行顺序：where>聚合函数>hanving，分组之后查询的字段一般为聚合函数和分组字段，查询其他字段无意义**

- 排序查询
    1. 语句  
    ``SELECT 字段列表 FROM 表名 ORDER BY 字段1 排序方式,字段1 排序方式,...;``  
    **先按照第一个字段排序，如果第二个字段相同，则按照第2个....**
    2. 排序方式：  
    ASC：升序(默认)  
    DESC：降序  
    例子：  
    ```
    <!-- 根据年龄进行升序排序 -->
    select * from employee order by age;
    <!-- 根据入职时间降序排序 -->
    select * from employee order by entry_date desc;
    <!-- 先按照年龄 升序，再根据入职时间降序 -->
    select * from employee order by age,entry_date desc;
    ```  

- 分页查询
    1. 语法  
    ``SELECT 字段列表 FROM 表名 LIMIT 起始索引,查询记录数;``  
    **注意：**
        - 起始索引从0开始，起始索引=(查询页码数 - 1) * 每页显示记录数
        - 分页查询是数据库的方言，不同的数据库有不同的实现，MySQL中是LIMIT
        - 如果查询的是第一页数据，起始索引可以省略，直接简写为LIMIT 查询记录数  

        例子：  
        ```
        <!-- 查询第2页，每页10条 -->
        select * from employee limit 10,10;
        ```

    案例：  
    ```
    <!-- 查询年龄为16 20 岁的女性员工信息 -->
    select * from employee where gender = '女' && age in(16,20);

    <!-- 查询性别为男,年龄在18-36之间的姓名为三个字的员工信息 -->
    select * from employee where gender = '男' && (age>=18 && age <= 36) && name like '___';

    <!-- 统计员工表中,年龄小于30岁的男员工和女员工 -->
    select gender,count(*) from employee where age < 30 group by gender;

    <!-- 查询所有年龄小于30岁的员工的姓名和年龄,并对查询结果按年龄升序排序,年龄相同按入职时间降序排序 -->
    select name,age from employee where age < 30 order by age,entry_date desc;

    <!-- 查询性别为男,且年龄在18-36岁的前3个员工信息，对查询结果按年龄升序排序,年龄相同则按照入职时间升序 -->
    select * from employee where gender='男' && age >= 18 && age <= 36  order by age,entry_date limit 2;
    ```

    执行顺序: from->where->group by->select->order by->limit

### DCL-管理数据库用户，控制权限
- DCL-查询用户  

    数据都存放在mysql 的 user表中  
    ```
    use mysql;
    <!-- 查询 -->
    select from user;
    ```
- DCL-创建用户  

    ``CREATE USER `用户名`@'主机名' IDENTIFIED BY '密码';``

    例子：  
    ```
    <!-- 创建 itcase 只能在当前主机localhost访问,密码1234567 -->
    create user 'itcase'@'localhost' identified by '1234567';

    <!-- 创建 itheima 可以在任意主机访问数据库,密码123456 -->
    create user 'itcase'@'%' identified by '123456';
    ```
- DCL-修改用户密码

    ``ALTER USER `用户名`@'主机名' IDENTIFIED WITH mysql native password BY '新密码';``

    例子：  
    ``alter user 'itheima'@'%' identified with mysql_native_password by '1234';``

- DCL-删除用户
    ``DROP USER `用户名`@'主机名'``

- DCL-权限控制  
    常见的为以下几种：
    ![权限控制](/static/images/权限控制.png "权限控制")

    1. 查询权限：  
        ``SHOW GRANTS FOR `用户名`@'主机名';``
    2. 授权权限：  
        ``GRANT 权限列表 ON 数据库名.表名 TO `用户名`@'主机名';``
    3. 撤销权限：  
        ``REVOKE 权限列表 ON 数据库名.表名 FROM `用户名`@'主机名';``
    
    例子：
    ```
    <!-- 查询权限 -->
    show grants for 'heima'@'localhost';

    <!-- 授权itcase数据库下的所有表的所有权限 -->
    grant all on itcase.* to 'heima'@'localhost';

    <!-- 撤销itcase数据库下的所有表的所有权限 -->
    revoke all on itcase.* from 'heima'@'localhost';
    ```

    **注意：**
    - 多个授权之间，使用逗号,隔开
    - 授权时，数据库名和表名可以使用*,进行通配，代表所有

## 函数
语法：  
``select 函数``
### 字符串函数
常见的为以下几种：
![字符串函数](/static/images/字符串函数.png "字符串函数")

### 数值函数
常见的为以下几种：
![数值函数](/static/images/数值函数.png "数值函数")
例子：      
```
<!-- 返回一个6位的随机数 -->
select lpad(round(rand()*1000000,0),6,'0');
```
### 日期函数
常见的为以下几种：
![日期函数](/static/images/日期函数.png "日期函数")
例子：      
```
<!-- 求所有员工的入职天数并 降序排序-->
select name,datediff(now(),entry_date) entry_days from employee order by entry_days desc;
```
### 流程函数
实现条件筛选，提高语句的效率。常见的有：
![流程函数](/static/images/流程函数.png "流程函数")
例子：      
```
<!-- 查询emp表中员工的姓名和性别，如果是女性，展示女强人，男性展示男精英-->
select name,if(gender='男','男精英','女强人') from employee；
```

## 约束
### 概述
1. 概念  
    作用于表中字段上的规则，用于限制存储在表中的数据
2. 目的
    保证数据库中数据的正确、有效性和完整性
3. 分类
    - **非空约束-关键字：NOT NULL**  
    限制该字段的数据不为NULL
    - **唯一约束-关键字：UNIQUE**    
    保证该字段的所有数据都是唯一的，不重复的
    - **主键约束-关键字：PRIMARY KEY**    
    主键是一行数据的唯一标识，要求非空且唯一
    - **默认约束-关键字：DEFAULT**    
    保存数据时，如果未指定该字段的值，则采用默认值
    - **检查约束(8.0.16版本之后)-关键字：CHECK**    
    保证字段值满足某一个条件
    - **外键约束-关键字：FOREIGN KEY**    
    用来让两张表的数据之间建立连接，保证数据的一致性和完整性

    **注意：**
    >约束是作用在表中字段上的，可以在建表或者修改表的时候添加约束
    >约束可以是多个，用空格隔开
### 约束演示
根据需求完成表结构的创建
![约束案例需求](/static/images/约束案例需求.png "约束案例需求")
```
create table user(
    id int primary key auto_increment comment '主键',
    name varchar(10) not null unique  comment '姓名',
    age int check ( age > 0 && age <= 120) comment '年龄',
    status char(1) default '1' comment '状态',
    gender char(1) comment  '性别'
) comment  '用户表';

<!-- 插入数据 -->
insert into user(name, age, status, gender) values ('Toml1',19,'1','男'),('Toml2',25,'0','男');

<!-- 插入数据，会报错，name 值不能是null -->
insert into user(name, age, status, gender) values (null,19,'1','男');
```
### 外键约束
概念：用来让两张表的数据之间建立连接，保证数据的一致性和完整  

例如：部门表和员工表
![外键约束](/static/images/外键约束.png "外键约束")
**注意：上述两张表在数据库层面并未建立外键连接，所以无法保证数据的一致性和完整性**

#### 建立外键约束
- 添加外键
    语法：  
    ```
    <!-- 创建时 -->
    CREATE TABLE 表名
        (字段名1，数据类型),
        (字段名2，数据类型),
        ...
        [CONSTRAINT] [外键名称] FOREIGN KEY(外键字段名) REF 主表(主表列名);

    <!-- 修改时 -->
    ALTER TABLE 表名 ADD CONSTRAINT 外键名称 FOREIGN KEY(外键字段名) REFERENCES 主表(主表列名);
    ```

    两个表建立外键链接:  
    ``alter table emp add constraint fk_emp_dept_id foreign key(dept_id) references dept(id);``

- 删除外键
    语法：  
    ``ALTER TABLE 表名 DROP FOREIGN KEY 外键名称;``

- 外键行为规则
    ![外键约束行为](/static/images/外键约束行为.png "外键约束行为")
    ``ALTER TABLE 表名 ADD CONSTRAINT 外键名称 FOREIGN KEY(外键字段名) REFERENCES 主表(主表列名) ON UPDATE CASCADE ON DELETE CASCADE;``

    **需要修改外键约束行为规则，需要先删除链接在创建新的**

## 多表查询
### 多表关系
根据业务需求，表之间的联系分为这几种：
1. 一对多(多对一)  
    案例：例如闩和员工  
    实现：**在多的一方建立外键，指向一的一方的主键**
2. 多对多  
    案例：学生与课程  
    实现：**建立一张中间表，中间表至少包含两个外键，分别关联两方主键**
    ![学生和课程](/static/images/学生和课程.png "学生和课程")
    
3. 一对一  
    案例：用户与用户详情的关系  
    关系：一对一关系，多用于单表拆分，将一张表的基础字段放在一张表中，其他详情字段放在另一张表中，以提升操作效率  
    实现：**在任意一方加入外键，关联另外一方的主键，并且设置外键为唯一的(UNIQUE)**
    ![一对一单表拆分](/static/images/一对一单表拆分.png "学生和课一对一单表拆分程")
    
### 多表查询概述
- 概述
    <!-- 这时返回的数据会是两个关联表的乘积，简称笛卡尔积 -->
    ``SELECT 字段列表 FROM TABLE1 , TABLE2...``
    概述：指从多张表中查询数据  
    笛卡尔积：在数学中，两个集合A集合 和 B集合的所有组合情况 **(在多表查询时，需要消除无效的笛卡尔积)**  

    例子：  
    ```
    <!-- 通过where 消除无效的笛卡尔积 -->
    select * from emp,dept where emp.dept_id = dept.id;
    ```
- 分类  
    - 连接查询
        - 内连接：相当于查询A、B交集部分的数据
        - 外连接
            - 左外连接：查询**左表**所有数据，以及两张表交集部分的数据
            - 右外连接：查询**右表**所有数据，以及两张表交集部分的数据
        - 自连接：当前表与自身的连接查询，自连接必须使用表别名
    - 子查询
### 内连接
<!-- 概述：查询A、B交集部分的数据 -->
- 隐式内连接  
``SELECT 字段列表 FROM 表1,表2 WHERE 条件...; ``
- 显式内连接  
``SELECT 字段列表 FROM 表1 [INNER] JOIN 表2 ON 连接条件...; ``  
例子：  
```
<!-- 查询每一个员工的姓名以及关联的部门的名称(隐式) -->
select emp.name,dept.name from emp,dept where emp.dept_id = dept.id;
select e.name,d.name from emp e,dept d where e.dept_id = d.id;

<!-- 查询每一个员工的姓名以及关联的部门的名称(显示) -->
select emp.name,dept.name from emp inner join dept on emp.dept_id = dept.id;
```
### 外连接
- 左外连接：  
    ``SELECT 字段列表 FROM 表1 LEFT [OUTER] JOIN 表2 ON 连接条件...; ``
- 右外连接：  
    ``SELECT 字段列表 FROM 表1 RIGHT [OUTER] JOIN 表2 ON 连接条件...; ``  
    
例子：  
```
<!-- 查询emp的全部信息以及关联的部门的名称 -->
select emp.id,emp.name,dept.name from emp left outer join dept on emp.dept_id = dept.id;

<!-- 查询dept的全部信息以及关联的员工的名称 -->
select dept.*,emp.name from emp right outer join dept on emp.dept_id = dept.id;
```
### 自连接
``SELECT 字段列表 FROM 表1 [AS] 别名1 JOIN 表2 [AS] 别名2 ON 连接条件...; ``

例子：  
```
<!-- 查询员工以及所属领导的名字 -->
select a.name,b.name from emp a left join emp b on a.manager_id = b.id;
```
**注意：加left 会返回左表全部数据，包括条件不满足的数据，不加left只返回满足条件的数据**
### 联合查询-union,union all
对于union查询，就是把多次查询结果合并起来，形成一个新的查询结果集  

语法：  
``SELECT 字段列表 FROM 表A UNION [ALL] SELECT 字段列表 FROM 表B...;``

例子：
```
<!-- 将薪资大于10000以及年龄大于30的员工查询出来 -->
select name,salary,age from emp where salary > 10000 union select name,salary,age from emp where age > 30;
```

**注意：**

>- union all 不会去重，只是简单的合并。
>- 多张表的列数和字段类型必须保持一致，才能使用union
### 子查询
- 概念：SQL语句中嵌套SELECT语句，称为嵌套查询，又称子查询  
    ``SELECT * FROM 表1 WHERE column1=(SELECT column1 FROM 表2);``  

- 根据子查询结果不同，分为：
    - 标量子查询(子查询结果为单个值)  
        常用操作符：=、 <>、 >、 >=、 < 、<=
    - 列子查询(子查询结果为一列)  
        常用操作符：  
        - IN：在指定的集合范围内，多选一
        - NOT IN：不在指定的集合范围之内
        - ANY：子查询返回列表中，有任意一个满足即可
        - SOME：与ANY相同，使用SOME的地方都可以使用ANY
        - ALL：子查询返回列表的所有值都必须满足
    - 行子查询(子查询结果为一行)  
        常用操作符：= 、<> 、IN 、NOT IN  
        **(a,b)=(c,d) 表示a=c 并且 b=d**
    - 表子查询(子查询结果为多行多列)  
        常用操作符：IN
- 根据子查询位置，分为：WHERE之后、FROM之后、SELECT之后

**注意：子查询外部的语句可以是INSERT/UPDATE/DELETE/SELECT的任何一个**  

例子：  
```
<!-- 查询市场部所有的员工信息(标量子查询) -->
select * from emp where dept_id=(select id from dept where name = '市场部');

<!-- 查询销售部和市场部的所有员工信息（列子） -->
select * from emp where dept_id in (select id from dept where name='销售部' || name='市场部');

<!-- 查询比研发部任意一人工资高的员工信息（列子） -->
select * from emp where salary > any (select salary from emp where dept_id = (select id from dept where name = '研发部'));

<!-- 查询与张无忌薪资和直属领导相同的员工信息(行子) -->
select * from emp where (salary,manager_id) = (select salary,manager_id from emp where name = '张无忌');

<!-- 查询与张无忌、珠儿职位和薪资相同的员工 -->
<!-- () in () 表示job和salary 要等于子查询结果其中某一行的数据 -->
select * from emp where (job,salary) in (select job,salary from emp where name = '张无忌' or name = '珠儿');

<!-- 查询入职时间为2004-01-01之后的员工以及对应的部门 -->
select e.name '姓名',e.entry_date '入职时间',d.name '部门' from (select * from emp where entry_date > '2004-01-01') e left join dept d on e.dept_id = d.id;
```
### 多表查询案例
```
<!-- 查询员工的姓名、年龄、职位、部门信息(隐式内连接) -->
select e.name,e.age,e.job,d.name from emp e,dept d where e.dept_id = d.id;

<!-- 查询年龄小于30岁的员工的姓名、年龄、职位、部门信息(显式内连接) -->
select e.name,e.age,e.job,d.name from emp e join dept d on e.dept_id = d.id where e.age < 30;

<!-- 查询所有员工的部门ID 和 名称 -->
select e.name '姓名', e.dept_id '部门ID',d.name '部门名称' from emp e left join dept d on  e.dept_id = d.id;

<!-- 查询拥有员工的部门ID 和 名称 -->
select distinct d.id,d.name from emp e join dept d on e.dept_id = d.id;
select d.id,d.name from dept d join emp e on e.dept_id = d.id;

<!-- 查询年龄大于30岁的员工信息，及其部门名称，如果没有分配部门也要展示 -->
select e.*,d.name from emp e left join dept d on e.dept_id = d.id where e.age > 30;

<!-- 查询所有员工的薪资等级 -->
select e.name,e.salary,s.grade,s.losal,s.hisal '薪资等级' from emp e left join salgrade s on e.salary >= s.losal && e.salary <= s.hisal;
<!-- 不可以实现，in 表示等于，不是在这两个值的区间 -->
select e.name,e.salary,s.grade,s.losal,s.hisal '薪资等级' from emp e left join salgrade s on e.salary in(s.losal, s.hisal) ; 

<!-- 查询“研发部”所有员工及工资等级 -->
select e.name,e.job,e.salary,s.grade from emp e left join salgrade s on  e.salary >= s.losal && e.salary <= s.hisal  where e.dept_id = (select id from dept where name = '研发部');
<!-- 也可以这样 -->
select e.name,e.job,e.salary,s.grade from emp e,dept d,salgrade s where d.name = '研发部' && e.dept_id = d.id && (e.salary >= s.losal && e.salary <= s.hisal);

<!-- 查询比平均工资高的员工 -->
select * from emp where salary > (select avg(salary) from emp);

<!-- 查询低于本部门平均工资的员工 -->
select * from emp e1 where e1.salary < (select avg(e2.salary) from emp e2 where e2.dept_id = e1.dept_id);

<!-- 查询所有的部门信息，并统计部门的员工人数 -->
<!-- 统计指定部门的人数 -->
select d.*,(select count(*) from emp where emp.dept_id = d.id) '员工人数' from dept d;

<!-- 查询所有学生的选课情况，展示出学生名称，学号，课程名称 -->
select s.name,s.no,c.name from student s,student_course sc,course c where s.id = sc.student_id && c.id = sc.course_id;
```

## 事务
### 事务简介
事务是一组操作的集合，是不可分割的操作单位，事务把所有操作作为一个整体一起向系统提交或撤销操作请求，即这些操作**要么同时成功，要么同时失败**。

案例：银行转账：查询张三账户余额 -> 张三账户-1000 -> 李四账户+1000  
只要这个流程某一步出错，就会回滚事务，保证数据的准确性和完整性  
**默认MySQL的事务是自动提交的，即当执行一条DML语句，MySQL 会立即隐式的提交事务**

### 事务操作
创建创建账户和插入数据
```
create table account(
    id int primary key auto_increment comment '主键ID',
    name varchar(10) comment '姓名',
    money int comment '余额'
) comment '账户表';
insert into account(id, name, money) values 
        (null, '张三', 2000),
        (null, '李四', 2000);
```

转账操作：张三给李四转账1000，并抛出异常
```
<!-- 1.查询张三账户余额 -->
select * from account where name = '张三';

<!-- 2.将张三的账户余额-1000 -->
update account set money = money - 1000 where name = '张三';

<!-- 执行到这里会报错，但是此时前面的操作已经完成 -->
抛出异常...

<!-- 3.将李四的账户余额+1000 -->
update account set money = money + 1000 where name = '李四';
```

**MySQL中每一条语句都是一个事务**  

#### 控制事务
- 查看/设置事务提交方式
    ```
    SELECT @@auto0commit;
    SET @@autocommit = 0; // 提交方式改为手动
    ```
- 开启事务  
    ``START TRANSACTION 或 BEGIN;``
- 提交事务  

    ``COMMIT;``
- 回滚事务  

    ``ROLLBACK;``
- 演示操作  

    - 方式一：

        ```
        select @@autocommit;

        <!-- 设置事务为手动提交 -->
        set @@autocommit = 0;

        <!-- 1.查询张三账户余额 -->
        select * from account where name = '张三';

        <!-- 2.将张三的账户余额-1000 -->
        update account set money = money - 1000 where name = '张三';

        <!-- 执行到这里会报错，但是此时前面的操作已经完成 -->
        抛出异常...

        <!-- 3.将李四的账户余额+1000 -->
        update account set money = money + 1000 where name = '李四';

        <!-- 提交事务 -->
        commit;

        <!-- 回滚事务 -->
        rollback;
        ```
        在业务执行操作过程中，设置事务为手动提交，只要事务执行成功，就可以手动执行commit提交事务。此时MySQL会把刚刚执行过的事务语句结果更新到数据库，如果事务执行失败(报错)，就手动执行rollback回滚事务。

    - 方式二：
        ```
        select @@autocommit;

        <!-- 设置事务为手动提交 -->
        set @@autocommit = 1;

        <!-- 开启事务 -->
        start transaction;
        <!-- 1.查询张三账户余额 -->
        select * from account where name = '张三';

        <!-- 2.将张三的账户余额-1000 -->
        update account set money = money - 1000 where name = '张三';

        <!-- 执行到这里会报错，但是此时前面的操作已经完成 -->
        抛出异常...

        <!-- 3.将李四的账户余额+1000 -->
        update account set money = money + 1000 where name = '李四';

        <!-- 提交事务 -->
        commit;

        <!-- 回滚事务 -->
        rollback;
        ```
        在业务执行操作过程中，开启事务，只要事务执行成功，就可以手动执行commit提交事务。此时MySQL会把刚刚执行过的事务语句结果更新到数据库，如果事务执行失败(报错)，就手动执行rollback回滚事务。
### 事务四大特性（ACID）
- 原子性(**A**tomicity)：事务是不可分割的最小操作单元，要么全部成功，要么全部失败
- 一致性(**C**onsistency)：事务完成时，必须使所有的数据都保持一致状态
- 隔离性(**I**solation)：依赖数据库系统提供的隔离机制，保证事务在不受到外部并发操作影响的独立环境下运行
- 持久性(**D**urability)：事务一旦提交或回滚，他对数据库中的数据的改变就是永久的
### 并发事务问题
指A、B事务在同时操作同一张表时引发的事务问题
- 脏读：一个事物读取到另一个事物还未提交的数据
- 不可重复读：一个事务先后读取同一条记录，但两次读取的数据不同
- 幻读：一个事务按照条件查询时未查到数据，但是在插入数据时又发现这条数据已经存在
### 事务隔离级别
解决并发事务所引发的问题，级别分类：
- Read uncommitted：脏读、不可重复读、幻读都可能出现
- Read committed：不可重复读、幻读都可能出现
- Repeatable Read(默认)：幻读可能出现
- Serializable：NULL，不会出现并发事务

**Serializable隔离级别最高但是性能最差，Read uncommitted隔离级别最低但是性能最高**

#### 查看和设置隔离级别
- 查看  
    ``SELECT @@TRANSACTION_ISOLATION;``
- 设置  
    ``SET [SESSION | GLOBAL] TRANSACTION ISOLACTION LEVEL {READ UNCOMMITTED | READ COMMITTED | REPEATABLE READ | ZERIALIZABLE}``
