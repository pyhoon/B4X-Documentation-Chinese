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

可快速回到最近编辑位置。

#### 3.1.2 快速搜索框

用于在 IDE 中快速查找。

### 3.2 工具栏

提供常用操作按钮（保存、运行、调试等）。

### 3.3 File（文件）菜单

新建、打开、保存、导出等。

### 3.4 Edit（编辑）菜单

撤销/重做、查找/替换、注释等。

### 3.5 Project（项目）菜单

编译、构建、添加模块等。

#### 3.5.1 添加新模块

可添加 Standard Class、Service、Code Module、B4XPage 等（按平台）。

##### 3.5.1.1 类模块

用于类与 CustomView。

#### 3.5.2 添加现有模块

可链接已有模块文件。

#### 3.5.3 B4J 构建独立包

用于打包 B4J 独立发布版本。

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

#### 3.6.7 SDK Manager（B4A）
#### 3.6.8 Jetifier / AndroidX（B4A）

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

- 状态按钮
- 断点窗口
- Watch（监视）窗口
- 对象窗口

#### 8.1.3 断点

可在关键代码行设置断点。

#### 8.1.4 使用日志

结合 `Log()` 与调试器定位问题。

#### 8.1.5 在调试器中修改代码

某些情况下可在调试流程中配合修改并重新运行（以 IDE 实际支持为准）。

#### 8.1.6 Debug (legacy) 模式（B4A）

旧版调试模式（兼容场景）。

### 8.2 调试 B4R

B4R 支持板载调试流程（按板卡和配置）。示例可参考 TrafficLight 项目。
