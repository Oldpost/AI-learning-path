# MySQL 进阶篇
## 存储引擎
### MySQL体系结构
![MySQL体系结构](/static/images/MySQL体系结构.png "MySQL体系结构")
- 连接层  
    最上层是一些客户端和链接服务，主要完成一些类似于连接处理、授权认证、及相关的安全方案。服务器也会为安全接入的每个客户端验证它所具有的操作权限。
- 服务层  
    第二层架构主要完成大多数的核心服务功能，如SQL接口，并完成缓存的查询，SQL的分析和优化，部分内置函数的执行。所有跨存储引擎的功能也在这一层实现，如过程、函数等。
- 引擎层  
    存储引擎真正的负责了MySQL中数据的存储和提取，服务器通过API和存储引擎进行通信。不同的存储引擎具有不同的功能，这样我们可以根据自己的需要，来选取合适的存储引擎。
- 存储层  
    主要是将数据存储在文件系统之上，并完成与存储引擎的交互。
### 存储引擎简介
存储引擎就是存储数据、建立索引、更新/查询数据等技术的实现方式。存储引擎是基于表的，而不是基于库的，所以存储引擎也可被称为表类型。  

5.5版本之后，默认的存储引擎是InnoDB  

1. 在创建表时，指定存储引擎
    ```
    CREATE TABLE 表名(  
       字段1 字段1类型 [COMMENT 字段1注释],  
       字段2 字段2类型 [COMMENT 字段2注释],    
       ....  
    )ENGINE=INNODB [COMMENT 表注释];
    ```
2. 查看当前数据库支持的存储引擎
    ``SHOW ENGINE;``

### 存储引擎特点
- InnoDB
    - 介绍  
        InnoDB是一种兼顾高可靠性和高性能的通用存储引擎，在MySQL5.5之后，innoDB是默认的MySQL存储引擎
    - 特点  
        DML操作遵循ACID模型，支持**事务**  
        **行级锁**，提高并发访问性能  
        支持**外键FOREIGN KEY约束**，保证数据的完整性和正确性
    - 文件  
        xxx.ibd（不可直接打开）：xxx代表的是表名，InnoDB引擎的每张表都会对应这样一个表空间文件，存储该表的表结构(frm，sdi)、数据和索引  
        参数：innodb_file_per_table  
        ``show variables like 'innodb_file_per_table'; // 查看表空间的打开状态``  
        命令行指令查看.ibd文件：``ibd2sdi xxx.ibd``
    - 逻辑存储结构
        ![逻辑存储结构](/static/images/逻辑存储结构.png "逻辑存储结构")
- MyISAM
    - 介绍  
        MyISAM是MySQL早期的默认存储引擎
    - 特点  
        不支持事务，不支持外键  
        支持表锁，不支持行锁  
        访问速度快
    - 文件  
        1. tb_xxx.MYD：存放数据
        2. tb_xxx.MYI：存放索引
        3. tb_xxx_序号.sdi：存放表结构（可打开）
- Memory
    - 介绍  
        Memory引擎的表数据是存储在内存中的，由于受到硬件问题、或断电问题的影响，只能将这些表作为临时表或缓存使用
    - 特点  
        内存存放  
        支持hash索引(默认)
    - 文件  
        xxx.sdi：存储表结构信息

![存储引擎区别](/static/images/存储引擎区别.png "存储引擎区别")   
### 存储引擎选择
在选择存储引擎时，应该根据应用系统的特点选择合适的存储引擎。对于复杂的应用系统，还可以根据实际情况选择多种存储引擎进行组
合。
- InnoDB：  
    是Mysql的默认存储引擎，支持事务、外键。如果应用对事务的完整性有比较高的要求，在并发条件下要求数据的一致性，数据操作除了插入和查询之外，还包含很多的更新、删除操作，那么InnoDB存储引擎是比较合适的选择。
- MyISAM：  
    如果应用是以读操作和插入操作为主，只有很少的更新和删除操作，并且对事务的完整性、并发性要求不是很高，那么选择这个存储引擎是非常合适的。
- MEMORY：  
    将所有数据保存在内存中，访问速度快，通常用于临时表及缓存。MEMORY的缺陷就是对表的大小有限制，太大的表无法缓存在内存中，而且无法保障数据的安全性。

## 索引
### 索引概述
- 介绍  
    索引（index）是帮助MySQL**高效获取数据**的**数据结构（有序）**。在数据之外，数据库系统还维护着满足特定查找算法的数据结构，这些数据结构以某种方式引用（指向）数据，这样就可以在这些数据结构上实现高级查找算法，这种数据结构就是索引。
- 优缺点  
    优点：提高检索效率，降低IO成本  
    缺点：索引占用空间，降低更新表的速度

### 索引结构
索引是在存储引擎层实现的，不同的存储引擎有不同的解构，主要包含以下几种：
- **B+Tree索引(多路平衡查找树)**  
    **最常见的索引类型**，大部分引擎都支持  

    - **Btree**：以一颗最大度数(max-degree)为5(5阶)的b-tree为例(每个节点对多存储4个key,5个指针)
    ![BTree](/static/images/BTree.png "BTree")
        >演示网站：https://www.cs.usfca.edu/~galles/visualization/BTree.html

    - **B+Tree**：以一颗最大度数(max-degree)为4(4阶)的b+tree为例(每个节点对多存储3个key,4个指针)
    ![B+Tree](/static/images/B+Tree.png "B+Tree")
    与B-Tree的区别:  
        - 所有数据都会出现在叶子结点
        - 非叶子结点起到索引作用，叶子结点用来存放数据
        - 叶子结点形成一个单向链表，每一个数据都会通过一个指针指向下一个数据

        >演示网站：https://www.cs.usfca.edu/~galles/visualization/BPlusTree.html

    - **MySQL中的B+Tree**：对B+Tree进行优化，在原基础上增加了一个指向相邻叶子节点的链表指针，形成了带有顺序指针的B+Tree，提高区间访问性能
    ![MySQL-B+Tree](/static/images/MySQL-B+Tree.png "MySQL-B+Tree")

- Hash索引  
    底层数据结构用哈希表实现(采用一定的hash算法，将键值对换算成新的hash值，映射到对应的槽位上，然后存储在hash表中)，只能精确匹配索引列的查询才有效，不支持范围查询  
    ![hash原理](/static/images/hash原理.png "hash原理")  

    Hash所有特点
    1. Hash索引只能用于对等比较(=，in),不支持范围查询(between，>，<，.)
    2. 无法利用索引完成排序操作
    3. 查询效率高，通常只需要一次检索就可以了，效率通常要高于B+tree索引

- R-tree(空间索引)  
    空间索引是MyISAM引擎的一个特殊索引类型，主要用于地理空间数据类型，通常使用较少
- Full-text(全文索引)  
    是一种通过建立倒排索引，快速匹配文档的方式。类似于Lucene,Solr,ES  

![索引类型支持](/static/images/索引类型支持.png "索引类型支持")

>为什么InnoDB存储引擎选择使用B+Tree索引结构？
- 相对于二叉树，层级更少，搜索效率高;
- 对于B-tree，无论是叶子节点还是非叶子节点，都会保存数据，这样导致一
页中存储的键值减少，指针跟着减少，要同样保存大量数据，只能增加树的
高度，导致性能降低
- 相对Hash索引，B+Tree支持范围匹配及排序操作

### 索引分类
- 主键索引：针对表中主键创建的索引  
    默认自动创建，只能有一个  
    关键字：PRIMARY
- 唯一索引：避免同一个表中某数据列中的值重复  
    可以有多个  
    关键字：UNIQUE
- 常规索引：快速定位特定数据  
    可以有多个  
    
- 全文索引：查找文中的关键词，而不是比较索引中的值  
    可以有多个  
    关键字：FULLTEXT

在InnoDB存储引擎中，根据索引的存储形式，又可以分为两种：
1. 聚焦索引(Cluctered Index)：将数据存储与索引存储放在一块，索引结构的叶子结点保存了行数据  
    必须有，且只能有一个  

    >选取规则：
    - 如果存在主键，主键索引就是聚集索引
    - 如果不存在主键，将使用第一个唯一(UNIQUE)索引作为聚焦索引
    - 如果表没有主键，或没有合适的唯一索引，则InnoDB会自动生成一个rowid作为隐藏的聚焦索引

2. 二级索引(Secondary Index)：将数据存储与索引存储分开，索引结构的叶子结点关联的是对应的主键  
    可以存多个

**回表：先走二级索引查寻数据行的id,再根据id到聚集索引当中加载行数据**

![索引存储示例](/static/images/索引存储示例.png "索引存储示例")
![查找示例](/static/images/查找示例.png "查找示例")

### 索引语法
- 创建索引  
    ``CREATE [UNIQUE | FULLTEXT] INDEX index_name ON table_name (index_col_name,...);``
- 查看索引  
    ``SHOW INDEX FROM table_name[\G];``
    **表后面加上\G会把每一列数据变成列，不以表格展示**
- 删除索引  
    ``DROP INDEX index_name ON table_name;``

例子：
![索引员工表数据](/static/images/索引员工表数据.png "索引员工表数据")

按一下需求创建索引：
1. name字段为姓名，可能重复，为该字段创建索引
2. phone手机号的值，是非空且唯一，为该字段创建唯一索引
3. 为profession/age/status 创建联合索引
4. 为email 创建合适的索引来提升查询效率

```
<!-- 添加 -->
create index idx_user_name on tb_user(name);
create unique index idx_user_phone on tb_user(phone);
create index idx_user_pro_age_sta on tb_user(profession,age,status);
create index idx_user_email on tb_user(email);
<!-- 删除 -->
drop index idx_user_email on tb_user;
<!-- 查看 -->
show index from tb_user;
```

### SQL性能分析
- SQL执行频率  
    MySQL客户端连接成功后，通过``show [sessionlglobal] status`` 命令可以提供服务器状态信息。通过如下指令，可以查看当前数据库的INSERT、UPDATE、DELETE、SELECT的访问频次  
    ```
    <!-- 演示 -->
    show global status like 'Com_______';
    ```
- 慢查询日志  
    慢查询日志记录了所有执行时间超过指定参数（long_query_time，单位：秒，默认10秒）的所有SQL语包的日志。  
    MySQL的慢查询日志默认没有开启，需要在MySQL的配置文件（/etc/my.cnf)中配置如下信息：
    ```
    #开启MYSQL慢日志查询开关

    slow_query_log=1

    #设置慢日志的时间为2秒，SQL语句执行时间超过2秒，就会视为慢查询，记录慢查询日志

    long_query_time=2
    ```

    ```
    <!-- 查询是否开启 -->
    show variables like 'slow_query_log';
    ```

    慢日志存储在/var/lib/mysql/mysql 中，xxx-slow.log 文件(文件前缀可能不一样)
    ``tail -f VM-0-3-centos-slow.log``实时监测日志变化 (ctl+c退出 tail -f)
- profile 详情  
    ``SHOW PROFILES`` 能够在做SQL优化时帮助我们了解时间都消耗到哪里去了。通过have_profilng 参数，能够查看到当前MySQL是否支持profile操作：  
    ``SELECT @@have_profiling;``  
    默认profiling是关闭的，可以通过set语句在session/global级别开启profiling：  
    ```
    <!-- 查询是否开启 -->
    select @@profiling;

    <!-- 开启 -->
    set profiling = 1;
    ```

    profiles相关操作：
    ```
    <!-- 查询每一条SQL的耗时基本情况 -->
    show profiles;

    <!-- 查看指定query_id的SQL语句各个阶段的耗时情况 -->
    show profile for query id;

    <!-- 查看指定query_id的SQL语句CPU的使用情况 -->
    show profile cpu for query id;
    ```
- explain执行计划  
    explain或者desc命令获取MySQL如何执行select语句的信息，包括select语句执行过程中表如何连接和连接的顺序  
    ```
    EXPLAIN select语句;
    
    <!-- 例子 -->
    explain select * from  tb_user where id = 1;
    ```
    执行计划各字段含义：
    - id：select语句查询的序列号，表示查询中执行select语句或者是操作表的顺序(id相同，执行顺序从上到下；id不同，值越大，越先执行)
    - select_type：表示SELECT的类型，常见的取值有SIMPLE（简单表，即不使用表连接或者子查询）、PRIMARY（主查询，即外层的查询）、UNION（UNION中的第二个或者后面的查询语句）、SUBQUERY（SELECT/WHERE之后包含了子查询）等
    - **type**：表示连接类型，性能由好到差的连接类型为NULL（不访问任何表）、system（系统表）、const（主键或者唯一索引）、eq_ref、ref（非唯一索引）、range、index、all。
    - **possible_key**：显示可能应用在这张表上的索引，一个或多个。
    - **Key**：实际使用的索引，如果为NULL，则没有使用索引。
    - **Key_len**：表示索引中使用的字节数，该值为索引字段最大可能长度，并非实际使用长度，在不损失精确性的前提下，长度越短越好。
    - rows：MySQL认为必须要执行查询的行数，在innodb引擎的表中，是一个估计值，可能并不总是准确的
    - filtered：表示返回结果的行数占需读取行数的百分比，filtered的值越大越好。
    - **Extra**：额外信息
### 索引使用规则
- 最左前缀法则  
    如果索引了多列（联合索引），要遵守最左前缀法则。最左前缀法则指的是查询从索引的最左列开始，并且不跳过索引中的列。如果跳跃某一列，**索引将部分失效（后面的字段索引失效）**。
- 范围查询  
    联合索引中，出现范围查询(>，<)，范围查询右侧的索引失效  
    **>=，<= 不会失效**
- 索引列运算   
    不要在索引列上进行运算操作，**索引失效**  
    ``eg：explain select * from tb_user where substring(phone,10,2) = '15';``
- 字符串类型字段使用时，不加引号，**索引失效**
- 模糊查询  
    如果仅仅是尾部模糊匹配，索引不会失效，如果头部模糊匹配，**索引失效**
- 索引条件   
    - or链接的条件  
        用or分割开的条件，如果or前的条件中的列有索引，而后面的列中没有索引，那么涉及的索引都不会被用到。
    - 数据分布影响  
        如果MySQL评估使用索引比全表更慢，则不使用索引
- SQL提示  
    在SQL语句中加入一些人为的提示来达到优化操作的目的  
    ```
    use index:
    eg：explain select * from tb_user use index(idx_user_pro) where profession = '软件工程';

    ignore index：
    eg：explain select * from tb_user ignore index(idx_user_pro) where profession = '软件工程';

    force index：(强制使用这个索引)
    eg：explain select * from tb_user force index(idx_user_pro) where profession = '软件工程';
    ```
- 覆盖索引  
    尽量使用覆盖索引(查询使用了索引，并且需要返回的列，在该索引中已经全部能够找到)，减少select *  

    **注意：**
    >using index condition：查找使用了索引，但是需要回表查询数据  
    >using where;using index：查找使用了索引，但是需要的数据都在索引列中能找到，所有不需要回表查询数据
    ![回表查询](/static/images/回表查询.png "回表查询")

- 前缀索引  
    当字段类型为字符串（varchar，text等）时，有时候需要索引很长的字符串，这会让索引变得很大，查询时，浪费大量的磁盘IO，影响查询效率。此时可以只将字符串的一部分前缀，建立索引，这样可以大大节约索引空间，从而提高索引效率。  

    - 语法  
        ``CREATE INDEX idx_xxx ON table_name(column(n));``  
        **n指的是该字段的前n个字符**
    - 前缀长度  
        可以根据索引的选择性来决定，而选择性是指不重复的索引值（基数）和数据表的记录总数的比值，索引选择性越高则查询效率越高，唯一索引的选择性是1，这是最好的索引选择性，性能也是最好的。  
        ```
        select count(distinct email) / count(*) from tb_user;

        select count(distinct substring(email,1,5)) / count(*) from tb_user;
        ```

        count(email)：求email不为空的数量  
        count(distinct email)：求email不重复的数量  
        count(distinct substring(email,1,5))：求email前5个字符不重复的数量
- 单列索引和联合索引  
    单列索引：即一个索引只包含单个列。  
    联合索引：即一个索引包含多个列。  
    **在业务场景中，如果存在多个查询条件，考虑针对于查询字段建立索引时，建议建立联合索引，而非单列索引。**
### 索引设计原则
1. 针对于数据量较大，且查询比较频繁的表建立索引。
2. 针对于常作为查询条件（where）、排序（order by)、分组（group by）操作的字段建立索引。
3. 尽量选择区分度高的列作为索引，尽量建立唯一索引，区分度越高，使用索引的效率越高。
4. 如果是字符串类型的字段，字段的长度较长，可以针对于字段的特点，建立前缀索引。
5. 尽量使用联合索引，减少单列索引，查询时，联合索引很多时候可以覆盖索引，节省存储空间，避免回表，提高查询效率。
6. 要控制索引的数量，索引并不是多多益善，索引越多，维护索引结构的代价也就越大，会影响增删改的效率。
7. 如果索引列不能存储NULL值，请在创建表时使用NOTNULL约束它。当优化器知道每列是否包含NULL值时，它可以更好地确定哪个索引最有效地用于查询。
## SQL优化
### 插入数据
- insert 优化
    - 批量插入（500-1000条）  
        ``insert into table_name values(...),(...);``
    - 手动事务提交  
        ```
        start transaction;
        insert into table_name values(...),(...);
        insert into table_name values(...),(...);
        insert into table_name values(...),(...);
        commit;
        ```
    - 主键顺序插入  
        顺序插入比乱序插入效率高
- 大批量插入数据  
    如果一次性需要插入大批量数据，使用insert语句插入性能较低，此时可以使用MySQL数据库提供的load指令进行插入。操作如下：
    ```
    <!-- 上传本地文件 -->
    <!-- 查看 -->
    ll
    <!-- 查看有多少行 -->
    wc -l load_user_100w_sort.sql
    <!-- 查看前面几行的格式 -->
    head load_user_100w_sort.sql

    <!-- 客户端在连接MySQL时，需要加上--local-infile，表示当前客户端要加载本地文件 -->
    mysql --local-infile -u root -p

    <!-- 设置全局参数，开启从本地加载文件导入数据的开关 -->
    select @@local_infile; // 查看状态
    set global local_infile = 1

    <!-- 执行load指令 -->
    load data local infile '/root/文件名' into table table_name fields terminated by ',' lines terminated by '\n';
    ```
### 主键优化
- 数据组织方式  
    在InnoDB存储引l擎中，表数据都是根据主键顺序组织存放的，这种存储方式的表称为**索引组织表**(index organized table **  **)。
- 页分裂
    页可以为空，也可以填充一半或100%。每个页包含了2-N行数据(如果一行数据过大，会行溢出)，根据主键排列。  

    ![页分裂过程](/static/images/页分裂过程.gif "页分裂过程")
- 页合并  
    当删除一行记录时，实际上记录并没有被物理删除，只是记录被标记（flaged）为删除并且它的空间变得允许被其他记录声明使用。  
    当页中删除的记录达到 **MERGE_THRESHOLD（页合并的阈值，可以在建表或创建索引时指定，默认为页的50%）**，InnODB会开始寻找最靠近的页（前或后）看看是否可以将两个页合并以优化空间使用。  

    ![页合并](/static/images/页合并.gif "页合并")
- 主键设计原则  
    - 满足业务需求的情况下，尽量降低主键的长度
    - 插入数据时，尽量顺序插入，选择使用 AUTO_INCREMENT 自增主键
    - 尽量不要使用 UUID 做主键或者其他自然主键，如身份证号
    - 业务操作时，避免对主键的修改
### order by优化
1. Using  filesort  
    通过表的索引或全表扫描，读取满足条件的数据行，然后在排序缓冲区sort buffer中完成排序操作，所有不是通过索引直接返回排序结果的排序都叫 FileSort 排序。
2. Using index  
    通过有序索引顺序扫描直接返反回有序数据，这种情况即为usingindex，不需要额外排序，操作效率高。

**默认索引都是升序排序(asc)，可以指定成倒序 desc**

优化原则：
- 根据排序字段建立合适的索引，多字段排序时，也遵循最左前缀法则
- 尽量使用覆盖索引
- 多字段排序，一个升序一个降序，此时需要注意联合索引在创建时候的规则(ASC/DESC)
- 如果不可避免的出现using filesort，大数据量排序时，可以适当增大排序缓冲区大小 sort_buffer_size(默认256k)  
    ``show variables like 'sort_buffer_size';``  
    
### group by优化
- 在分组操作时，可以通过索引提高效率
- 在分组操作时，索引的使用也是满足最左前缀法则

### limit优化
通过创建**覆盖索引**能够比较好的提高性能，可以通过覆盖索引加子查询形式进行优化  
``explain select * from table_name t,(select id from table_name order by id limit 2000000,10) a where t.id = a.id;``

### count优化
- MyISAM引擎把表的总行数存在磁盘上，没有where条件时，查询count(*)会把行总数直接返回，效率很高
- InnoDB 引擎需要把每行数据从引擎里读出来，然后累积计数

优化思路：自己计数    

count()是一个聚合函数，对于返回的结果集，一行行的判断，如果count函数的参数**不是NULL，累计值就加1，否则不加**，最后返回累计值  

count的几种用法：  
- count(*)：InnoDB引擎并不会把全部字段取出来，服务层做了优化，直接按行进行累加
- count(主键)：InnoDB引擎会遍历整张表，把每一行的id值都取出来，返回给服务层。服务层拿到主键后，直接按行进行累加(主键不可能为NULL)
- count(字段)：看字段有没有**not null约束**，有则直接按行进行累加，否则服务层判断是否为null,不为null，计数累加
- count(1)：InnoDB引擎遍历整张表，但不取值。服务层对于返回的每一行，放一个数字'1'进去，直接按行进行累加 **(只要不是null)**  

效率：count(字段) < count(主键) < count(1) ≈ count(*),所以尽量使用count(*)

### update优化
InnoDB的行锁是针对索引加的锁，不是针对记录加的锁，并且该索引不能失效，否则会从行锁升级为表锁  

在执行update操作时，尽量根据索引进行更新，否则事务会从行锁升级为表锁，并发性能会降低

## 视图/存储过程/触发器

### 视图
视图（View）是一种虚拟存在的表。视图中的数据并不在数据库中实际存在，行和列数据来自定义视图的查询中使用的表（基表），并且是在使用视
图时动态生成的。  
通俗的讲，视图只保存了查询的SQL逻辑，不保存查询结果。所以我们在创建视图的时候，主要的工作就落在创建这条SQL查询语句上。  

- 创建  
    ``CREATE [OR REPLACE] VIEW 视图名称[(列名列表)] AS SELECT语句 [WITH [CASCADED | LOCAL] CHECK OPTION]; ``  

- 查询  
    查看创建视图语句：``SHOW CREATE VIEW 视图名称;``  
    查看视图数据：``SELECT * FROM 视图名称...;``  
- 修改   
    方式一：``CREATE [OR REPLACE] VIEW 视图名称[(列名列表)] AS SELECT语句 [WITH [CASCADED | LOCAL] CHECK OPTION];``  
    方式二：``ALTER VIEW 视图名称[(列名列表)] AS SELECT语句 [WITH [CASCADED | LOCAL] CHECK OPTION];``
- 删除  
    ``DROP VIEW [IF EXISTS] 视图名称 [,视图名称...]``

**注意：往视图中添加或者删除数据，都是操作基表中的数据**

视图的**检查选项**：  
当使用WITH CHECK OPTION子句创建视图时，MySQL会通过视图检查正在更改的每个行，例如插入，更新，删除，以使其符合视图的定义。MySQL允许基于另一个视图创建视图，它还会检查依赖视图中的规则以保持一致性。为了确定检查的范围，mysql提供了两个选项：CASCADED 和LOCAL。

- CASCADED 级联(默认值)  
    ```
    create view v1 as select id,name from table_name where id <= 20;

    create view v2 as select id,name from v1 where id >= 10 with cascaded check option;

    <!-- 当我们往v2中加入数据，此时数据必须满足v2和v1的条件，即10 <= id <= 20 。不满足会报错-->

    create view v3 as select id,name from v2 where id <= 15;

    <!-- 当我们往v3中加入数据，此时数据必须满足v2和v1的条件，即10 <= id <= 20 。不会限制v3的条件 id <= 15-->
    ```
    **CASCADED级联：当创建视图时加了检查CASCADED选项，操作视图时会检查数据是否满足 当前视图以及其依赖的所有视图的条件**

- LOCAL  
    ```
    create view v1 as select id,name from table_name where id <= 15;

    create view v2 as select id,name from v1 where id >= 10 with local check option;

    <!-- 当我们往v2中加入数据，此时数据只需要满足v2的条件，即10 <= id。v1 没有添加检测选项，所以不校验-->

    create view v3 as select id,name from v2 where id < 20;

    <!-- 当我们往v3中加入数据，此时数据需要满足v2，即10 <= id。不会限制v3的条件-->
    ```
     **LOCAL：当创建视图时加了检查LOCAL选项，操作视图时会递归检查当前视图以及其依赖的视图，如果当前视图以及其依赖的视图后面定义了检测选项，则需要检验数据是否满足其条件，没有定义检测选项，则不检验条件**

视图的**更新条件**：  
要使视图可更新，视图中的行与基础表中的行之间必须存在一对一的关系。如果视图包含以下任何一项，则该视图不可更新：  
- 聚合函数或窗口函数（SUM()、MIN()、MAX()、COUNT()等）
- DISTINCT
- GROUP BY
- HAVING
- UNION 或者 UNION ALL

视图的作用：
- 简单：简化操作
- 安全：屏蔽某些字段
- 数据独立：屏蔽真实表结构带来的影响

### 存储过程
- 介绍：  
    存储过程是事先经过编译并存储在数据库中的一段SQL语句的集合，调用存储过程可以简化应用开发人员的很多工作，减少数据在数据库和应用服务器之间的传输，对于提高数据处理的效率是有好处的。存储过程思想上很简单，就是数据库SQL语言层面的代码封装与重用。

- 特点：  
    封装，复用、可以接收参数，也可以返回数据、减少网络交互，效率提升

- 基本语法  
    - 创建  
        ```
        CREATE PROCEDURE 存储过程名称([参数列表])
        BEGIN
            -- SQL语句
        END;
        ```
        例子：
        ```
        create procedure p1()
        begin
            select count(*) from table_name;
        end;
        ```

    - 调用  
        ``CALL 存储过程名称([参数])``

    - 查看  
        ```
        <!-- 查询指定数据库的存储过程及其状态信息 -->
        SELECT * FROM INFORMATION_SCHEMA.ROUTINES WHERE ROUTINE_SCHEMA = 'xxx';

        <!-- 查询某个存储过程的定义 -->
        SHOW CREATE PROCEDURE 存储过程名称;
        ```
    - 删除  
        ``DROP PROCEDURE [IF EXISTS] 存储过程名称;

    **注意：在命令行中，执行创建存储过程的SQL时，需要通过关键字 delimiter 指定SQL语句的结束符。例如:**
    ```
    delimiter $$

    create procedure p1()
    begin
        select count(*) from table_name;
    end$$

    delimiter ;
    ```
- 语法结构  
    - 变量  
        1. **系统变量**：MySQL服务器提供，不是用户定义的，属于服务器层面。分为全局变量（GLOBAL）、会话变量（SESSION），默认是SESSION。  
            - 查看系统变量  
                ```
                <!-- 查看所有系统变量 -->
                SHOW [SESSION | GLOBAL] VARIABLES；

                <!-- 通过LIKE模糊匹配方式查找变量 -->
                SHOW [SESSION | GLOBAL] VARIABLES LIKE...;

                <!-- 查看指定变量的值 -->
                SELECT @@[SESSION | GLOBAL].系统变量名;
                ```
            - 设置系统变量  
                ```
                SET [SESSION | GLOBAL] 系统变量名 = 值;
                SET @@[SESSION | GLOBAL].系统变量名 = 值;
                ```
            **注意:mysql服务重新启动之后，所设置的全局参数会失效，要想不失效，可以在/etc/my.cnf中配置。**  

        2. **用户变量**：用户根据需要自己定义的变量，用户变量**不用提前声明**，在用的时候直接用“@变量名”使用就可以。其作用域为当前连接会话。  
            - 赋值  
                ```
                <!-- 可以一次性设置多个变量值 -->
                SET @var_name = expr [, @var_name = expr]...;
                SET @var_name := expr [, @var_name := expr]...;

                SELECT @var_name := expr [, @var_name := expr]...;
                SELECT 字段名 INTO @var_name FROM 表名;
                ```
                **赋值推荐使用 := 因为MySQL中没有==，= 可以是赋值也可以是== 。所以推荐:= 表示赋值**
            - 使用  
                ``SELECT @var_name;``
        3. **局部变量**：根据需要定义的在局部生效的变量，访问之前，需要DECLARE 声明。可用作存储过程内的局部变量和输入参数，局部变量的范围是在其内声明的BEGIN...END块。  
            - 声明  
                ``DECLARE 变量名 变量类型 [DEFAULT...]``   
                变量类型就是数据库字段类型：INT、BIGINT、CHAR、VARCHAR、DATE、TIME等。 
            - 赋值  
                ```
                SET 变量名 = 值;
                SET 变量名 := 值;
                SELECT 字段名 INTO 变量名 FROM 表名...
                ```
- if 语句  

    语法：  
    ```
    IF 条件1 THEN
        ...
    ELSEIF 条件2 THEN
        ...
    ELSE
         ...
    END IF

    ```

- 参数  
    - 类型：  
        - IN(默认)：参数作为输入，调用时需要传入值
        - OUT：作为输出，可以作为返回值
        - INOUT：可以作为输入参数，也可以作为输出参数
    - 用法：  
        ```
        CREATE PROCEDURE 存储过程名称([IN/OUT/INOUT 参数名 参数类型])
        BEGIN
            -- SQL语句
        END;
        ```
        例子：
        ```
        <!-- 将传入的200分制的分数进行换算，换成百分制然后返回 -->
        create procedure p(inout score double)
        begin
            set score := score * 0.5
        end;

        <!-- 调用时，要先给@score 赋值，然后作为输入输出传入 -->
        set @score = 78
        call p(@score)

        <!-- 查看返回值 -->
        select @score
        ```       

- case  
    ```
    <!-- 语法一：判断case_value为when_value1还是when_value2... -->
    CASE case_value
        WHEN when_value1 THEN statement_list1
        [WHEN when_value2 THEN statement_list2]...
        [ELSE statement_list]
    END CASE;

    <!-- 语法二：条件表达式search_condition1成立则执行statement_list1... -->
    CASE
        WHEN search_condition1 THEN statement_list1
        [WHEN search_condition1 THEN statement_list2]...
        [ELSE statement_list]
    END CASE;
    ```

- while  
    有条件的循环控制语句，满足条件后再执行循环体中的SQL语句

    ```
    WHILE 条件 DO
        SQL逻辑...
    END WHILE;
    ```

    例子：计算从1累加到n的值
    ```
    create procedure p(in n int,out result)
    begin
        delcare total int default 0;
        while n > 0 do
            set total := total + n;
            set n := n - 1;
        end while;
    end;
    ```

- repeat  
    repeat是有条件的循环控制语句，当满足条件时退出循环  
    ```
    REPEAT
        SQL逻辑
        UNTIL 条件; // 满足条件则退出
    END REPEAT;
    ```

- loop  
    LOOP 实现简单的循环，如果不在SQL逻辑中增加退出循环的条件，就会死循环。可配合两个语句使用：
    - LEAVE：配合循环使用，退出循环
    - ITERATE：必须用在循环中，跳过当前循环剩下的语句，进入下一次循环

    ```

    [begin_label:] LOOP
        SQL逻辑
    END LOOP [end_label]
    ```

    ```
    LEAVE label;  //退出指定标记的循环体
    ITERATE：label; // 直接进入下一次循环
    ```
    例子：计算从1累加到n的值
    ```
    create procedure p(in n int)
    begin
        delcare total int default 0;
        sum:loop
            if n <= 0 then 
                leave sum;
            end if;

            set total := total + n
            set n := n - 1
        end loop sum; 
        select total 
    end;
    ```

- 游标  
    游标（CURSOR）是用来存储查询结果集的数据类型，在存储过程和函数中可以使用游标对结果集进行循环的处理。游标的使用包括游标的声明、OPEN、FETCH 和 CLOSE，其语法分别如下。
    ```
    <!-- 声明 -->
    DECLARE 游标名称 CURSOR FOR 查询语句;

    <!-- 打开 -->
    OPEN 游标名称

    <!-- 获取 -->
    FETCH 游标名称 INTO 变量[,变量];

    <!-- 关闭 -->
    CLOSE 游标名称;
    ```
    
- 条件处理程序  
    条件处理程序（Handler）可以用来定义在流程控制结构执行过程中遇到问题时相应的处理步骤。具体语法为：  
    ```
    DECLARE handler_action HANDLER FOR condition_value [,condition_value]... statement;
    ```

    handler_action: 
    - CONTINUE：继续执行当前程序
    - EXIT：终止执行当前程序
    
    condition_value： 
    - SQLSTATE sqIstate_value:状态码，如 02000
    - SQLWARNING：所有以O1开头的SQLSTATE代码的简写
    - NOTFOUND：所有以O2开头的SQLSTATE代码的简写
    - SQLEXCEPTION：所有没有被SQLWARNING或NOTFOUND捕获的SQLSTATE代码的简写

    [状态码官方文档](https://dev.mysql.com/doc/mysql-errors/8.0/en/server-error-reference.html)

    例子：
    ```
    create procedure p(in uage int)
    begin
        delcare uname varchar(100);
        declare upro varchar(100);
        declare u_corsor cursor for select name,profession from tb_name where age <= uage;
        <!-- 定义条件处理程序，当游标表里的数据循环完毕时退出并且关闭游标 -->
        declare exit handler for SQLSTATE '02000' close u_corsor;

        drop table if exists tb_user_pro;
        create table if exists tb_user_pro(
            id int primary key auto_increment,
            name varchar(100),
            profession varchar(100)
        );

        open u_corsor;
        while true do
            fetch u_corsor into uname,upro;
            insert into tb_user_pro values (null,uname,upro);
        end while;

        close u_corsor;
    end;
    ```

### 存储函数

存储函数是有返回值的存储过程，存储函数的参数只能是IN类型的。具体语法如下： 

```
CREATE FUNCTION 存储函数名称（[参数列表]）
RETURNS type [characteristic..]
BEGIN
    - SQL语句
    RETURN..;
END;
```

characteristic说明：
- DETERMINISTIC：相同的输入参数总是产生相同的结果
- NO SQL：不包含SQL语句。
- READS SQLDATA：包含读取数据的语句，但不包含写入数据的语句。

例子：计算从1到n的累加
```
create function fun(n int)
returns int deterministic
begin
    declare total int default 0;
    while n > 0 do
        set total := total + n;
        set n := n - 1;
    end while;
    return total;
end;

select fun(100)
```

### 触发器

触发器是与表有关的数据库对象，指在insert/update/delete之前或之后，触发井执行触发器中定义的SQL语句集合。触发器的这种特性可以协助应用在数据库端确保数据的完整性，**日志记录，数据校验**等操作。  

使用别名 OLD 和 NEW 来引用触发器中发生变化的记录内容，这与其他的数据库是相似的。现在触发器还只支持行级触发(多少行修改,就执行多少次)，不支持语句级触发。

触发器类型：
- INSERT型触发器：NEW 表示将要或者已经新增的数据
- UPDATE型触发器：OLD 表示修改之前的数据，NEW 表示将要或者已经修改后的数据
- DELETE型触发器：OLD 表示将要或者已经删除的数据

- 语法  
    - 创建
        ```
        CREATE TRIGGER trigger_name
        BEFORE/AFTER INSERT/UPDATE/DELETE
        ON tb_name  FOR EACH ROW 
        BEGIN
            trigger_stmt;
        END;
        ```
    - 查看  
        ``SHOW TRIGGER``

    - 删除  
        ```
        <!-- schema_name：数据库，没有指定则默认当数据库 -->
        DROP TRIGGER [schema_name] trigger_name；
        ```

- 案例
    ```
    <!-- 通过触发器记录tb_user表的数据变更日志，将变更日志插入到日志表user_logs中，包含增删改; -->

    create table user_logs(
        id int(11) not null auto_increment,
        operation varchar(20) not null comment '操作类型,insert/update/delete' ,
        operation_time datetime not null comment '操作时间',
        operation_id int(11) not null comment '操作的ID',
        operation_parames varchar(500) comment '操作参数',
        primary key('id')
    ) engine = innodb default charset=utf8;

    <!-- 插入数据触发器 -->
    create trigger tb_user_insert_trigger
        after insert on tb_user for each row
    begin
        insert into user_logs(id,operation,operation_time,operation_id,operation_parames) values (
            null,'insert',now(),new.id,concat('插入的数据为：id=',new.id,',name=',new.name...)
        );
    end;
    ```

## 锁

- 概述  

    - 介绍：  
    
        锁是计算机协调多个进程或线程并发访问某一资源的机制。在数据库中，除传统的计算资源（CPU、RAM、I/O）的争用以外，数据也是一种供许多用户共享的资源。如何保证数据并发访问的一致性、有效性是所有数据库必须解决的一个问题，锁冲突也是影响数据库并发访问性能的一个重要因素。从这个角度来说，锁对数据库而言显得尤其重要，也更加复杂。

    - 分类  

        MySQL中的锁，按照锁的粒度分，分为以下三类：  
        1. 全局锁：锁定数据库中的所有表。
        2. 表级锁：每次操作锁住整张表。
        3. 行级锁：每次操作锁住对应的行数据。

- 全局锁  
    - 介绍  
        全局锁就是对整个数据库实例加锁，加锁后整个实例就处于只读状态，后续的DML的写语句，DDL语句，以及更新操作的事务提交语句都将被阻塞。
        
        其典型的使用场景是做全库的逻辑备份，对所有的表进行锁定，从而获取一致性视图，保证数据的完整性
    - 代码演示  
        ```
        <!-- 锁 -->
        flush tables with read lock

        <!-- 备份,mysqldump不是mysql的命令，需要退出sql在window命令行执行-->
        mysqldump -h服务器地址 -u登录用户名 -p密码 数据库 > 文件.sql

        <!-- 解锁 -->
        unlock tables
        ```
    - 特点  
        数据库中加全局锁，是一个比较重的操作，存在以下问题：  
        1. 如果在主库上备份，那么在备份期间都不能执行更新，业务基本上就得停摆。
        2. 如果在从库上备份，那么在备份期间从库不能执行主库同步过来的二进制日志（binlog），会导致主从延迟。

        在InnoDB引擎中，我们可以在备份时加上参数  --single-transaction 参数来完成不加锁的一致性数据备份

        ``mysqldump --single-transaction -h服务器地址 -u登录用户名 -p密码 数据库 > 文件.sql``

- 表级锁
    - 介绍  
        表级锁，每次操作锁住整张表。锁定粒度大，发生锁冲突的概率最高，并发度最低。应用在MyISAM、InnoDB、BDB等存储引擎中。
    - 分类  
        1. 表共享读锁(read lock)：不会堵塞读取，会堵塞其他客户端的写
        2. 表独占写锁(write lock)：会堵塞其他客户端的读写，当前客户端能读写

    - 语法  
        1. 加锁：``lock tables 表名... read/write``
        2. 释放锁：``unlock tables 或者 客户端断开连接``

    - 元数据锁(meta data lock, MDL)  
        MDL加锁过程是系统自动控制，无需显式使用，在访问一张表的时候会自动加上。MDL锁主要作用是维护表元数据的数据一致性，在表上有活动事务的时候，不可以对元数据进行写入操作。**为了避免MDL与DDL冲突，保证读写的正确性。**  

        在MySQL5.5中引入了MDL，当对一张表进行增删改查的时候，加MDL读锁（共享）；当对表结构进行变更操作的时候，加MDL写锁（排他）。
        ![元数据锁](/static/images/元数据锁.png "元数据锁")  

        查看元数据锁：  
        ``select object_type,object_schema,object_name,lock_type,lock_duration from performance_schema.metadata_locks;``

    - 意向锁  
        为了避免DML在执行时，加的行锁与表锁的冲突，在InnoDB中引入了意向锁，使得表锁不用检查每行数据是否加锁，使用意向锁来减少表锁的检查。  

        分类  
        1. 意向共享锁(IS)：由语句 ``select...lock in share mode``添加。与表锁共享锁（read）兼容，与表锁排它锁（write）互斥。
        2. 意向排他锁(IX)：由 ``insert、update、delete、select .. for update`` 添加。与表锁共享锁（read）及排它锁（write）都互斥。意向锁之间不会互斥。

        可以通过以下SQL，查看意向锁及行锁的加锁情况：  
        ``setpct object_schema,object_name,index_name,lock_type,lock_mode,lock_data from performance_schema.data_locks;``

- 行级锁  
    行级锁，每次操作锁住对应的行数据。锁定粒度最小发生锁冲突的概率最低，并发度最高。应用在InnoDB存储引擎中。  

    - 分类  
        InnoDB的数据是基于索引组织的，行锁是通过对索引上的索引项加锁来实现的，而不是对记录加的锁。对于行级锁，主要分为以下三类：  

        1. 行锁（Record Lock）：锁定单个行记录的锁。防止其他事务对此进行update和delete。在RC、RR隔离级别下都支持。  
        2. 间隙锁（Gap Lock）：锁定索引记录间隙（不含该记录），确保索引记录间隙不变，防止其他事务在这个间隙进行insert，产生幻读。在RR隔离级别下都支持。
        3. 临键锁（Next-Key Lock）：行锁和间隙锁组合，同时锁住数据，并锁住数据前面的间隙Gap。在RR隔离级别下支持。

    - 行锁  
        1. 共享锁（S）：允许一个事务去读一行，阻止其他事务获得相同数据集的排它锁。
        2. 排他锁（X）：允许获取排他锁的事务更新数据，阻止其他事务获得相同数据集的共享锁和排他锁。  

        ![行锁兼容性](/static/images/行锁兼容性.png "行锁兼容性")  

        ![行锁类型](/static/images/行锁类型.png "行锁类型")
        
        默认情况下，InnoDB在REPEATABLE READ事务隔离级别运行，InnoDB使用next-key锁进行搜索和索引扫描，以防止幻读。  

        1. 针对唯一索引进行检索时，对已存在的记录进行等值匹配时，将会自动优化为行锁。
        2. InnoDB的行锁是针对于索引加的锁，不通过索引条件检索数据，那么InnoDB将对表中的所有记录加锁，此时就会升级为表锁。

    - 间隙锁/临键锁  
        默认情况下，InnoDB在REPEATABLEREAD事务隔离级别运行，InnoDB使用next-key锁进行搜索和索引扫描，以防止幻读。  

        1. 索引上的等值查询(唯一索引)，给不存在的记录加锁时，优化为间隙锁。
        2. 索引上的等值查询(普通索引)，向右遍历时最后一个值不满足查询需求时，next-key lock退化为间隙锁。
        3. 索引上的范围查询(唯一索引)，会访问到不满足条件的第一个值为止。

        **注意：间隙锁唯一目的是防止其他事务插入间隙。间隙锁可以共存，一个事务采用的间隙锁不会阻止另一个事务在同一间隙上采用间隙锁。**

## InnoDB引擎

- 逻辑存储结构
    - 表空间（ibd文件）：一个mysql实例可以对应多个表空间，用于存储记录、索引等数据。

    - 段：分为数据段(Leaf node segment)、索引段（Non-leaf node segment）、回滚段（Rollback segment），InnoDB是索引组织表，数据段就是B+树的叶子节点，索引段即为B+树的非叶子节点。段用来管理多个Extent（区）。

    - 区：表空间的单元结构，每个区的大小为1M。默认情况下，InnoDB存储引擎页大小为16K，即一个区中一共有64个连续的页。

    - 页：是InnoDB 存储引擎磁盘管理的**最小单元**，每个页的大小默认为 16KB。为了保证页的连续性，InnoDB 存储引擎每次从磁盘申请 4-5 个区。

    - 行：InnoDB存储引擎的数据是按行进行存放的  
        - Trx_id：每次对某条记录进行改动时，都会把对应的事务id赋值给Trx_id 隐藏列。(最后一条事务操作的id)  
        - Roll_pointer：每次对某条引记录进行改动时，都会把旧的版本写入到undo日志中，然后这个隐藏列就相当于一个指针，可以通过它来找到该记录修改前的信息

- 架构
    MySQL5.5 版本开始，默认使用InnoDB存储引擎，它擅长事务处理，具有崩溃恢复特性，在日常开发中使用非常广泛。下面是InnoDB架构图，左侧为内存结构，右侧为磁盘结构。  

    ![InnoDB架构图](/static/images/InnoDB架构图.png "InnoDB架构图")

    - 内存结构  
        - **Buffer Pool**：缓冲池是主内存中的一个区域，里面可以缓存磁盘上经常操作的真实数据，在执行增删改查操作时，先操作缓冲池中的数据（若缓冲池没有数据，则从磁盘加载并缓存），然后再以一定频率刷新到磁盘，从而减少磁盘IO，加快处理速度。  

            缓冲池以Page页为单位，底层采用链表数据结构管理Page。根据状态，将Page分为三种类型：
            - free page：空闲page，未被使用。
            - clean page：被使用page，数据没有被修改过。
            - dirty page：脏页，被使用page，数据被修改过，导致数据与磁盘的数据产生了不一致。
        
        - **Change Buffer**：更改缓冲区（针对于非唯一二级索引页），在执行DML语句时，如果这些数据Page没有在Buffer Pool中，不会直接操作磁盘，而会将数据变更存在更改缓冲区Change Buffer 中，在未来数据被读取时，再将数据合并恢复到Buffer Pool中，再将合并后的数据刷新到磁盘中。  

            **Change Buffer 存在的意义**：与聚集索引不同，二级索引通常是非唯一的，并且以相对随机的顺序插入二级索引。同样，删除和更新可能会影响索引树中不相邻的二级索引页，如果每一次都操作磁盘，会造成大量的磁盘IO。有了Change Buffer之后，我们可以在缓冲池中进行合并处理，减少磁盘IO。

        - **Adaptive Hash Index**：自适应hash索引，用于优化对Buffer Pool数据的查询。InnoDB存储引擎会监控对表上各索引页的查询，如果观察到hash索引可以提升速度，则建立hash索引，称之为自适应hash索引。  

            **自适应哈希索引，无需人工干预，是系统根据情况自动完成。**  

            参数：adaptive_hash_index 
        
        - **Log Buffer**：日志缓冲区，用来保存要写入到磁盘中的log日志数据（redo log、undo log），默认大小为16MB，日志缓冲区的日志会定期刷新到磁盘中。如果需要更新、插入或删除许多行的事务，增加日志缓冲区的大小可以节省磁盘I/O。  

            参数： 
            - innodb_log_buffer_size：缓冲区大小  
            - innodb_flush_log_at_trx_commit：日志刷新到磁盘时机  
                - 1(默认值)：日志在每次事务提交时写入并刷新到磁盘  
                - 0：每秒将日志写入并刷新到磁盘一次
                - 2：日志在每次事务提交后写入，并每秒刷新导磁盘一次
    
    - 磁盘结构  
        - **System Tablespace**：系统表空间是更改缓冲区的存储区域。如果表是在系统表空间而不是每个表文件或通用表空间中创建的，它也可能包含表和索引数据。(在MySQL5.x版本中还包含InnoDB数据字典、undolog等) 

            参数：innodb_data_file_path
        
        - **File-Per-Table Tablespaces**： 每个表的文件表空间，包含单个InnoDB表的数据和索引，并存储在文件系统上的单个数据文件中。

            参数：innodb_file_per_table

        - **General Tablespaces**：通用表空间，需要通过CREATE TABLESPACE 语法创建通用表空间，在创建表时，可以指定该表空间。  

            创建表空间的语法：
            ```
            <!-- 创建表空间 -->
            CREATE TABLESPACE XXXX ADD DATAFILE 'file_name' ENGINE = engine_name
            
            <!-- 创建表时指定表空间 -->
            CREATE TABLE xxx... TABLESPACE ts_name
            ```

        - **Undo Tablespaces**：撤销表空间，MySQL实例在初始化时会自动创建两个默认的undo表空间(初始大小16M)，用于存储undo log日志。

        - **Temporary Tablespaces**：InnoDB 使用会话临时表空间和全局临时表空间。存储用户创建的临时表等数据。

        - **Doublewrite Buffer Files**：双写缓冲区，innoDB引擎将数据页从Buffer Pool刷新到磁盘前，先将数据页写入双写缓冲区文件中，便于系统异常时恢复数据。文件：#ib_16384_0.dblwr和#ib_16384_1.dblwr

        - Redo Log：重做日志，是用来实现事务的持久性。该日志文件由两部分组成：重做日志缓冲 (redo log buffer) 以及重做日志文件（redo log）前者是在内存中，后者在磁盘中。当事务提交之后会把所有修改信息都会存到该日志中，用于在刷新脏页到磁盘时.发生错误时，进行数据恢复使用。（定期清理）文件：ib_logfile0和ib_logfile0

    - 后台线程  
        在合适的时机将缓冲池的数据刷新到磁盘结构  

        分类：  
        - **Master Thread**：核心后台线程，负责调度其他线程，还负责将缓冲池中的数据异步刷新到磁盘中，保持数据的一致性，还包括脏页的刷新、合并插入缓存、undo页的回收。
        - **IO Thread**：在InnoDB存储引擎中大量使用了AIO（异步非阻塞IO）来处理IO请求，这样可以极大地提高数据库的性能，而IO Thread主要负责这些IO请求的回调。
        
            ![IO-Thread分类](/static/images/IO-Thread分类.png "IO-Thread分类")

            查看：``show engine innodb status;``
        - **Purge Thread**：要用于回收事务已经提交了的undo log，在事务提交之后，undolog可能不用了，就用它来回收。
        - **Page Cleaner Thread**：协助 Master Thread 刷新脏页到磁盘的线程，它可以减轻 Master Thread 的工作压力，减少阻塞。

- 事务原理

    原子性、一致性、持久性 由 redo log 和 undo log 文件实现，隔离性由锁和MVCC机制实现。

    - redo log  
        重做日志，记录的是事务提交时数据页的物理修改，是用来实现事务的**持久性**。
        
        该日志文件由两部分组成：重做日志缓冲（redo log buffer）以及重做日志文件（redo log file），前者是在内存中，后者在磁盘中。当事务提交之后会把所有修改信息都存到该日志文件中，用于在刷新脏页到磁盘，发生错误时，进行数据恢复使用。  

        ![数据更新流程](/static/images/数据更新流程.png "数据更新流程")

    - undo log  
        回滚日志，用于记录数据被修改前的信息，作用包含两个：提供回滚 和 MVCC(多版本并发控制)。  
        
        undo log和redo log记录物理日志不一样，它是逻辑日志。可以认为当delete一条记录时，undo log中会记录一条对应的insert记录，反之亦然，当update一条记录时，它记录一条对应相反的update记录。当执行rollback时，就可以从undo log中的逻辑记录读取到相应的内容并进行回滚。  

        Undo log销毁：undo log在事务执行时产生，事务提交时，并不会立即删除undo log，因为这些日志可能还用于MVCC。  

        Undo log存储：undolog采用段的方式进行管理和记录，存放在前面介绍的rollback segment回滚段中，内部包含1024个undo log
        segment。

- MVCC
    - 基本概念
        - 当前读：读取的是记录的最新版本，读取时还要保证其他并发事务不能修改当前记录，会对读取的记录进行加锁。对于我们日常的操作，如：``select...lock in share mode(共享锁),select...for update、update、insert、delete(排他锁)``都是一种当前读。

        - 快照读：简单的select（不加锁）就是快照读，快照读，读取的是记录数据的可见版本，有可能是历史数据，不加锁，是非阻塞读。  
            - Read Committed：每次select，都生成一个快照读。
            - Repeatable Read：开启事务后第一个select语句才是快照读的地方。
            - Serializable：快照读会退化为当前读。

        - MVCC  
        全称Multi-Version Concurrency Control，多版本并发控制。指维护一个数据的多个版本，使得读写操作没有冲突，快照读为MySQL实现MVCC提供了一个非阻塞读功能。MVCC的具体实现，还需要依赖于数据库记录中的三个隐式字段、undo log日志、read View。

    - 实现原理  
        - 记录中的隐式字段
            - DB_TRX_ID：最近数据修改的事务ID，记录插入这条记录或最后一次修改该记录的事务ID

            - DB_ROLL_PTR：回滚指针，指向这条记录的上一个版本，用于配合undo log，指向上一个版本。

            - DB_ROW_ID：隐藏主键，如果表结构没有指定主键，将会生成该隐藏字段。(没有主键时自动生成)

        - undo log  
            回滚日志，在insert、update、delete的时候产生的便于数据回滚的日志。

            当insert的时候，产生的undo log日志只在回滚时需要，在事务提交后，可被立即删除。

            而update、delete的时候，产生的undo log日志不仅在回滚时需要，在快照读时也需要，不会立即被删除。

        - undo log版本链  
            不同事务或相同事务对同一条记录进行修改，会导致该记录的undo log生成一条记录版本链表，链表的头部是最新的旧记录，链表尾部是最早的旧记录。  

            ![版本链](/static/images/版本链.png "版本链")

        - readview  
            ReadView（读视图）是快照读SQL执行时MVCC提取数据的依据，记录并维护系统当前活跃的事务（未提交的）id。  

            Readview中包含了四个核心字段：  
            ![Readview核心字段](/static/images/Readview核心字段.png "Readview核心字段")

            trx_id：代表是当前事务ID。
            ![访问规则](/static/images/访问规则.png "访问规则")

            **不同的隔离级别，生成ReadView的时机不同：**
            - READ COMMITTED：在事务中每一次执行快照读时生成ReadView。
            - REPEATABLE READ：仅在事务中第一次执行快照读时生成ReadView，后续复用该ReadView。
            
## MySQL管理

- 系统数据库
    Mysql数据库安装完成后，自带了一下四个数据库，具体作用如下：  

    ![四个数据库](/static/images/四个数据库.png "四个数据库")

- 常用工具  
    -  mysql  
        该mysql不是指mysql服务，而是指mysql的客户端工具。  

        语法：``mysql [options] [database]``  
        选项：
        - -U：--user=name       #指定用户名
        - -p：--password[=name] #指定密码
        - -h：--host=name       #指定服务器IP或域名
        - -P：--port=port       #指定连接端口
        - -e：--execute=name    #执行SQL语句并退出

        -e选项可以在Mysql客户端执行sQL语句，而不用连接到MySQL数据库再执行，对于一些批处理脚本，这种方式尤其方便。示例：  
        ``mysql -h192.160.200.202 -uroot -p123456 itcase -e "select * from stu";`` 

    - mysqladmin  
        mysqladmin是一个执行管理操作的客户端程序。可以用它来检查服务器的配置和当前状态、创建并删除数据库等。  

        通过帮助文档查看选项：``mysqladmin－－help``  

        示例：
        ```
        mysqladmin -uroot -p123456 drop 'test07";
        mysqladmin -uroot -p123456 variables;
        ```

    -  mysqlbinlog  
        由于服务器生成的二进制日志文件以二进制格式保存，所以如果想要检查这些文本的文本格式，就会使用到mysqlbinlog日志管理工具。  

        存放位置：``cd /var/lib/mysql``  

        语法：``mysqlbinlog [options] log-files1 log-files2...``  
        选项：
        - d：--database=name    指定数据库名称，只列出指定的数据库相关操作。
        - -o：--offset=#        忽略掉日志中的前n行命令。
        - -r：--result-file=name 将输出的文本格式日志输出到指定文件。
        - -s：--short-form       显示简单格式，省略掉一些信息。
        - --start-datatime=datel1 --stop-datetime=date2     指定日期间隔内的所有日志。
        - -start-position=posl --stop-position=pos2         指定位置间隔内的所有日志。

    - mysqlshow  
        mysqlshow客户端对象查找工具，用来很快地查找存在哪些数据库、数据库中的表、表中的列或者索引。  

        语法：``mysqlshow [options] [db_name [table_name [col_name]]]``  

        选项：
        - --count   显示数据库及表的统计信息（数据库，表均可以不指定）
        - -i        显示指定数据库或者指定表的状态信息

        示例：
        ```
        <!-- 查询每个数据库的表的数量及表中记录的数量 -->
        mysqlshow -uroot -p2143 --count

        <!-- 查询test库中每个表中的字段书，及行数 -->
        mysqlshow -uroot -p2143 test --count

        <!-- 查询test库中book表的详细情况 -->
        mysqlshaw -uroot -p2143 test book --count
        ```

    - mysqldump
        mysqldump客户端工具用来备份数据库或在不同数据库之间进行数据迁移。备份内容包含创建表，及插入表的SQL语句。  

        语法：  
        ```
        mysqldump [options] db_name [tables]
        mysqldump [options] --database/-B db1 [db2 db3...]
        mysqldump [options] --all-databases/-A
        ```  
        连接选项：
        - -u：--user=name         指定用户名
        - -p：--password[=name]   指定密码
        - -h：--host=name         指定服务器ip或域名
        - -P：--port=#            指定连接端口

        输出选项：
        - --add-drop-database       在每个数据库创建语句前加上dropdatabase语句
        - --add-drop-table          在每个表创建语句前加上droptable语句，默认开启；不开启（skip-add-drop-table）
        - -n：--no-create-db        不包含数据库的创建语句
        - -t：--no-create-info      不包含数据表的创建语句
        - -d：no-data               不包含数据
        - -T：--tab=name            自动生成两个文件：一个.sql文件，创建表结构的语句；一个.TxT文件，数据文件

    - mysqlimport/source
        mysqlimport 是客户端数据导入工具，用来导入mysqldump 加-T参数后导出的文本文件。  

        语法：``mysqlimport [options] db_name textfile1 [textile2...]``  

        示例：``mysqlimport -urot -p2143 test /tmp/city.txt``  

        如果需要导入sql文件,可以使用mysql中的source 指令：``source /root/x00oox.sql``