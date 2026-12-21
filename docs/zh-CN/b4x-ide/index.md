---
title: "B4X 集成开发环境"
description: "B4X 集成开发环境（B4X 手册简体中文版）"
source_title: "B4X IDE"
source_edition: "2.6"
source_updated: "2025-04-22"
source_url: "https://www.b4x.com/guides/B4XIDE.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X 集成开发环境

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.6 · 最后更新：2025-04-22  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00 · B4R 4.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2025 Anywhere Software  
> 英文原版：[B4X IDE](https://www.b4x.com/guides/B4XIDE.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

> 说明：本章为 Phase 3 初稿。IDE 手册篇幅较大（145 页），本稿覆盖主要菜单、编辑器、标签页、库/文件/日志、导航与调试等核心工作流；原书中的大量逐步截图和细节将在后续校订中继续补齐。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言（B4A / B4i / B4J / B4R）。

![B4X 平台](images/img-001-000.png)

## 2 IDE 总览

B4X IDE 是 B4A、B4i、B4J、B4R 共用的集成开发环境 (Integrated Development Environment)。

### 2.1 创建新项目

#### 2.1.1 创建新的 B4A 或 B4i 项目

通过 `File`（文件）> `New`（新建）选择对应平台模板。

#### 2.1.2 创建新的 B4J 项目

同样通过新建项目对话框选择 B4J 模板。

### 2.2 打开现有项目

通过 `File`（文件）> `Open`（打开）选择项目文件（`.b4a` / `.b4i` / `.b4j` / `.b4r`）。

## 3 标题栏、菜单与工具栏

### 3.1 标题栏

显示当前项目/文件等信息。

#### 3.1.1 最近代码位置（AutoBookmarks）

最近代码位置和设计器布局会以标签形式显示在窗口标题区域。IDE 会根据最近访问、修改等因素决定标签列表，并随项目保存/恢复。

- 点击标题栏中的位置标签可跳转。
- 也可按 `Ctrl + 3` 等快捷方式跳转到对应位置（按序号）。

要禁用 AutoBookmarks：关闭 IDE，编辑对应产品的 `b4xV5.ini`（`%AppData%\Anywhere Software\...`），将 `ShowAutoBookmarks` 设为 `False`。

#### 3.1.2 快速搜索框

用于在 IDE 中快速查找代码/符号（见“快速搜索”章节）。

### 3.2 工具栏

常用按钮（部分）：
- 新建（Ctrl+N）/打开/保存（Ctrl+S）/导出 Zip
- 复制/剪切/粘贴、撤销/重做
- 书签、后退/前进（Alt+Left/Alt+Right）、导航历史（Alt+N）
- 块注释（Ctrl+Q）/取消块注释（Ctrl+W）、缩进
- 运行（F5）；调试 Step In/Over/Out（F8/F9/F10）、Stop、Restart（F11）
- 编译选项与条件编译选项

### 3.3 File（文件）菜单

- New / Open Source / Save / Export As Zip
- Print Preview / Print
- Exit
- 最近打开项目列表

### 3.4 Edit（编辑）菜单

- Cut / Copy / Paste / Duplicate Line
- Undo / Redo / Move Line(s) Up-Down
- Find / Replace、Quick Search、Find All References、Find Sub
- Block Comment/Uncomment、Auto Format
- Remove All Breakpoints、Outlining

### 3.5 Project（项目）菜单

常见项（按平台略有差异）：Add New/Existing Module、Build Configurations、Compile to Library (Alt+5)、Libraries Manager、B4J Build Standalone Package 等。

#### 3.5.1 Build Configurations

- **Debug**：调试版本，包含调试信息，输出路径通常为 `Bin/Debug`。
- **Release**：发行版本，已压缩和优化，输出路径通常为 `Bin/Release`。
- 自定义配置：可通过 `Configure` 创建自定义 Build Configurations，并设置不同的 Packager 属性。

#### 3.5.2 Packager 属性（重要）

Build Configurations 中的 `Packager` 标签页提供以下关键属性：

- **ExeName**：可执行文件名称（B4J 默认为 `project.exe`）。
- **IconFile**：图标文件路径（如 `..\Files\app.ico`）。
- **IncludedModules**：包含的模块列表，用于控制哪些模块被打包。
- **AdditionalModuleInfoString**：附加模块信息字符串，通常用于记录版权或其他元数据。

> 示例：`PackagerProperty: ExeName = MyApp`、`PackagerProperty: IconFile = ..\\Files\\app.ico`。

#### 3.5.3 Libraries Manager

用于管理和浏览已安装的附加库。可查看库版本、来源和依赖关系。

### 3.6 Tools（工具）菜单

#### 3.6.1 IDE Options（IDE 选项）

##### 3.6.1.1 Language（语言）

在 `Tools > IDE Options > Language` 中选择界面显示语言（简体中文、English 等）。更改后需重启 IDE 生效。

##### 3.6.1.2 Themes（主题）

可选的视觉主题，控制 IDE 界面的颜色方案。目前主要有浅色和深色两种模式。

##### 3.6.1.3 Font Picker（字体选择）

自定义 IDE 编辑器的字体和大小。修改后将应用于所有打开的文档。

##### 3.6.1.4 Auto Save（自动保存）

启用后，IDE 每隔指定间隔自动保存打开的文件。默认间隔为 5 分钟，可在设置中自定义。

##### 3.6.1.5 Auto Backup（自动备份）

每次保存时自动创建备份文件，保留最近 N 个备份（默认 5 个）。备份文件存储在项目的 `.backup` 目录下。

##### 3.6.1.6 Configure Process Timeout（配置进程超时）

设置 IDE 等待后台进程（如编译、打包）的最大时间。若进程超时，IDE 会终止该操作并报错。默认值因平台而异。

##### 3.6.1.7 Disable Implicit Auto Completion（禁用隐式自动完成）

关闭编辑器中的隐式自动完成功能。即使未启用 `Auto Complete`（显式自动完成），某些键入行为仍可能受隐式完成影响。勾选此选项可完全禁用此类行为。

#### 3.6.2 Take Screenshot（B4A）
使用 `Tools > Take Screenshot` 可快速截取当前设备屏幕或模拟器画面，图片将保存在项目的 `Screenshots` 文件夹。

#### 3.6.3 Create Video（B4A）
记录编译过程或设备操作视频。可导出为 MP4 格式，便于制作教程或调试录像。

#### 3.6.4 Clean Files Folder (unused files)
清理项目中长时间未使用的文件。IDE 会扫描 `Additional Libraries` 文件夹，移除不再引用的库文件，释放磁盘空间。

#### 3.6.5 Clean Project
清理编译生成的缓存和中间文件（如 `.class`、`.jar`、`.exe` 等），确保下次编译从干净状态开始。

#### 3.6.6 Configure Paths（配置路径）

需要正确配置 javac、SDK、附加库等路径（按平台不同）。

- **javac.exe**（B4A/B4i/B4J）：指向 JDK 的 javac 可执行文件路径。
- **Additional Libraries（附加库）**：建议使用独立目录，按平台分类（`B4A`, `B4i`, `B4J`, `B4R`, `B4X`），避免 IDE 升级时覆盖。
- **B4A**：配置 Android SDK 路径、`javac.exe` 位置和附加库文件夹。
- **B4i**：配置 `javac.exe` 路径和 Keys 文件夹。
- **B4J**：配置 `javac.exe` 路径和 Java 运行环境。
- **B4R**：配置 Arduino IDE 路径和串口设置。

#### 3.6.7 SDK Manager（B4A）

打开 Android SDK 管理器，查看和管理已安装的 SDK 版本、平台和工具。可用于下载缺失的平台版本或更新现有 SDK。

#### 3.6.8 Jetifier / AndroidX（B4A）

自动将旧的 Android 支持库迁移到 AndroidX。勾选后 IDE 会在编译时自动转换，避免兼容性问题。

#### 3.5.1 添加新模块

可添加 Standard Class、Service、Code Module、B4XPage 等（按平台）。

##### 3.5.1.1 类模块

类模块用于封装对象和逻辑；B4XPages 项目中页面通常也是类模块。

#### 3.5.2 添加现有模块

可导入已有 `.bas` / `.b4x` 等模块文件。

#### 3.5.3 B4J Build Standalone Package

B4J 可通过 Build Standalone Package 生成可分发包（配合 Java/JDK/打包工具）。

### 3.6 Tools（工具）菜单

#### 3.6.1 IDE Options（IDE 选项）

##### 3.6.1.1 Language（语言）
##### 3.6.1.2 Themes（主题）
##### 3.6.1.3 Font Picker（字体选择）
##### 3.6.1.4 Auto Save（自动保存）
##### 3.6.1.5 Auto Backup（自动备份）
##### 3.6.1.6 Configure Process Timeout（配置进程超时）
##### 3.6.1.7 Disable Implicit Auto Completion（禁用隐式自动完成）

#### 3.6.2 Take Screenshot（B4A）
#### 3.6.3 Create Video（B4A）
#### 3.6.4 Clean Files Folder (unused files)
#### 3.6.5 Clean Project
#### 3.6.6 Configure Paths（配置路径）

需要正确配置 javac、SDK、附加库等路径（按平台不同）。

- **javac.exe**（B4A/B4i/B4J）：指向 JDK 的 javac。
- **Additional Libraries（附加库）**：建议使用独立目录（按 B4A/B4i/B4J/B4R/B4X 分子目录）。
- **Shared Modules（共享模块）**：可选，存放跨项目共用模块。

#### 3.6.7 SDK Manager（B4A）

用于安装/更新 Android SDK 组件。注意：即使出现“Recommended”，也不要盲目安装，除非论坛/官方明确建议（按原文提醒）。

#### 3.6.8 Jetifier / AndroidX（B4A）

Android Support Library 已迁移到 AndroidX。B4A IDE 会自动处理部分迁移（库引用更新、编译时选择 androidx 库、部分引用转换）。

使用步骤（原文）：
1. `Tools - B4A Sdk manager`：安装推荐项（切换到 AndroidX）。
2. `Tools - Jetifier`：点击 Jetify 处理需要转换的附加库（生成 `*.androidx.jar`/`.androidx.aar`）。
3. 重新编译项目，编译日志中会显示 `(AndroidX SDK)`。

### 3.7 Windows（窗口）菜单

显示/隐藏日志、库管理器、文件管理器等窗口。

### 3.8 Help（帮助）菜单

- Online Help（在线帮助）
- About（关于）

### 3.9 右键菜单

代码区和标签页支持上下文菜单。

### 3.10 编译模式

#### 3.10.1 B4A 和 B4J

包括 Debug、Release、Release (obfuscated) 等模式。

#### 3.10.2 B4i
#### 3.10.3 B4R

## 4 代码区

### 4.1 拆分代码区

可同时查看同一文件或不同文件的多个区域。

### 4.2 新版本提示
### 4.3 IDE 文本大小

可调整编辑器字体大小。

### 4.4 代码头部属性

#### 4.4.1 B4A
- Project Attributes
- Activity Attributes
- Service Attributes

#### 4.4.2 B4i / 4.4.3 B4J / 4.4.4 B4R

不同平台有对应的项目/模块属性。

### 4.5 撤销 / 重做
### 4.6 折叠子程序
### 4.7 折叠整个代码
### 4.8 #Regions

```b4x
#Region Project Attributes
#End Region
```

### 4.9 Toggle Outlining（Ctrl + 0）
### 4.10 复制选中文本块
### 4.11 上移/下移行（Alt + Up / Alt + Down）
### 4.12 查找 / 替换
### 4.13 注释与取消注释
### 4.14 书签
### 4.15 缩进
### 4.16 自动格式化

### 4.17 悬停文档提示

鼠标悬停在子程序、关键字、对象、变量类型、视图类型上可显示文档提示。

### 4.18 自动完成（Auto Completion）

输入时显示成员和参数提示，提高编码效率。

### 4.19 Goto Identifier
### 4.20 复制代码片段
### 4.21 内置文档

可在 IDE 内查看对象/方法文档并复制示例。

#### 4.21.2 Create Type routine
#### 4.21.3 在 IDE 中跳转到最近位置

### 4.22 跳转到代码行
### 4.23 跳转到子程序
### 4.24 高亮相同词
### 4.25 断点

点击代码左侧边栏可设置/取消断点。

### 4.26 Color Picker（颜色选择器）
### 4.27 Icon Picker（图标选择器）
### 4.28 左侧颜色标记
### 4.29 注释链接（Ctrl + 点击）

支持 `http(s)://`、`file://`、`ide://` 等链接。

#### 4.29.3 ide://

可用于跳转或运行命令，例如打开其他 IDE/项目。

### 4.30 Ctrl + Click 布局文件名打开 Designer

## 5 标签页

IDE 下方/侧边包含多个功能标签页。

### 5.1 浮动标签页窗口
### 5.2 Float（浮动）
### 5.3 Auto Hide（自动隐藏）
### 5.4 Close（关闭）

### 5.5 Modules（模块）与子程序列表

显示模块、子程序，便于导航。

- 支持模块分组
- 支持相对/绝对路径链接模块
- `Ctrl + E` 搜索子程序/模块/行号

### 5.6 Files Manager（文件管理器，B4A/B4i/B4J）

用于管理项目 Files 文件夹中的资源。

- 添加/移除文件
- 同步文件
- 过滤文件
- 配置外部编辑器

### 5.7 Logs（日志）

显示编译和运行日志。

#### 5.7.1 Jump to …
可从日志跳转到代码位置。

#### 5.7.2 编译警告

##### 5.7.2.1 忽略警告
##### 5.7.2.2 警告列表

### 5.8 Libraries Manager（库管理器）

勾选项目使用的库。

- 搜索库
- 查看在线版本号
- 过滤
- 右键菜单

### 5.9 Quick Search（快速搜索）

全局快速搜索代码内容。

### 5.10 Find All References（F7）

查找变量/子程序/类型等引用位置。

## 6 直接从 IDE 打开布局文件

### 6.1 在代码中直接打开

Ctrl + 点击布局文件名。

### 6.2 从 Files Manager 打开

双击或通过上下文菜单打开。

## 7 IDE 导航

- `Alt + Left / Alt + Right`：后退/前进
- `Alt + N`：导航栈菜单
- 分屏查看
- `Ctrl + E`：搜索子程序或模块
- `Ctrl + Click`：跳转到定义
- `F7`：查找所有引用
- `Ctrl + F`：快速搜索
- 模块标签滚动

## 8 调试

### 8.1 B4A、B4i、B4J

#### 8.1.1 Debug 模式

使用 Debug 编译/运行，在断点处暂停并检查变量。

调试工具栏常用操作：

- Run（F5）
- Step In（F8）
- Step Over（F9）
- Step Out（F10）
- Stop
- Restart（F11）

#### 8.1.2 Debug 窗口

- 状态按钮：运行/暂停/单步
- 断点窗口：查看断点列表
- Watch（监视）窗口：查看变量/表达式
- 对象窗口：检查对象内容

#### 8.1.3 断点

在代码行左侧点击设置/取消断点；程序运行到断点会暂停，可配合单步执行观察流程。

#### 8.1.4 使用日志

结合 `Log()` 与调试器定位问题：

```b4x
Log("value = " & value)
```

#### 8.1.5 在调试器中修改代码

某些情况下可在调试流程中配合修改并重新运行（以 IDE 实际支持为准）。

#### 8.1.6 Debug (legacy) 模式（B4A）

旧版调试模式（兼容场景）。

### 8.2 调试 B4R

B4R 支持板载调试流程（按板卡和配置）。示例可参考 TrafficLight 项目。


## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)
![第 1 页截图](images/img-001-004.png)

### 第 3 页
![第 3 页截图](images/img-003-006.png)
![第 3 页截图](images/img-003-007.png)
![第 3 页截图](images/img-003-008.png)
![第 3 页截图](images/img-003-010.png)
![第 3 页截图](images/img-003-013.png)
![第 3 页截图](images/img-003-014.png)

### 第 4 页
![第 4 页截图](images/img-004-015.png)
![第 4 页截图](images/img-004-016.png)
![第 4 页截图](images/img-004-017.png)
![第 4 页截图](images/img-004-018.png)
![第 4 页截图](images/img-004-019.png)
![第 4 页截图](images/img-004-020.png)
![第 4 页截图](images/img-004-021.png)
![第 4 页截图](images/img-004-022.png)
![第 4 页截图](images/img-004-023.png)

### 第 5 页
![第 5 页截图](images/img-005-024.png)

### 第 7 页
![第 7 页截图](images/img-007-030.png)
![第 7 页截图](images/img-007-031.png)
![第 7 页截图](images/img-007-032.png)
![第 7 页截图](images/img-007-033.png)

### 第 8 页
![第 8 页截图](images/img-008-034.png)

### 第 9 页
![第 9 页截图](images/img-009-036.png)
![第 9 页截图](images/img-009-037.png)
![第 9 页截图](images/img-009-038.png)
![第 9 页截图](images/img-009-039.png)

### 第 10 页
![第 10 页截图](images/img-010-040.png)
![第 10 页截图](images/img-010-041.png)
![第 10 页截图](images/img-010-042.png)
![第 10 页截图](images/img-010-043.png)
![第 10 页截图](images/img-010-044.png)

### 第 11 页
![第 11 页截图](images/img-011-050.png)
![第 11 页截图](images/img-011-052.png)
![第 11 页截图](images/img-011-053.png)
![第 11 页截图](images/img-011-054.png)
![第 11 页截图](images/img-011-056.png)
![第 11 页截图](images/img-011-057.png)
![第 11 页截图](images/img-011-058.png)

### 第 12 页
![第 12 页截图](images/img-012-059.png)
![第 12 页截图](images/img-012-060.png)
![第 12 页截图](images/img-012-061.png)
![第 12 页截图](images/img-012-062.png)
![第 12 页截图](images/img-012-063.png)
![第 12 页截图](images/img-012-065.png)
![第 12 页截图](images/img-012-066.png)
![第 12 页截图](images/img-012-073.png)
![第 12 页截图](images/img-012-074.png)
![第 12 页截图](images/img-012-075.png)
![第 12 页截图](images/img-012-076.png)
![第 12 页截图](images/img-012-081.png)
![第 12 页截图](images/img-012-085.png)

### 第 13 页
![第 13 页截图](images/img-013-087.png)
![第 13 页截图](images/img-013-088.png)
![第 13 页截图](images/img-013-089.png)

### 第 14 页
![第 14 页截图](images/img-014-090.png)
![第 14 页截图](images/img-014-091.png)
![第 14 页截图](images/img-014-092.png)

### 第 15 页
![第 15 页截图](images/img-015-093.png)
![第 15 页截图](images/img-015-094.png)
![第 15 页截图](images/img-015-095.png)
![第 15 页截图](images/img-015-096.png)
![第 15 页截图](images/img-015-097.png)
![第 15 页截图](images/img-015-098.png)

### 第 16 页
![第 16 页截图](images/img-016-099.png)
![第 16 页截图](images/img-016-100.png)
![第 16 页截图](images/img-016-101.png)
![第 16 页截图](images/img-016-102.png)
![第 16 页截图](images/img-016-103.png)
![第 16 页截图](images/img-016-105.png)

### 第 17 页
![第 17 页截图](images/img-017-106.png)
![第 17 页截图](images/img-017-107.png)
![第 17 页截图](images/img-017-108.png)

### 第 19 页
![第 19 页截图](images/img-019-109.png)
![第 19 页截图](images/img-019-110.png)
![第 19 页截图](images/img-019-111.png)
![第 19 页截图](images/img-019-112.png)

### 第 20 页
![第 20 页截图](images/img-020-113.png)
![第 20 页截图](images/img-020-114.png)

### 第 21 页
![第 21 页截图](images/img-021-115.png)

### 第 22 页
![第 22 页截图](images/img-022-116.png)

### 第 23 页
![第 23 页截图](images/img-023-118.png)
![第 23 页截图](images/img-023-119.png)
![第 23 页截图](images/img-023-120.png)
![第 23 页截图](images/img-023-121.png)

### 第 24 页
![第 24 页截图](images/img-024-123.png)
![第 24 页截图](images/img-024-124.png)
![第 24 页截图](images/img-024-125.png)
![第 24 页截图](images/img-024-126.png)
![第 24 页截图](images/img-024-127.png)
![第 24 页截图](images/img-024-128.png)

### 第 25 页
![第 25 页截图](images/img-025-129.png)
![第 25 页截图](images/img-025-131.png)
![第 25 页截图](images/img-025-132.png)
![第 25 页截图](images/img-025-133.png)
![第 25 页截图](images/img-025-134.png)
![第 25 页截图](images/img-025-135.png)
![第 25 页截图](images/img-025-136.png)

### 第 26 页
![第 26 页截图](images/img-026-138.png)
![第 26 页截图](images/img-026-139.png)
![第 26 页截图](images/img-026-140.png)
![第 26 页截图](images/img-026-141.png)
![第 26 页截图](images/img-026-142.png)
![第 26 页截图](images/img-026-143.png)

### 第 27 页
![第 27 页截图](images/img-027-145.png)
![第 27 页截图](images/img-027-146.png)

### 第 28 页
![第 28 页截图](images/img-028-148.png)
![第 28 页截图](images/img-028-150.png)

### 第 29 页
![第 29 页截图](images/img-029-152.png)
![第 29 页截图](images/img-029-154.png)

### 第 30 页
![第 30 页截图](images/img-030-156.png)

### 第 31 页
![第 31 页截图](images/img-031-158.png)
![第 31 页截图](images/img-031-159.png)
![第 31 页截图](images/img-031-161.png)

### 第 33 页
![第 33 页截图](images/img-033-162.png)
![第 33 页截图](images/img-033-163.png)
![第 33 页截图](images/img-033-165.png)
![第 33 页截图](images/img-033-166.png)
![第 33 页截图](images/img-033-168.png)

### 第 34 页
![第 34 页截图](images/img-034-169.png)
![第 34 页截图](images/img-034-170.png)

### 第 35 页
![第 35 页截图](images/img-035-171.png)
![第 35 页截图](images/img-035-173.png)
![第 35 页截图](images/img-035-175.png)

### 第 36 页
![第 36 页截图](images/img-036-176.png)

### 第 37 页
![第 37 页截图](images/img-037-177.png)

### 第 38 页
![第 38 页截图](images/img-038-178.png)
![第 38 页截图](images/img-038-179.png)
![第 38 页截图](images/img-038-180.png)

### 第 40 页
![第 40 页截图](images/img-040-181.png)
![第 40 页截图](images/img-040-182.png)

### 第 41 页
![第 41 页截图](images/img-041-183.png)
![第 41 页截图](images/img-041-185.png)
![第 41 页截图](images/img-041-187.png)

### 第 42 页
![第 42 页截图](images/img-042-193.png)
![第 42 页截图](images/img-042-195.png)
![第 42 页截图](images/img-042-197.png)

### 第 44 页
![第 44 页截图](images/img-044-200.png)
![第 44 页截图](images/img-044-201.png)
![第 44 页截图](images/img-044-202.png)

### 第 46 页
![第 46 页截图](images/img-046-203.png)
![第 46 页截图](images/img-046-204.png)
![第 46 页截图](images/img-046-207.png)
![第 46 页截图](images/img-046-208.png)
![第 46 页截图](images/img-046-209.png)
![第 46 页截图](images/img-046-210.png)

### 第 47 页
![第 47 页截图](images/img-047-211.png)
![第 47 页截图](images/img-047-212.png)
![第 47 页截图](images/img-047-213.png)

### 第 48 页
![第 48 页截图](images/img-048-214.png)
![第 48 页截图](images/img-048-215.png)
![第 48 页截图](images/img-048-216.png)
![第 48 页截图](images/img-048-217.png)
![第 48 页截图](images/img-048-218.png)
![第 48 页截图](images/img-048-219.png)
![第 48 页截图](images/img-048-220.png)

### 第 49 页
![第 49 页截图](images/img-049-221.png)
![第 49 页截图](images/img-049-222.png)
![第 49 页截图](images/img-049-223.png)
![第 49 页截图](images/img-049-224.png)
![第 49 页截图](images/img-049-225.png)

### 第 50 页
![第 50 页截图](images/img-050-226.png)
![第 50 页截图](images/img-050-227.png)
![第 50 页截图](images/img-050-228.png)

### 第 51 页
![第 51 页截图](images/img-051-229.png)
![第 51 页截图](images/img-051-230.png)
![第 51 页截图](images/img-051-231.png)
![第 51 页截图](images/img-051-232.png)
![第 51 页截图](images/img-051-233.png)
![第 51 页截图](images/img-051-234.png)
![第 51 页截图](images/img-051-235.png)
![第 51 页截图](images/img-051-236.png)
![第 51 页截图](images/img-051-237.png)
![第 51 页截图](images/img-051-238.png)
![第 51 页截图](images/img-051-239.png)

### 第 52 页
![第 52 页截图](images/img-052-240.png)
![第 52 页截图](images/img-052-244.png)
![第 52 页截图](images/img-052-245.png)
![第 52 页截图](images/img-052-246.png)
![第 52 页截图](images/img-052-247.png)
![第 52 页截图](images/img-052-248.png)

### 第 53 页
![第 53 页截图](images/img-053-249.png)
![第 53 页截图](images/img-053-250.png)
![第 53 页截图](images/img-053-251.png)
![第 53 页截图](images/img-053-252.png)
![第 53 页截图](images/img-053-253.png)
![第 53 页截图](images/img-053-254.png)
![第 53 页截图](images/img-053-255.png)
![第 53 页截图](images/img-053-256.png)
![第 53 页截图](images/img-053-257.png)
![第 53 页截图](images/img-053-258.png)
![第 53 页截图](images/img-053-259.png)

### 第 54 页
![第 54 页截图](images/img-054-260.png)
![第 54 页截图](images/img-054-262.png)
![第 54 页截图](images/img-054-263.png)
![第 54 页截图](images/img-054-264.png)

### 第 55 页
![第 55 页截图](images/img-055-265.png)
![第 55 页截图](images/img-055-267.png)
![第 55 页截图](images/img-055-268.png)
![第 55 页截图](images/img-055-269.png)
![第 55 页截图](images/img-055-270.png)
![第 55 页截图](images/img-055-271.png)
![第 55 页截图](images/img-055-272.png)

### 第 56 页
![第 56 页截图](images/img-056-274.png)
![第 56 页截图](images/img-056-275.png)
![第 56 页截图](images/img-056-276.png)
![第 56 页截图](images/img-056-277.png)

### 第 57 页
![第 57 页截图](images/img-057-278.png)
![第 57 页截图](images/img-057-279.png)
![第 57 页截图](images/img-057-280.png)
![第 57 页截图](images/img-057-281.png)

### 第 58 页
![第 58 页截图](images/img-058-283.png)
![第 58 页截图](images/img-058-284.png)

### 第 59 页
![第 59 页截图](images/img-059-285.png)
![第 59 页截图](images/img-059-286.png)
![第 59 页截图](images/img-059-287.png)

### 第 60 页
![第 60 页截图](images/img-060-288.png)
![第 60 页截图](images/img-060-289.png)
![第 60 页截图](images/img-060-290.png)
![第 60 页截图](images/img-060-291.png)

### 第 61 页
![第 61 页截图](images/img-061-292.png)

### 第 62 页
![第 62 页截图](images/img-062-293.png)
![第 62 页截图](images/img-062-294.png)
![第 62 页截图](images/img-062-295.png)
![第 62 页截图](images/img-062-296.png)
![第 62 页截图](images/img-062-297.png)

### 第 63 页
![第 63 页截图](images/img-063-298.png)
![第 63 页截图](images/img-063-299.png)
![第 63 页截图](images/img-063-300.png)
![第 63 页截图](images/img-063-301.png)
![第 63 页截图](images/img-063-302.png)
![第 63 页截图](images/img-063-303.png)
![第 63 页截图](images/img-063-304.png)
![第 63 页截图](images/img-063-305.png)

### 第 64 页
![第 64 页截图](images/img-064-306.png)
![第 64 页截图](images/img-064-307.png)
![第 64 页截图](images/img-064-308.png)
![第 64 页截图](images/img-064-309.png)
![第 64 页截图](images/img-064-310.png)
![第 64 页截图](images/img-064-311.png)

### 第 65 页
![第 65 页截图](images/img-065-312.png)
![第 65 页截图](images/img-065-313.png)
![第 65 页截图](images/img-065-314.png)

### 第 66 页
![第 66 页截图](images/img-066-315.png)
![第 66 页截图](images/img-066-316.png)
![第 66 页截图](images/img-066-317.png)

### 第 67 页
![第 67 页截图](images/img-067-318.png)
![第 67 页截图](images/img-067-319.png)

### 第 68 页
![第 68 页截图](images/img-068-320.png)
![第 68 页截图](images/img-068-321.png)

### 第 69 页
![第 69 页截图](images/img-069-322.png)
![第 69 页截图](images/img-069-323.png)
![第 69 页截图](images/img-069-324.png)

### 第 70 页
![第 70 页截图](images/img-070-325.png)
![第 70 页截图](images/img-070-326.png)

### 第 71 页
![第 71 页截图](images/img-071-327.png)
![第 71 页截图](images/img-071-328.png)
![第 71 页截图](images/img-071-329.png)
![第 71 页截图](images/img-071-330.png)
![第 71 页截图](images/img-071-331.png)
![第 71 页截图](images/img-071-332.png)

### 第 72 页
![第 72 页截图](images/img-072-333.png)
![第 72 页截图](images/img-072-334.png)
![第 72 页截图](images/img-072-335.png)

### 第 73 页
![第 73 页截图](images/img-073-336.png)
![第 73 页截图](images/img-073-337.png)
![第 73 页截图](images/img-073-338.png)
![第 73 页截图](images/img-073-339.png)

### 第 74 页
![第 74 页截图](images/img-074-341.png)

### 第 75 页
![第 75 页截图](images/img-075-342.png)
![第 75 页截图](images/img-075-343.png)
![第 75 页截图](images/img-075-344.png)
![第 75 页截图](images/img-075-345.png)
![第 75 页截图](images/img-075-346.png)
![第 75 页截图](images/img-075-347.png)
![第 75 页截图](images/img-075-348.png)

### 第 76 页
![第 76 页截图](images/img-076-349.png)
![第 76 页截图](images/img-076-350.png)
![第 76 页截图](images/img-076-351.png)
![第 76 页截图](images/img-076-356.png)
![第 76 页截图](images/img-076-357.png)

### 第 77 页
![第 77 页截图](images/img-077-358.png)
![第 77 页截图](images/img-077-359.png)
![第 77 页截图](images/img-077-360.png)
![第 77 页截图](images/img-077-362.png)
![第 77 页截图](images/img-077-364.png)

### 第 78 页
![第 78 页截图](images/img-078-365.png)
![第 78 页截图](images/img-078-367.png)
![第 78 页截图](images/img-078-369.png)
![第 78 页截图](images/img-078-370.png)

### 第 79 页
![第 79 页截图](images/img-079-371.png)
![第 79 页截图](images/img-079-372.png)
![第 79 页截图](images/img-079-373.png)
![第 79 页截图](images/img-079-374.png)

### 第 80 页
![第 80 页截图](images/img-080-375.png)
![第 80 页截图](images/img-080-376.png)

### 第 81 页
![第 81 页截图](images/img-081-377.png)
![第 81 页截图](images/img-081-378.png)
![第 81 页截图](images/img-081-379.png)

### 第 83 页
![第 83 页截图](images/img-083-380.png)

### 第 84 页
![第 84 页截图](images/img-084-381.png)
![第 84 页截图](images/img-084-383.png)
![第 84 页截图](images/img-084-384.png)

### 第 85 页
![第 85 页截图](images/img-085-386.png)
![第 85 页截图](images/img-085-388.png)

### 第 86 页
![第 86 页截图](images/img-086-390.png)
![第 86 页截图](images/img-086-392.png)
![第 86 页截图](images/img-086-393.png)
![第 86 页截图](images/img-086-394.png)
![第 86 页截图](images/img-086-395.png)
![第 86 页截图](images/img-086-396.png)
![第 86 页截图](images/img-086-397.png)

### 第 87 页
![第 87 页截图](images/img-087-398.png)
![第 87 页截图](images/img-087-399.png)
![第 87 页截图](images/img-087-400.png)
![第 87 页截图](images/img-087-401.png)
![第 87 页截图](images/img-087-402.png)
![第 87 页截图](images/img-087-403.png)

### 第 88 页
![第 88 页截图](images/img-088-404.png)
![第 88 页截图](images/img-088-405.png)
![第 88 页截图](images/img-088-407.png)

### 第 89 页
![第 89 页截图](images/img-089-408.png)
![第 89 页截图](images/img-089-410.png)
![第 89 页截图](images/img-089-411.png)
![第 89 页截图](images/img-089-412.png)
![第 89 页截图](images/img-089-413.png)

### 第 90 页
![第 90 页截图](images/img-090-414.png)
![第 90 页截图](images/img-090-415.png)
![第 90 页截图](images/img-090-416.png)
![第 90 页截图](images/img-090-417.png)

### 第 91 页
![第 91 页截图](images/img-091-418.png)
![第 91 页截图](images/img-091-419.png)
![第 91 页截图](images/img-091-420.png)
![第 91 页截图](images/img-091-421.png)
![第 91 页截图](images/img-091-422.png)

### 第 92 页
![第 92 页截图](images/img-092-423.png)
![第 92 页截图](images/img-092-424.png)
![第 92 页截图](images/img-092-425.png)

### 第 93 页
![第 93 页截图](images/img-093-426.png)
![第 93 页截图](images/img-093-428.png)
![第 93 页截图](images/img-093-430.png)

### 第 94 页
![第 94 页截图](images/img-094-431.png)
![第 94 页截图](images/img-094-433.png)
![第 94 页截图](images/img-094-434.png)
![第 94 页截图](images/img-094-435.png)
![第 94 页截图](images/img-094-436.png)

### 第 95 页
![第 95 页截图](images/img-095-437.png)
![第 95 页截图](images/img-095-438.png)
![第 95 页截图](images/img-095-439.png)

### 第 96 页
![第 96 页截图](images/img-096-441.png)
![第 96 页截图](images/img-096-442.png)
![第 96 页截图](images/img-096-443.png)
![第 96 页截图](images/img-096-444.png)
![第 96 页截图](images/img-096-445.png)

### 第 97 页
![第 97 页截图](images/img-097-446.png)
![第 97 页截图](images/img-097-448.png)
![第 97 页截图](images/img-097-449.png)
![第 97 页截图](images/img-097-450.png)
![第 97 页截图](images/img-097-451.png)

### 第 98 页
![第 98 页截图](images/img-098-452.png)
![第 98 页截图](images/img-098-453.png)
![第 98 页截图](images/img-098-454.png)
![第 98 页截图](images/img-098-455.png)
![第 98 页截图](images/img-098-456.png)
![第 98 页截图](images/img-098-457.png)

### 第 99 页
![第 99 页截图](images/img-099-458.png)
![第 99 页截图](images/img-099-459.png)
![第 99 页截图](images/img-099-460.png)
![第 99 页截图](images/img-099-461.png)
![第 99 页截图](images/img-099-462.png)
![第 99 页截图](images/img-099-463.png)
![第 99 页截图](images/img-099-464.png)
![第 99 页截图](images/img-099-465.png)

### 第 100 页
![第 100 页截图](images/img-100-466.png)
![第 100 页截图](images/img-100-467.png)
![第 100 页截图](images/img-100-468.png)
![第 100 页截图](images/img-100-469.png)
![第 100 页截图](images/img-100-470.png)

### 第 101 页
![第 101 页截图](images/img-101-471.png)
![第 101 页截图](images/img-101-472.png)
![第 101 页截图](images/img-101-474.png)
![第 101 页截图](images/img-101-475.png)
![第 101 页截图](images/img-101-476.png)
![第 101 页截图](images/img-101-477.png)

### 第 102 页
![第 102 页截图](images/img-102-478.png)
![第 102 页截图](images/img-102-479.png)
![第 102 页截图](images/img-102-480.png)
![第 102 页截图](images/img-102-482.png)

### 第 103 页
![第 103 页截图](images/img-103-483.png)
![第 103 页截图](images/img-103-484.png)
![第 103 页截图](images/img-103-485.png)
![第 103 页截图](images/img-103-486.png)
![第 103 页截图](images/img-103-487.png)
![第 103 页截图](images/img-103-488.png)

### 第 104 页
![第 104 页截图](images/img-104-489.png)
![第 104 页截图](images/img-104-490.png)
![第 104 页截图](images/img-104-491.png)
![第 104 页截图](images/img-104-492.png)
![第 104 页截图](images/img-104-493.png)

### 第 106 页
![第 106 页截图](images/img-106-494.png)
![第 106 页截图](images/img-106-495.png)
![第 106 页截图](images/img-106-496.png)
![第 106 页截图](images/img-106-497.png)
![第 106 页截图](images/img-106-498.png)
![第 106 页截图](images/img-106-499.png)
![第 106 页截图](images/img-106-500.png)

### 第 107 页
![第 107 页截图](images/img-107-501.png)
![第 107 页截图](images/img-107-502.png)
![第 107 页截图](images/img-107-503.png)
![第 107 页截图](images/img-107-504.png)
![第 107 页截图](images/img-107-507.png)
![第 107 页截图](images/img-107-508.png)
![第 107 页截图](images/img-107-509.png)
![第 107 页截图](images/img-107-510.png)

### 第 108 页
![第 108 页截图](images/img-108-511.png)
![第 108 页截图](images/img-108-512.png)
![第 108 页截图](images/img-108-513.png)
![第 108 页截图](images/img-108-514.png)
![第 108 页截图](images/img-108-515.png)
![第 108 页截图](images/img-108-516.png)
![第 108 页截图](images/img-108-517.png)

### 第 109 页
![第 109 页截图](images/img-109-518.png)
![第 109 页截图](images/img-109-519.png)
![第 109 页截图](images/img-109-520.png)
![第 109 页截图](images/img-109-521.png)

### 第 110 页
![第 110 页截图](images/img-110-522.png)
![第 110 页截图](images/img-110-523.png)

### 第 115 页
![第 115 页截图](images/img-115-524.png)

### 第 118 页
![第 118 页截图](images/img-118-526.png)
![第 118 页截图](images/img-118-527.png)

### 第 119 页
![第 119 页截图](images/img-119-528.png)
![第 119 页截图](images/img-119-529.png)
![第 119 页截图](images/img-119-530.png)
![第 119 页截图](images/img-119-531.png)

### 第 120 页
![第 120 页截图](images/img-120-532.png)
![第 120 页截图](images/img-120-533.png)

### 第 121 页
![第 121 页截图](images/img-121-534.png)
![第 121 页截图](images/img-121-535.png)

### 第 122 页
![第 122 页截图](images/img-122-536.png)
![第 122 页截图](images/img-122-537.png)
![第 122 页截图](images/img-122-538.png)

### 第 123 页
![第 123 页截图](images/img-123-539.png)
![第 123 页截图](images/img-123-540.png)

### 第 124 页
![第 124 页截图](images/img-124-541.png)
![第 124 页截图](images/img-124-542.png)
![第 124 页截图](images/img-124-543.png)
![第 124 页截图](images/img-124-544.png)
![第 124 页截图](images/img-124-545.png)
![第 124 页截图](images/img-124-546.png)
![第 124 页截图](images/img-124-547.png)
![第 124 页截图](images/img-124-549.png)

### 第 125 页
![第 125 页截图](images/img-125-551.png)
![第 125 页截图](images/img-125-553.png)
![第 125 页截图](images/img-125-554.png)
![第 125 页截图](images/img-125-555.png)
![第 125 页截图](images/img-125-556.png)
![第 125 页截图](images/img-125-557.png)
![第 125 页截图](images/img-125-558.png)
![第 125 页截图](images/img-125-559.png)
![第 125 页截图](images/img-125-561.png)
![第 125 页截图](images/img-125-562.png)

### 第 126 页
![第 126 页截图](images/img-126-563.png)
![第 126 页截图](images/img-126-565.png)
![第 126 页截图](images/img-126-566.png)
![第 126 页截图](images/img-126-567.png)
![第 126 页截图](images/img-126-568.png)

### 第 127 页
![第 127 页截图](images/img-127-569.png)
![第 127 页截图](images/img-127-570.png)
![第 127 页截图](images/img-127-571.png)

### 第 128 页
![第 128 页截图](images/img-128-572.png)
![第 128 页截图](images/img-128-573.png)
![第 128 页截图](images/img-128-574.png)
![第 128 页截图](images/img-128-575.png)
![第 128 页截图](images/img-128-576.png)
![第 128 页截图](images/img-128-577.png)
![第 128 页截图](images/img-128-578.png)
![第 128 页截图](images/img-128-579.png)

### 第 129 页
![第 129 页截图](images/img-129-580.png)
![第 129 页截图](images/img-129-581.png)
![第 129 页截图](images/img-129-582.png)
![第 129 页截图](images/img-129-583.png)

### 第 130 页
![第 130 页截图](images/img-130-584.png)

### 第 131 页
![第 131 页截图](images/img-131-585.png)
![第 131 页截图](images/img-131-587.png)

### 第 132 页
![第 132 页截图](images/img-132-588.png)

### 第 133 页
![第 133 页截图](images/img-133-589.png)
![第 133 页截图](images/img-133-590.png)
![第 133 页截图](images/img-133-591.png)
![第 133 页截图](images/img-133-593.png)
![第 133 页截图](images/img-133-594.png)

### 第 134 页
![第 134 页截图](images/img-134-601.png)
![第 134 页截图](images/img-134-605.png)
![第 134 页截图](images/img-134-607.png)
![第 134 页截图](images/img-134-608.png)

### 第 135 页
![第 135 页截图](images/img-135-610.png)
![第 135 页截图](images/img-135-615.png)
![第 135 页截图](images/img-135-621.png)

### 第 136 页
![第 136 页截图](images/img-136-622.png)
![第 136 页截图](images/img-136-624.png)

### 第 137 页
![第 137 页截图](images/img-137-625.png)
![第 137 页截图](images/img-137-626.png)
![第 137 页截图](images/img-137-627.png)
![第 137 页截图](images/img-137-628.png)
![第 137 页截图](images/img-137-629.png)
![第 137 页截图](images/img-137-630.png)
![第 137 页截图](images/img-137-631.png)
![第 137 页截图](images/img-137-632.png)
![第 137 页截图](images/img-137-633.png)

### 第 138 页
![第 138 页截图](images/img-138-634.png)
![第 138 页截图](images/img-138-635.png)
![第 138 页截图](images/img-138-636.png)
![第 138 页截图](images/img-138-637.png)
![第 138 页截图](images/img-138-638.png)
![第 138 页截图](images/img-138-639.png)
![第 138 页截图](images/img-138-640.png)

### 第 139 页
![第 139 页截图](images/img-139-641.png)
![第 139 页截图](images/img-139-642.png)
![第 139 页截图](images/img-139-643.png)
![第 139 页截图](images/img-139-644.png)
![第 139 页截图](images/img-139-645.png)
![第 139 页截图](images/img-139-646.png)

### 第 140 页
![第 140 页截图](images/img-140-647.png)
![第 140 页截图](images/img-140-648.png)
![第 140 页截图](images/img-140-649.png)
![第 140 页截图](images/img-140-651.png)
![第 140 页截图](images/img-140-652.png)

### 第 141 页
![第 141 页截图](images/img-141-653.png)
![第 141 页截图](images/img-141-654.png)
![第 141 页截图](images/img-141-658.png)
![第 141 页截图](images/img-141-659.png)
![第 141 页截图](images/img-141-660.png)
![第 141 页截图](images/img-141-661.png)
![第 141 页截图](images/img-141-662.png)
![第 141 页截图](images/img-141-663.png)

### 第 142 页
![第 142 页截图](images/img-142-664.png)
![第 142 页截图](images/img-142-665.png)
![第 142 页截图](images/img-142-667.png)
![第 142 页截图](images/img-142-668.png)
![第 142 页截图](images/img-142-669.png)
![第 142 页截图](images/img-142-670.png)
![第 142 页截图](images/img-142-671.png)
![第 142 页截图](images/img-142-672.png)
![第 142 页截图](images/img-142-673.png)

### 第 143 页
![第 143 页截图](images/img-143-674.png)
![第 143 页截图](images/img-143-675.png)
![第 143 页截图](images/img-143-676.png)
![第 143 页截图](images/img-143-677.png)
![第 143 页截图](images/img-143-678.png)

### 第 144 页
![第 144 页截图](images/img-144-679.png)
![第 144 页截图](images/img-144-680.png)
![第 144 页截图](images/img-144-681.png)

### 第 145 页
![第 145 页截图](images/img-145-682.png)

