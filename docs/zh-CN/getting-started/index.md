---
title: "B4X 入门"
description: "B4X 入门（B4X 手册简体中文版）"
source_title: "B4X Getting Started"
source_edition: "2.5"
source_updated: "2024-10-05"
source_url: "https://www.b4x.com/guides/B4XGettingStarted.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X 入门

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-10-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00 · B4R 4.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Getting Started](https://www.b4x.com/guides/B4XGettingStarted.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

> 说明：本章为 Phase 3 初稿。《B4X 入门》篇幅最大（241 页），包含大量安装截图和逐步操作。本稿按原书结构整理了平台介绍、安装/配置、首个项目与各平台入门要点；后续可继续补充截图标注与逐步细节。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言。

B4X 套件支持的平台包括：ANDROID | IOS | WINDOWS | MAC | LINUX | ARDUINO | RASPBERRY PI | ESP8266 等。

![B4X 平台](images/img-001-000.png)

### 1.1 B4A（Android）

B4A 是 100% 免费的 Android 应用开发工具。它生成原生 Android 应用，无需额外运行时。B4A 包含可视化 GUI 设计器，支持多屏幕和多方向，并可通过 USB、B4A-Bridge 或模拟器进行开发调试。

### 1.2 B4i（Apple iOS）

B4i 用于开发原生 iOS 应用，理念与 B4A 一致，可复用大部分代码。开发需要 B4i（Windows 端 IDE）、Java SDK、Apple 开发者账号、测试设备、B4i-Bridge，以及 Mac 构建环境（本地 Mac Builder 或托管服务）。

### 1.3 B4J（Java / Windows / Mac / Linux / Raspberry PI）

B4J 是 100% 免费的桌面/服务器/IoT 开发工具，可创建 UI 应用、控制台程序和服务器方案。编译后的程序可运行在 Windows、Mac、Linux 和 ARM 板卡（如 Raspberry Pi）上。

### 1.4 B4R（Arduino / ESP8266）

B4R 是 100% 免费的原生 Arduino / ESP8266 / ESP32 程序开发工具，适合物联网场景。

### 1.5 B4XPages

B4XPages 是 B4A、B4i、B4J 的内部库，用于更简单地开发跨平台项目。它能简化程序流程（尤其 B4A）。注意：使用 B4XPages 时设备方向会被固定为竖屏或横屏之一（按项目设置）。

## 2 入门准备

### 2.1 安装各平台

#### 2.1.1 B4A
从 B4A 官网下载安装包并按向导安装。

#### 2.1.2 B4i
安装 B4i IDE，并准备 Mac Builder（本地或托管）。

#### 2.1.3 B4J
安装 B4J IDE 与所需 Java/JDK（按官方说明）。

### 2.2 附加库（Additional Libraries）设置

建议为附加库建立独立文件夹结构（如 `B4X_Additional_Libraries` 下按 B4A/B4i/B4J/B4R/B4X 分目录），避免 IDE 升级时覆盖。

### 2.3 配置路径（Configure Paths）

在 IDE 中通过 `Tools`（工具）> `Configure Paths`（配置路径）设置：

#### 2.3.1 B4J
配置 javac、附加库等路径。

#### 2.3.2 B4A
配置 Android SDK、javac、附加库等路径。

#### 2.3.3 B4i
配置构建工具相关路径。

### 2.4 选择 IDE 语言

在 IDE 选项中可选择界面语言。

### 2.5 连接真实设备

按平台选择 USB、Bridge 或网络调试方式。

## 3 我的第一个程序

本章通过 `MyFirstProgram` 演示基本流程：创建项目、设置包名/应用名、设计布局、编写代码、编译运行。

### 3.1 项目设置

- 创建新项目
- 选择保存位置
- 确认项目结构（Main 模块、Files、Layouts 等）

### 3.2 B4J 版本

#### 3.2.1 设置包名（Package Name）

在项目属性中设置包名。

#### 3.2.2 设置窗体尺寸

设置主窗体大小。

#### 3.2.3 创建布局

使用 Visual Designer 添加 Label、Button、TextField 等视图并设置属性。

#### 3.2.4 编写代码

```b4x
Sub Process_Globals
   Private fx As JFX
   Private MainForm As Form
   Private Button1 As B4XView
   Private Label1 As B4XView
   Private TextField1 As B4XView
End Sub

Sub AppStart (Form1 As Form, Args() As String)
   MainForm = Form1
   MainForm.RootPane.LoadLayout("Main")
   MainForm.Show
End Sub

Sub Button1_Click
   Label1.Text = TextField1.Text
End Sub
```

（代码按原书示例整理，控件名以实际布局为准。）

### 3.3 B4A 版本

#### 3.3.1 设置 ApplicationLabel
#### 3.3.2 设置包名
#### 3.3.3 创建布局

B4A 中在 Activity 上加载布局：

```b4x
Sub Activity_Create(FirstTime As Boolean)
   Activity.LoadLayout("Main")
End Sub

Sub Button1_Click
   Label1.Text = EditText1.Text
End Sub
```

### 3.4 B4i 版本

#### 3.4.1 设置 ApplicationLabel
#### 3.4.2 设置包名
#### 3.4.3 创建布局

```b4x
Private Sub Application_Start (Nav As NavigationController)
   NavControl = Nav
   Page1.Initialize("Page1")
   Page1.RootPanel.LoadLayout("Main")
   NavControl.ShowPage(Page1)
End Sub
```

## 4 SecondProgram

`SecondProgram` 在第一个程序基础上增加更多交互与布局练习。

### 4.1 B4A 版本
### 4.2 B4i 版本
### 4.3 B4J 版本

三个平台保持相似的界面与逻辑，体现 B4X 代码复用思路。

## 5 B4A 入门

### 5.1 安装 B4A 和 Android SDK

按官方安装文档安装 B4A 与 Android SDK（或所需工具链）。

### 5.2 配置 B4A 路径

在 `Tools > Configure Paths` 中设置 SDK/javac/附加库路径。

#### 5.2.1 配置附加库文件夹

### 5.3 选择语言

### 5.4 连接真实设备

#### 5.4.1 通过 USB 连接
启用开发者选项和 USB 调试。

#### 5.4.2 通过 B4A-Bridge 连接
安装并运行 B4A-Bridge，在 IDE 中连接设备（可无线）。

### 5.5 我的第一个 B4A 程序（MyFirstProgram.b4a）

步骤要点：
- 新建项目
- 设置 `ApplicationLabel` 与包名
- 用 Designer 创建布局
- 添加事件代码
- 编译部署到设备/模拟器

### 5.6 第二个 B4A 程序（SecondProgram.b4a）

在第一个程序基础上扩展控件与逻辑。

## 6 B4i 入门

### 6.1 安装 B4i

#### 6.1.1 安装 B4i
#### 6.1.2 安装 Mac Builder
#### 6.1.3 托管 Mac Builder 服务（可选）

### 6.2 配置路径

#### 6.2.1 配置附加库文件夹

### 6.3 创建证书与 Provisioning Profile

#### 6.3.1 UDID
#### 6.3.2 证书与配置文件

### 6.4 安装 B4i-Bridge 并调试第一个应用

### 6.5 安装 B4i 证书
### 6.6 构建/安装 B4i-Bridge

#### 6.6.1 加载 B4i-Bridge
#### 6.6.2 安装并运行 B4i-Bridge

### 6.7 我的第一个 B4i 程序（MyFirstProgram.b4i）
### 6.8 第二个 B4i 程序（SecondProgram.b4i）

## 7 B4J 入门

### 7.1 安装 B4J

#### 7.1.1 安装 B4J
#### 7.1.2 B4JPackager11

### 7.2 配置路径

#### 7.2.1 配置附加库文件夹

### 7.3 我的第一个 B4J 程序（MyFirstProgram.b4j）
### 7.4 第二个 B4J 程序（SecondProgram.b4j）

B4J 项目通常包含：

```b4x
Sub AppStart (Form1 As Form, Args() As String)
   MainForm = Form1
   MainForm.RootPane.LoadLayout("Main")
   MainForm.Show
End Sub
```

## 8 B4R 入门

### 8.1 安装 Arduino IDE
### 8.2 安装 B4R 并配置

在 B4R 中配置 Arduino/工具链路径，选择正确的开发板与串口。

### 8.3 连接开发板
### 8.4 选择开发板

### 8.5 Arduino UNO 开发板

#### 8.5.1 电源
#### 8.5.2 引脚
#### 8.5.3 输入模式
#### 8.5.4 基本 Pin 函数

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private led As Pin
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   led.Initialize(13, led.MODE_OUTPUT)
   led.DigitalWrite(True)
End Sub
```

### 8.6 第一个示例程序

#### 8.6.1 Button.b4r
#### 8.6.2 LedGreen.b4r
#### 8.6.3 LedGreenNoSwitchBounce.b4r
#### 8.6.4 TraficLight.b4r

这些示例演示数字输入输出、延时、防抖和简单时序控制。

---

## 后续校订建议

- 按原书逐节补充安装截图与界面标注。
- 为 MyFirstProgram / SecondProgram 补齐 B4A/B4i/B4J 的完整步骤与代码对照。
- 将 B4R 接线图与示例代码按原项目逐个补全。
- 对照 PDF 修正术语与 UI 文案首次出现的中英对照格式。
