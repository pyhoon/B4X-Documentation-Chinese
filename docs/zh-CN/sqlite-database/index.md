---
title: "B4X SQLite 数据库"
description: "B4X SQLite 数据库（B4X 手册简体中文版）"
source_title: "B4X SQLite Database"
source_edition: "2.5"
source_updated: "2024-05-05"
source_url: "https://www.b4x.com/guides/B4XSQLiteDatabase.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X SQLite 数据库

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-05-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X SQLite Database](https://www.b4x.com/guides/B4XSQLiteDatabase.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言（B4A / B4i / B4J / B4R），B4XPages 可用于跨平台项目。

![B4X 平台](images/img-001-000.png)

## 2 SQLite 数据库

### 2.1 一般信息

本指南介绍在 B4X 语言（B4A、B4i、B4J）中使用 SQLite 数据库。

什么是数据库（源自 Wikipedia）：
数据库是为一个或多个目的组织的数据集合，通常以数字形式存在。数据通常被组织成表格结构，以支持查询、更新和管理。

程序与数据库之间的接口是 SQL 语言。
数据存储在表 (table) 中，每个表有若干列 (column) 和行 (row)。
每一行是一条记录，每一列是记录中的一个字段。

如果你在项目的 Files 选项卡中添加了默认数据库，它位于 `DirAssets` 文件夹中。
即使只是读取，也不能直接在 `DirAssets` 中访问数据库。
因此必须先将其复制到其他文件夹（示例见 SQLiteLight1 程序）。

### 2.2 SQLite 数据库基础

#### 2.2.1 初始化数据库 SQL1.Initialize / SQL1.InitializeSQLite

在使用数据库前，需要先初始化 SQL 对象。

B4A / B4J / B4i（常见写法）：

```b4x
Private SQL1 As SQL
```

初始化（示例）：

```b4x
SQL1.Initialize(File.DirInternal, "persons.db", True)
```

参数通常为：数据库目录、数据库文件名、如果不存在是否创建。

> 注意：B4A 中数据库路径通常使用 `File.DirInternal` 或运行时权限允许的安全目录；不要使用已弃用的外部存储路径。

#### 2.2.2 创建表 CREATE TABLE

```b4x
SQL1.ExecNonQuery("CREATE TABLE IF NOT EXISTS persons (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
```

#### 2.2.3 INTEGER PRIMARY KEY rowid

SQLite 中 `INTEGER PRIMARY KEY` 通常对应内部 `rowid`，可作为唯一标识。

#### 2.2.4 插入数据 INSERT INTO

```b4x
SQL1.ExecNonQuery("INSERT INTO persons VALUES (NULL, 'John', 30)")
```

推荐使用参数化查询（见 2.2.21）。

#### 2.2.5 更新数据 UPDATE

```b4x
SQL1.ExecNonQuery("UPDATE persons SET age = 31 WHERE name = 'John'")
```

#### 2.2.6 读取数据 SELECT

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT * FROM persons")
Do While rs.NextRow
    Log(rs.GetInt("id"))
    Log(rs.GetString("name"))
    Log(rs.GetInt("age"))
Loop
rs.Close
```

#### 2.2.7 过滤 WHERE

```b4x
' 仅年龄 > 20
Dim rs As ResultSet = SQL1.ExecQuery("SELECT * FROM persons WHERE age > 20")

' 姓氏为 Smith
rs = SQL1.ExecQuery("SELECT * FROM persons WHERE LastName = 'Smith'")

' 文本包含
rs = SQL1.ExecQuery("SELECT FirstName, LastName FROM persons WHERE FirstName LIKE '%oh%'")
```

#### 2.2.8 排序 ORDER BY

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT * FROM persons ORDER BY LastName ASC")
rs = SQL1.ExecQuery("SELECT * FROM persons ORDER BY age DESC")
```

#### 2.2.9 限制行数 LIMIT / OFFSET

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT * FROM persons LIMIT 3")        ' 前 3 行
rs = SQL1.ExecQuery("SELECT * FROM persons LIMIT 1 OFFSET 3") ' 跳过前 3 行后取 1 行
```

#### 2.2.10 日期/时间函数

SQLite 日期/时间函数示例：

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT date('now')")                 ' 2013-07-15
rs = SQL1.ExecQuery("SELECT time('now')")                                 ' 12:54:32
rs = SQL1.ExecQuery("SELECT datetime('now')")                             ' 2013-07-15 12:54:32
rs = SQL1.ExecQuery("SELECT strftime('%d.%m.%Y', 'now')")                 ' 15.07.2013
```

存储日期时可用 `Ticks`（毫秒）并在查询中转换：

```b4x
DateTime.DateFormat = "yyyy-MM-dd HH:mm:ss"
Dim DateTicks As Long = DateTime.DateParse("2013-07-15 00:00:00")
Query = "INSERT INTO persons VALUES(NULL, 'Alain', 'Baur', 876, " & DateTicks & ", 524.45, 'Lausanne')"
SQL1.ExecNonQuery(Query)

Dim rs As ResultSet = SQL1.ExecQuery("SELECT datetime(birthdate / 1000, 'unixepoch', 'localtime') FROM persons WHERE ID = 26")
```

#### 2.2.11 其他函数

##### 2.2.11.1 获取列数据类型 `typeof()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT typeof(FirstName), typeof(LastName), typeof(age), typeof(birthdate), typeof(Height), typeof(City) FROM persons WHERE ID = 5")
```

##### 2.2.11.2 获取列数据最大长度 `length()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT max(length(FirstName)) FROM persons")
```

##### 2.2.11.3 获取子字符串 `substr()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT FirstName, substr(FirstName, 2, 4) FROM persons")
```

##### 2.2.11.4 替换字符串 `replace()`

```b4x
SQL1.ExecNonQuery("UPDATE persons SET FirstName = replace(FirstName, 'A', 'AA')")
```

##### 2.2.11.5 查找子字符串 `instr()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT FirstName, instr(FirstName, 'in') FROM persons WHERE instr(FirstName, 'in') > 0")
```

##### 2.2.11.6 四舍五入 `round()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT Height, round(Height) FROM persons")
```

##### 2.2.11.7 获取行数 `count()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT count(FirstName) FROM persons")
```

##### 2.2.11.8 获取数据库中的表 `sqlite_master`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT name FROM sqlite_master WHERE type = 'table'")
```

##### 2.2.11.9 获取表的列名（通过空查询）

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT * FROM persons LIMIT 1")
For i = 0 To rs.ColumnCount - 1
    Log(rs.GetColumnName(i))
Next
```

##### 2.2.11.10 获取变更行数 `changes()`

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT changes()")
```

##### 2.2.11.11 获取 PRIMARY KEY / rowid

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT rowid FROM persons")
```

##### 2.2.11.12 获取最后插入的 rowid

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("SELECT last_insert_rowid()")
```

#### 2.2.12 ResultSet（B4A、B4i、B4J）

`ResultSet` 用于读取查询结果，常用方法：

- `NextRow`
- `GetInt` / `GetInt2`
- `GetLong` / `GetLong2`
- `GetDouble` / `GetDouble2`
- `GetString` / `GetString2`
- `GetBlob` / `GetBlob2`
- `Close`

`GetXxx2` 使用列索引，`GetXxx` 使用列名。

#### 2.2.13 Cursor（仅 B4A）

B4A 中旧代码可能使用 `Cursor`。建议优先使用 `ResultSet`，因为它更简单且跨平台。

#### 2.2.14 获取表信息 PRAGMA

```b4x
Dim rs As ResultSet = SQL1.ExecQuery("PRAGMA table_info(persons)")
Do While rs.NextRow
    Log(rs.GetString("name"))
Loop
rs.Close
```

#### 2.2.15 删除数据 DELETE FROM

```b4x
SQL1.ExecNonQuery("DELETE FROM persons WHERE id = 1")
```

#### 2.2.16 重命名表 ALTER TABLE ... RENAME TO

```b4x
SQL1.ExecNonQuery("ALTER TABLE TableName RENAME TO NewTableName")
```

#### 2.2.17 添加列 ALTER TABLE ... ADD COLUMN

```b4x
SQL1.ExecNonQuery("ALTER TABLE TableName ADD COLUMN ColN TEXT")
```

##### 2.2.17.1 添加列后更新数据库

添加新列后，可为已有行设置默认值：

```b4x
' 将新列所有行设为空字符串
SQL1.ExecNonQuery("UPDATE TableName SET ColN = ''")

' 按条件更新
SQL1.ExecNonQuery("UPDATE TableName SET ColN = 'ValueNew' WHERE ColN = 'ValueOld'")
```

#### 2.2.18 删除表 DROP TABLE

`DROP TABLE` 会从数据库中完全删除表及其索引/触发器，无法恢复。`IF EXISTS` 可避免表不存在时报错。

```b4x
SQL1.ExecNonQuery("DROP TABLE IF EXISTS TableName")
```

#### 2.2.19 插入图片

可将图片作为 BLOB 存储。

##### 2.2.19.1 从文件插入

```b4x
Dim InputStream1 As InputStream
InputStream1 = File.OpenInput(File.DirAssets, "smiley.gif")
Dim OutputStream1 As OutputStream
OutputStream1.InitializeToBytesArray(1000)
File.Copy2(InputStream1, OutputStream1)
Dim Buffer() As Byte
Buffer = OutputStream1.ToBytesArray
SQL1.ExecNonQuery2("INSERT INTO table2 VALUES('smiley', ?)", Array As Object(Buffer))
```

##### 2.2.19.2 从 Bitmap 插入

将 `Bitmap` 写入 `OutputStream`，再转换为字节数组并插入。

#### 2.2.20 读取图片

```b4x
Dim rs As ResultSet = SQL1.ExecQuery2("SELECT image FROM table2 WHERE name = ?", Array As String("smiley"))
rs.NextRow
Dim Buffer() As Byte = rs.GetBlob("image")
Dim InputStream1 As InputStream
InputStream1.InitializeFromBytesArray(Buffer, 0, Buffer.Length)
Dim bmp As Bitmap
bmp.Initialize2(InputStream1)
rs.Close
```

#### 2.2.21 ExecQuery vs ExecQuery2 / ExecNonQuery vs ExecNonQuery2

推荐使用参数化版本：

- `ExecQuery2` / `ExecNonQuery2`（也有 `ExecQuerySingleResult2`）

优点：
- 避免 SQL 注入/字符串转义问题
- 自动处理文本中的引号等特殊字符
- 代码更安全、更清晰

示例：

```b4x
' ExecQuery（需自行处理引号与类型）
ResultSet1 = SQL1.ExecQuery("SELECT * FROM TableName WHERE Col1 = '" & MyText & "' AND Col2 >= " & minVal & " AND Col2 <= " & maxVal)

' ExecQuery2（推荐：用 ? 占位）
ResultSet1 = SQL1.ExecQuery2("SELECT * FROM TableName WHERE Col1 = ? AND Col2 >= ? AND Col2 <= ?", Array As String(MyText, minVal, maxVal))
```

```b4x
' ExecNonQuery
SQL1.ExecNonQuery("INSERT INTO table1 VALUES('abc', 1, 2)")

' ExecNonQuery2（推荐）
SQL1.ExecNonQuery2("INSERT INTO table1 VALUES(?, ?, ?)", Array As String("abc", 3, 4))
```

注意：使用 `ExecQuery`/`ExecNonQuery` 时，文本值需要自己加引号；使用 `ExecQuery2`/`ExecNonQuery2` 时不要手动加引号。

#### 2.2.22 批量插入与事务（BeginTransaction / EndTransaction）

逐条插入大量数据时很慢。应使用事务：

```b4x
SQL1.BeginTransaction
Try
   For i = 1 To 500
      SQL1.ExecNonQuery2("INSERT INTO table1 VALUES ('def', ?, ?)", Array As String(i, i))
   Next
   SQL1.TransactionSuccessful
Catch
   Log(LastException.Message) 'no changes will be made
End Try
SQL1.EndTransaction
```

说明：只有调用 `TransactionSuccessful` 后，事务中的更改才会提交；发生异常时不会提交更改。

#### 2.2.23 异步查询

SQL 库支持异步方法（例如 `ExecQueryAsync` / `AddNonQueryToBatch` / `ExecNonQueryBatch`），可避免阻塞主线程。

```b4x
Dim SenderFilter As Object = SQL1.ExecQueryAsync("SQL", "SELECT * FROM persons", Null)
Wait For (SenderFilter) SQL_QueryComplete (Success As Boolean, rs As ResultSet)
If Success Then
    Do While rs.NextRow
        Log(rs.GetString("name"))
    Loop
    rs.Close
End If
```

#### 2.2.24 批量插入 AddNonQueryToBatch / ExecNonQueryBatch

```b4x
For i = 1 To 1000
    SQL1.AddNonQueryToBatch("INSERT INTO table1 VALUES (?, ?)", Array As Object(i, "Name " & i))
Next
Dim SenderFilter As Object = SQL1.ExecNonQueryBatch("SQL")
Wait For (SenderFilter) SQL_NonQueryComplete (Success As Boolean)
Log("Success = " & Success)
```

### 2.3 多表

数据库可以包含多个表。示例（SQLiteLight4）使用 3 个表：`Stock`、`Products`、`Suppliers`。

```b4x
Query = "SELECT Stock.Number, Products.Name AS Product, Suppliers.Name AS Supplier, " & _
        "Products.Price AS Price, Stock.Number * Products.Price AS Value, " & _
        "date(Stock.Date / 1000, 'unixepoch') AS Date"
Query = Query & " FROM Stock, Products, Suppliers"
Query = Query & " WHERE Products.rowid = Stock.ProductID AND Suppliers.rowid = Products.SupplierID"
```

要点：
- 通过 `WHERE` 建立表关联（如 `Products.rowid = Stock.ProductID`）。
- 可用 `AS` 指定列别名。
- 日期若以 B4X `Ticks` 存储，需除以 1000 再用 SQLite `date(..., 'unixepoch')`。

### 2.4 事务速度

当需要执行大量插入时，应使用 `BeginTransaction` / `EndTransaction`，速度会显著提升。只有调用 `TransactionSuccessful` 才会提交；异常时不提交更改。

```b4x
SQL1.BeginTransaction
Try
    For i = 1 To 1000
        SQL1.ExecNonQuery("INSERT INTO table1 VALUES(...)")
    Next
    SQL1.TransactionSuccessful
Catch
    Log(LastException.Message) 'no changes will be made
End Try
SQL1.EndTransaction
```

### 2.5 第一步

#### 2.5.1 引用 SQLite 库

在 IDE 的 Libs（库）选项卡中勾选 SQL/SQLite 相关库（按平台而定）。

#### 2.5.2 声明 SQLite

建议在公共位置声明：

```b4x
Sub Process_Globals
    Public SQL1 As SQL
    Public SQLDataBasePath As String
    Public SQLDataBaseName As String
End Sub
```

B4XPages 项目中通常放在 `B4XMainPage`；B4A 也可放在 `Starter` 服务模块。

#### 2.5.3 初始化 SQLite

设置路径和文件名后初始化（路径因平台而异）。若数据库来自 `File.DirAssets`，首次运行时先复制到可写目录。

```b4x
SQLDataBasePath = xui.DefaultFolder
SQLDataBaseName = "persons.db"
SQL1.Initialize(SQLDataBasePath, SQLDataBaseName, True)
```

### 2.6 第一个简单示例：SQLiteLight1

示例演示基本 CRUD：创建数据库、添加、读取、更新、删除记录。

典型代码结构：

```b4x
Sub CreateDatabase
    SQL1.ExecNonQuery("CREATE TABLE IF NOT EXISTS persons (ID INTEGER PRIMARY KEY, Name TEXT, Age INTEGER)")
End Sub

Sub AddEntry(Name As String, Age As Int)
    SQL1.ExecNonQuery2("INSERT INTO persons VALUES (NULL, ?, ?)", Array As Object(Name, Age))
End Sub

Sub ReadDatabase
    Dim rs As ResultSet = SQL1.ExecQuery("SELECT * FROM persons")
    Do While rs.NextRow
        Log(rs.GetInt("ID") & " / " & rs.GetString("Name") & " / " & rs.GetInt("Age"))
    Loop
    rs.Close
End Sub

Sub UpdateEntry(ID As Int, Name As String, Age As Int)
    SQL1.ExecNonQuery2("UPDATE persons SET Name = ?, Age = ? WHERE ID = ?", Array As Object(Name, Age, ID))
End Sub

Sub DeleteEntry(ID As Int)
    SQL1.ExecNonQuery2("DELETE FROM persons WHERE ID = ?", Array As Object(ID))
End Sub
```

### 2.7 第二个简单示例：SQLiteLight2

在 SQLiteLight1 基础上增加界面展示（如表格显示、筛选、选中行编辑等）。核心数据库逻辑仍然是 SQL 查询 + `ResultSet` 读取。

### 2.8 第三个简单示例：SQLiteLight3

进一步完善界面与数据库操作流程（示例项目见源码）。

### 2.9 第四个示例：SQLiteLight4

更完整的示例，包含更多实际操作场景（示例项目见源码）。

### 2.10 SQLite Viewer

SQLite Viewer 是一个 B4J 工具程序，可用于查看/调试 SQLite 数据库（表、数据、结构）。当数据库行为异常时，可用它检查实际内容。

## 3 DBUtils 版本 2

DBUtils 是一个代码模块（非库），封装了常见 SQLite 操作，减少重复代码。它有 B4A/B4i/B4J 版本，接口基本一致。

### 3.1 DBUtils 函数（常用）

- `CopyDBFromAssets(FileName As String)`（B4A/B4i）：将数据库从 assets 复制到可写目录。
- `CopyDBFromAssets(Dir As String, FileName As String)`（B4J）：从指定目录复制数据库。
- `CreateTable(SQL As SQL, TableName As String, FieldsAndTypes As Map, PrimaryKey As String)`：创建表（若不存在）。
- `DropTable(SQL As SQL, TableName As String)`：删除表。
- `TableExists(SQL As SQL, TableName As String) As Boolean`：判断表是否存在。
- `InsertMaps(SQL As SQL, TableName As String, ListOfMaps As List)`：批量插入 Map 列表。
- `UpdateRecord(SQL As SQL, TableName As String, Field As String, NewValue As Object, WhereFieldEquals As Map)`：更新记录。
- `UpdateRecord2(...)`：按条件更新多个字段。
- `DeleteRecord(SQL As SQL, TableName As String, WhereFieldEquals As Map)`：删除记录。
- `ExecuteMemoryTable(SQL As SQL, Query As String, StringArgs() As String, Limit As Int) As List`：查询结果转为 List（每行是字符串数组）。
- `ExecuteMap(SQL As SQL, Query As String, StringArgs() As String) As Map`：读取单行到 Map。
- `ExecuteListView(SQL As SQL, Query As String, StringArgs() As String, Limit As Int, ListView1 As ListView, TwoLines As Boolean)`（B4A）：填充 ListView。
- `ExecuteSpinner(SQL As SQL, Query As String, StringArgs() As String, Limit As Int, Spinner1 As Spinner)`（B4A）：填充 Spinner。
- `ExecuteJSON(SQL As SQL, Query As String, StringArgs() As String, Limit As Int, DBTypes As List) As String`：导出 JSON。
- `ExecuteHtml(SQL As SQL, Query As String, StringArgs() As String, Limit As Int, Clickable As Boolean) As String`：导出 HTML 表格。
- `GetDBVersion / SetDBVersion`：读取/设置数据库版本。
- `GetTables / GetFieldsInfo`：获取表和字段信息。

示例：创建表与插入。

```b4x
DBUtils.CreateTable(SQL1, "persons", _
    CreateMap("id": DBUtils.DB_INTEGER, "name": DBUtils.DB_TEXT, "age": DBUtils.DB_INTEGER), _
    "id")

Dim m As Map = CreateMap("name": "John", "age": 30)
DBUtils.InsertMaps(SQL1, "persons", Array(m))
```

### 3.2 DBUtilsDemo 示例（B4XPages 项目）

DBUtilsDemo 展示了在 B4XPages 项目中使用 DBUtils 进行数据库操作。不同平台代码差异较小，主要是数据库路径与 UI 控件差异；数据库逻辑可复用。

## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)

### 第 5 页
![第 5 页截图](images/img-005-004.png)
![第 5 页截图](images/img-005-005.png)
![第 5 页截图](images/img-005-006.png)
![第 5 页截图](images/img-005-007.png)

### 第 32 页
![第 32 页截图](images/img-032-008.png)

### 第 34 页
![第 34 页截图](images/img-034-009.png)
![第 34 页截图](images/img-034-010.png)
![第 34 页截图](images/img-034-011.png)

### 第 38 页
![第 38 页截图](images/img-038-012.png)
![第 38 页截图](images/img-038-013.png)
![第 38 页截图](images/img-038-014.png)

### 第 45 页
![第 45 页截图](images/img-045-016.png)

### 第 46 页
![第 46 页截图](images/img-046-018.png)

### 第 51 页
![第 51 页截图](images/img-051-022.png)
![第 51 页截图](images/img-051-023.png)

### 第 55 页
![第 55 页截图](images/img-055-024.png)

### 第 56 页
![第 56 页截图](images/img-056-025.png)
![第 56 页截图](images/img-056-026.png)

### 第 57 页
![第 57 页截图](images/img-057-027.png)
![第 57 页截图](images/img-057-028.png)

### 第 65 页
![第 65 页截图](images/img-065-030.png)
![第 65 页截图](images/img-065-031.png)
![第 65 页截图](images/img-065-032.png)

