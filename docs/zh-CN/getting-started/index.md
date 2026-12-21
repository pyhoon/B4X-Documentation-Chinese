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

![B4A](images/img-001-001.png) ![B4i](images/img-001-000.png) ![B4J](images/img-001-004.png) ![B4R](images/img-001-004.png)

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

回到 IDE 输入代码。B4XPages 项目中，`B4XMainPage` 的基础结构如下：

```b4x
Sub Class_Globals
   Private Root As B4XView
   Private xui As XUI
   Private btnAction As B4XView
   Private edtResult As B4XView
   Private lblComments As B4XView
   Private lblMathSign As B4XView
   Private lblNumber1 As B4XView
   Private lblNumber2 As B4XView
   Private Number1, Number2 As Int
End Sub

Private Sub B4XPage_Created (Root1 As B4XView)
   Root = Root1
   Root.LoadLayout("MainPage")
   B4XPages.SetTitle(Me, "Calc trainer")
   NewProblem
End Sub
```

生成新题目：

```b4x
Private Sub NewProblem
   Number1 = Rnd(1, 10) ' 生成 1 到 9 的随机数
   Number2 = Rnd(1, 10)
   lblNumber1.Text = Number1
   lblNumber2.Text = Number2
   lblComments.Text = "Enter the result" & CRLF & "and click on OK"
   edtResult.Text = ""
End Sub
```

按钮点击事件（根据按钮文本判断状态）：

```b4x
Private Sub btnAction_Click
   If btnAction.Text = "O K" Then
      If edtResult.Text = "" Then
         lblComments.Text = "No result entered" & CRLF & "Enter a result" & CRLF & "and click on OK"
      Else
         CheckResult
      End If
   Else
      NewProblem
      btnAction.Text = "O K"
   End If
End Sub
```

检查结果（示例逻辑）：

```b4x
Private Sub CheckResult
   If edtResult.Text = (Number1 + Number2) Then
      lblComments.Text = "GOOD RESULT" & CRLF & "Click on NEW" & CRLF & "for a new problem"
      btnAction.Text = "NEW"
   Else
      lblComments.Text = "WRONG RESULT" & CRLF & "Enter a new result" & CRLF & "and click on OK"
   End If
End Sub
```

> 说明：控件名称需与布局中的名称一致；原书还包含完整的逐步截图（见本页附录截图）。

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

B4J 版本的 SecondProgram 与 B4A/B4i 保持相似的逻辑，演示代码复用的思想。

#### 4.3.1 项目设置

- 创建新的 B4J 项目，保留默认结构。
- 确保 `B4JMain` 模块已生成。

#### 4.3.2 设置窗体尺寸

在设计器中设置主窗体的宽度和高度（如 `800dip` × `600dip`）。

#### 4.3.3 创建布局

使用 Visual Designer 添加控件：

- `Label1`：显示 “Enter the result:”
- `EditText1`：用户输入结果的文本框
- `Button1`：按钮，标签设为 “Check”
- `Label2`：显示计算结果（GOOD RESULT / WRONG RESULT）

#### 4.3.4 编写代码

返回代码编辑区，输入以下模块代码：

```b4x
Sub Process_Globals
   Private EditText1 As EditText
   Private Button1 As Button
   Private Label1 As Label
   Private Label2 As Label
   Private Number1 As Int
   Private Number2 As Int
End Sub

Sub Activity_Create (FirstTime As Boolean)
   Activity.LoadLayout("Main")
   Number1 = Rnd(1, 9) ' 生成 1 到 9 的随机数
   Number2 = Rnd(1, 9)
   Label1.Text = "Enter the result:"
   Label2.Text = ""
End Sub

Private Sub Button1_Click
   If EditText1.Text = (Number1 + Number2) Then
      Label2.Text = "GOOD RESULT"
   Else
      Label2.Text = "WRONG RESULT"
   End If
End Sub
```

> 说明：控件名称需与布局文件（`Main`）中的名称一致。完整的逐步截图请参考本页附录截图。

## 5 B4A 入门

### 5.1 安装 B4A 和 Android SDK

按官方安装文档安装 B4A 与 Android SDK（或所需工具链）。

### 5.2 配置 B4A 路径

在 `Tools > Configure Paths` 中设置 `javac.exe`、`android.jar`（SDK 平台）及附加库路径。

#### 5.2.1 配置附加库文件夹

建议为 B4A/B4i/B4J/B4R/B4X 分别创建附加库目录，并让 IDE 指向该目录（避免 IDE 升级覆盖）。

### 5.3 选择语言

在 `Tools > IDE Options > Language`（工具 > IDE 选项 > 语言）中选择界面语言。

### 5.4 连接真实设备

#### 5.4.1 通过 USB 连接

1. 在设备上启用开发者选项（Developer options）和 USB 调试（USB debugging）。
2. 安装/确认 Google USB 驱动（若不兼容需使用设备厂商驱动）。
3. 连接后 IDE 会识别设备。

注意：某些旧设备在开启 USB 调试时可能无法从 PC 访问 SD 卡。

#### 5.4.2 通过 B4A-Bridge 连接

当 ADB 调试不可用或不方便时，可使用 B4A-Bridge（通过局域网连接）。

##### 5.4.2.1 安装 B4A-Bridge
- 下载地址：`http://www.b4x.com/android/files/b4a_bridge.apk`（也可在 Play Store 搜索 `B4A Bridge`）
- 设备需允许“未知来源”（Unknown sources）安装
- 设备需要可写存储

##### 5.4.2.2 在设备上运行 B4A-Bridge
在设备上启动 B4A-Bridge，按界面提示进入连接状态。

##### 5.4.2.3 无线连接（IDE 端）
1. 在 IDE 菜单 `Tools`（工具）中选择 B4A Bridge 连接。
2. 输入设备上显示的 IP 地址（或从已有地址中选择）。
3. 连接成功后，设备与 IDE 左下角都会显示已连接状态。

B4A-Bridge 作为服务运行，可从通知栏再次打开；按 Stop 可停止。

### 5.5 我的第一个 B4A 程序（MyFirstProgram.b4a）

步骤要点：
- 新建 B4XPages 项目（B4A）
- 设置 `ApplicationLabel`（应用名称）与包名（Package name）
- 在 Designer 中创建布局（Label/Button/EditText 等）
- 在 `B4XMainPage` 中加载布局并编写事件代码
- 通过 USB 或 B4A-Bridge 编译部署到设备/模拟器

B4A/B4XPages 代码模式（与 3.2 的逻辑相同，控件类型按 B4A 布局）：

```b4x
Private Sub B4XPage_Created (Root1 As B4XView)
    Root = Root1
    Root.LoadLayout("MainPage")
    B4XPages.SetTitle(Me, "Calc trainer")
    NewProblem
End Sub
```

### 5.6 第二个 B4A 程序（SecondProgram.b4a）

在第一个程序基础上扩展控件与逻辑。

## 6 B4i 入门

### 6.1 安装 B4i

#### 6.1.1 安装 B4i
安装 B4i IDE（Windows）并准备 Apple 开发者账号（$99/年）。

#### 6.1.2 安装 Mac Builder

iOS 编译需要 Mac。两种方式：
- **本地 Mac**：局域网连接本地 Mac Builder。
- **托管 Builder 服务**：无需本地 Mac（但上传 App Store 最终仍需 Mac 或 MacInCloud 等服务）。

本地 Mac Builder 安装要点（原文）：
1. 安装 Java JDK 8/11。
2. 安装 Xcode。
3. 下载并解压 B4i-Builder。
4. 在终端进入 B4i-Builder 目录并运行：`java -jar B4iBuildServer.jar`
5. 在 IDE 中设置 `Tools > Build Server > Server Settings`。

默认端口：`51041`（http）/`51042`（https）。可用 `http://<server ip>:51041/test` 测试，`/kill` 停止。

#### 6.1.3 托管 Mac Builder 服务（可选）

若使用托管服务，在 IDE 中填入服务提供的用户 ID，并勾选 Hosted Builder Service。

### 6.2 配置路径

在 IDE 中配置 `javac.exe`、Keys 文件夹等路径（`Tools > Configure Paths`）。

#### 6.2.1 配置附加库文件夹

建议为 B4A/B4i/B4J/B4R/B4X 分别创建附加库目录，并在 IDE 中设置 Additional Libraries 路径。

### 6.3 创建证书与 Provisioning Profile

在 Windows 上完成（需 Apple 开发者账号）：

1. 在 IDE 中设置新的 keys 文件夹。
2. `Tools > Private Sign Key` 创建密钥（生成 CSR）。
3. 在 Apple 开发者网站创建并下载证书（上传 CSR）。
4. 创建 App ID（建议 wildcard）并添加设备 UDID。
5. 创建并下载 Provisioning Profile。

#### 6.3.1 UDID
可通过 iTunes 或在线服务获取设备 UDID。

#### 6.3.2 证书与配置文件
证书用于签名；Provisioning Profile 绑定证书与可安装设备列表。

### 6.4 安装 B4i-Bridge 并调试第一个应用

使用 B4i-Bridge 可在开发阶段将应用安装到设备进行调试（按原书步骤）。

### 6.5 安装 B4i 证书
按 Apple/原书流程安装所需证书。

### 6.6 构建/安装 B4i-Bridge

#### 6.6.1 加载 B4i-Bridge
在 B4i 中打开/构建 B4i-Bridge 项目。

#### 6.6.2 安装并运行 B4i-Bridge
将 B4i-Bridge 安装到 iOS 设备并运行，然后在 IDE 中连接。

### 6.7 我的第一个 B4i 程序（MyFirstProgram.b4i）

步骤要点：创建 B4XPages 项目、设置 ApplicationLabel/包名、在 Designer 设计布局、用 B4i-Bridge/构建服务编译部署。页面逻辑可复用 B4XMainPage 的 B4X 代码。

### 6.8 第二个 B4i 程序（SecondProgram.b4i）

在第一个程序基础上增加更多控件与交互，练习布局与事件处理。

## 7 B4J 入门

### 7.1 安装 B4J

#### 7.1.1 安装 B4J
下载并安装 B4J（免费，无需 B4i 那样的授权文件）。

#### 7.1.2 B4JPackager11

B4JPackager11 是非 UI 项目，用于打包 Java 11+ 应用。设置 `InputJar`（及必要路径）后运行。

要点（原文）：
- 支持 Windows 64 位（Java 11+ 不支持 Windows 32 位）
- 会在 `Objects` 下创建 `temp` 文件夹（若已存在会删除）
- 生成 `run.exe` / `run_debug.bat`
- 可生成 Inno Setup 安装脚本模板
- Java 11+ 不支持 runnable jar；远程调试时建议 PC 与远端 Java 版本一致（B4J-Bridge v1.40+）

### 7.2 配置路径

在 `Tools > Configure Paths` 中配置 `javac.exe` 等路径。

#### 7.2.1 配置附加库文件夹

建议为 B4A/B4i/B4J/B4R/B4X 分别创建附加库目录，并将 IDE 的 Additional Libraries 指向该目录。

### 7.3 我的第一个 B4J 程序（MyFirstProgram.b4j）

步骤要点：创建 B4XPages 项目、设置包名与窗体尺寸、在 Designer 设计布局、编写 `B4XPage_Created`/按钮事件代码并运行。

### 7.4 第二个 B4J 程序（SecondProgram.b4j）

在第一个程序基础上增加更多控件与交互，练习布局与事件处理。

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

B4R 需要 Arduino IDE（原文要求 2.2.1+，以官方最新说明为准）。

### 8.2 安装 B4R 并配置

- 打开 B4R。
- 在 `Tools`（工具）菜单中选择 `Configure Paths`（配置路径）。
- 选择 `arduino.exe` 路径。
- 设置 Additional Libraries（附加库）目录（建议与 B4A/B4i/B4J/B4X 使用统一的附加库根目录结构）。

### 8.3 连接开发板

用 USB 连接开发板后，系统会加载驱动并分配串口（COM 端口）。

### 8.4 选择开发板

在 B4R 中使用 Board Selector（开发板选择器）选择正确的板卡、串口（Serial Port）和波特率（Baud Rate）。

- **板卡型号**：选择与实际硬件相符的型号（如 Arduino UNO、Arduino Mega、ESP8266, 等）。
- **串口**：
  - Windows：查看 `设备管理器` > `端口` (COMxx)。
  - macOS/Linux：使用 `ls /dev/tty.*` 查找设备路径（通常是 `/dev/tty.usbmodem*` 或 `/dev/ttyUSB*`）。
  - 若只连接了一块板，通常会自动识别并列出可选项。
- **波特率**：常用值为 `57600` 或 `115200`，取决于开发板类型和固件设置。
- **连接确认**：选择无误后，点击 `OK`。B4R IDE 会尝试连接并显示连接状态；若失败，请检查驱动、USB 线和电源。

### 8.5 Arduino UNO 开发板

#### 8.5.1 电源
可通过 USB 或外部电源供电（按板卡规格）。

#### 8.5.2 引脚
包括数字 I/O、模拟输入、电源（5V/3.3V/GND）等引脚。

#### 8.5.3 输入模式
常用：`INPUT`、`INPUT_PULLUP`。

#### 8.5.4 基本 Pin 函数

##### Initialize

```b4x
' 数字引脚
Private pinTest1 As Pin
pinTest1.Initialize(3, pinTest1.MODE_INPUT)

' 输入上拉
Private pinTest2 As Pin
pinTest2.Initialize(3, pinTest2.MODE_INPUT_PULLUP)

' 输出
Private pinTest3 As Pin
pinTest3.Initialize(3, pinTest3.MODE_OUTPUT)

' 模拟引脚
Private pinTest4 As Pin
pinTest4.Initialize(pinTest4.A4, pinTest4.MODE_INPUT)
```

模式：`MODE_INPUT` / `MODE_INPUT_PULLUP` / `MODE_OUTPUT`。UNO 上 `A0..A5` 也可对应 14..19。

### 8.6 第一个示例程序

#### 8.6.1 Button.b4r
#### 8.6.2 LedGreen.b4r
#### 8.6.3 LedGreenNoSwitchBounce.b4r
#### 8.6.4 TraficLight.b4r

这些示例演示数字输入输出、延时、防抖和简单时序控制。完整代码与接线说明见《B4R 示例项目》手册。

---

## 后续校订建议

- 按原书逐节补充安装截图与界面标注。
- 为 MyFirstProgram / SecondProgram 补齐 B4A/B4i/B4J 的完整步骤与代码对照。
- 将 B4R 接线图与示例代码按原项目逐个补全。
- 对照 PDF 修正术语与 UI 文案首次出现的中英对照格式。



## 详细章节目录（按原书）

以下为原书主要小节（用于对照与后续补全）：

- 1.1 B4A Android
- 1.2 B4i Apple iOS
- 1.3 B4J Java / Windows / Mac / Linux / Raspberry PI
- 1.4 B4R Arduino / ESP8266
- 1.5 B4XPages
- 2.1 Installation of the platforms（B4A/B4i/B4J）
- 2.2 Setup for Additional Libraries
- 2.3 Configure paths（B4J/B4A/B4i）
- 2.4 Select the IDE language
- 2.5 Connect to a real device
- 3.1 Project setup
- 3.2 My first program - B4J version（Package Name / Form size / Layout / Write the code）
- 3.3 My first program - B4A version（ApplicationLabel / Package name / Layout）
- 3.4 My first program - B4i version（ApplicationLabel / Package name / Layout）
- 4 SecondProgram（B4A/B4i/B4J）
- 5 Getting started B4A（安装 SDK、路径、语言、USB/B4A-Bridge、MyFirstProgram、SecondProgram）
- 6 Getting started B4i（安装、Mac Builder、证书/Provisioning、B4i-Bridge、MyFirstProgram、SecondProgram）
- 7 Getting started B4J（安装、B4JPackager11、路径、MyFirstProgram、SecondProgram）
- 8 Getting started B4R（Arduino IDE、配置、连板、选板、UNO 引脚/基础函数、Button/LedGreen/LedGreenNoSwitchBounce/TraficLight 等示例）

> 后续补全建议：优先补 3.x/5.x/6.x/7.x 的逐步截图与代码说明（对应本页附录截图），再补 8.x B4R 示例接线与代码细节。
## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)
![第 1 页截图](images/img-001-004.png)

### 第 6 页
![第 6 页截图](images/img-006-006.png)

### 第 7 页
![第 7 页截图](images/img-007-007.png)

### 第 8 页
![第 8 页截图](images/img-008-008.png)
![第 8 页截图](images/img-008-009.png)

### 第 10 页
![第 10 页截图](images/img-010-010.png)

### 第 11 页
![第 11 页截图](images/img-011-011.png)
![第 11 页截图](images/img-011-012.png)
![第 11 页截图](images/img-011-013.png)

### 第 12 页
![第 12 页截图](images/img-012-015.png)
![第 12 页截图](images/img-012-017.png)

### 第 13 页
![第 13 页截图](images/img-013-019.png)

### 第 14 页
![第 14 页截图](images/img-014-020.png)
![第 14 页截图](images/img-014-022.png)
![第 14 页截图](images/img-014-023.png)

### 第 15 页
![第 15 页截图](images/img-015-024.png)
![第 15 页截图](images/img-015-025.png)
![第 15 页截图](images/img-015-027.png)
![第 15 页截图](images/img-015-028.png)
![第 15 页截图](images/img-015-029.png)

### 第 16 页
![第 16 页截图](images/img-016-030.png)
![第 16 页截图](images/img-016-032.png)
![第 16 页截图](images/img-016-033.png)
![第 16 页截图](images/img-016-034.png)
![第 16 页截图](images/img-016-037.png)

### 第 17 页
![第 17 页截图](images/img-017-039.png)
![第 17 页截图](images/img-017-041.png)

### 第 18 页
![第 18 页截图](images/img-018-043.png)
![第 18 页截图](images/img-018-044.png)
![第 18 页截图](images/img-018-045.png)
![第 18 页截图](images/img-018-046.png)
![第 18 页截图](images/img-018-049.png)

### 第 19 页
![第 19 页截图](images/img-019-050.png)
![第 19 页截图](images/img-019-051.png)
![第 19 页截图](images/img-019-052.png)
![第 19 页截图](images/img-019-053.png)
![第 19 页截图](images/img-019-054.png)

### 第 20 页
![第 20 页截图](images/img-020-055.png)
![第 20 页截图](images/img-020-057.png)
![第 20 页截图](images/img-020-058.png)

### 第 21 页
![第 21 页截图](images/img-021-060.png)
![第 21 页截图](images/img-021-061.png)
![第 21 页截图](images/img-021-062.png)
![第 21 页截图](images/img-021-063.png)
![第 21 页截图](images/img-021-064.png)
![第 21 页截图](images/img-021-065.png)
![第 21 页截图](images/img-021-066.png)
![第 21 页截图](images/img-021-067.png)

### 第 22 页
![第 22 页截图](images/img-022-068.png)
![第 22 页截图](images/img-022-069.png)
![第 22 页截图](images/img-022-070.png)
![第 22 页截图](images/img-022-071.png)
![第 22 页截图](images/img-022-072.png)
![第 22 页截图](images/img-022-073.png)
![第 22 页截图](images/img-022-074.png)
![第 22 页截图](images/img-022-075.png)
![第 22 页截图](images/img-022-076.png)
![第 22 页截图](images/img-022-077.png)

### 第 23 页
![第 23 页截图](images/img-023-078.png)
![第 23 页截图](images/img-023-079.png)
![第 23 页截图](images/img-023-080.png)
![第 23 页截图](images/img-023-081.png)
![第 23 页截图](images/img-023-082.png)
![第 23 页截图](images/img-023-084.png)

### 第 24 页
![第 24 页截图](images/img-024-085.png)
![第 24 页截图](images/img-024-086.png)
![第 24 页截图](images/img-024-087.png)
![第 24 页截图](images/img-024-088.png)

### 第 25 页
![第 25 页截图](images/img-025-089.png)
![第 25 页截图](images/img-025-090.png)
![第 25 页截图](images/img-025-091.png)
![第 25 页截图](images/img-025-093.png)

### 第 26 页
![第 26 页截图](images/img-026-094.png)
![第 26 页截图](images/img-026-095.png)
![第 26 页截图](images/img-026-096.png)
![第 26 页截图](images/img-026-097.png)
![第 26 页截图](images/img-026-099.png)
![第 26 页截图](images/img-026-100.png)
![第 26 页截图](images/img-026-101.png)

### 第 27 页
![第 27 页截图](images/img-027-102.png)
![第 27 页截图](images/img-027-103.png)
![第 27 页截图](images/img-027-104.png)
![第 27 页截图](images/img-027-106.png)
![第 27 页截图](images/img-027-107.png)
![第 27 页截图](images/img-027-108.png)
![第 27 页截图](images/img-027-109.png)
![第 27 页截图](images/img-027-110.png)

### 第 28 页
![第 28 页截图](images/img-028-111.png)
![第 28 页截图](images/img-028-112.png)
![第 28 页截图](images/img-028-114.png)
![第 28 页截图](images/img-028-115.png)

### 第 29 页
![第 29 页截图](images/img-029-116.png)
![第 29 页截图](images/img-029-117.png)
![第 29 页截图](images/img-029-119.png)
![第 29 页截图](images/img-029-120.png)
![第 29 页截图](images/img-029-121.png)
![第 29 页截图](images/img-029-122.png)

### 第 30 页
![第 30 页截图](images/img-030-124.png)
![第 30 页截图](images/img-030-125.png)
![第 30 页截图](images/img-030-126.png)

### 第 31 页
![第 31 页截图](images/img-031-127.png)
![第 31 页截图](images/img-031-128.png)
![第 31 页截图](images/img-031-130.png)

### 第 32 页
![第 32 页截图](images/img-032-131.png)
![第 32 页截图](images/img-032-132.png)
![第 32 页截图](images/img-032-133.png)
![第 32 页截图](images/img-032-134.png)
![第 32 页截图](images/img-032-135.png)
![第 32 页截图](images/img-032-136.png)
![第 32 页截图](images/img-032-137.png)
![第 32 页截图](images/img-032-138.png)
![第 32 页截图](images/img-032-139.png)

### 第 36 页
![第 36 页截图](images/img-036-141.png)
![第 36 页截图](images/img-036-142.png)
![第 36 页截图](images/img-036-143.png)
![第 36 页截图](images/img-036-144.png)

### 第 37 页
![第 37 页截图](images/img-037-146.png)
![第 37 页截图](images/img-037-147.png)
![第 37 页截图](images/img-037-148.png)
![第 37 页截图](images/img-037-149.png)

### 第 38 页
![第 38 页截图](images/img-038-153.png)
![第 38 页截图](images/img-038-154.png)
![第 38 页截图](images/img-038-156.png)

### 第 39 页
![第 39 页截图](images/img-039-158.png)
![第 39 页截图](images/img-039-159.png)
![第 39 页截图](images/img-039-160.png)
![第 39 页截图](images/img-039-161.png)

### 第 40 页
![第 40 页截图](images/img-040-162.png)
![第 40 页截图](images/img-040-163.png)
![第 40 页截图](images/img-040-164.png)

### 第 41 页
![第 41 页截图](images/img-041-168.png)
![第 41 页截图](images/img-041-169.png)
![第 41 页截图](images/img-041-170.png)

### 第 42 页
![第 42 页截图](images/img-042-171.png)
![第 42 页截图](images/img-042-172.png)
![第 42 页截图](images/img-042-173.png)

### 第 43 页
![第 43 页截图](images/img-043-174.png)
![第 43 页截图](images/img-043-175.png)
![第 43 页截图](images/img-043-176.png)

### 第 44 页
![第 44 页截图](images/img-044-178.png)
![第 44 页截图](images/img-044-179.png)

### 第 45 页
![第 45 页截图](images/img-045-180.png)
![第 45 页截图](images/img-045-181.png)
![第 45 页截图](images/img-045-182.png)
![第 45 页截图](images/img-045-183.png)
![第 45 页截图](images/img-045-184.png)
![第 45 页截图](images/img-045-185.png)

### 第 46 页
![第 46 页截图](images/img-046-186.png)
![第 46 页截图](images/img-046-187.png)
![第 46 页截图](images/img-046-188.png)

### 第 47 页
![第 47 页截图](images/img-047-189.png)
![第 47 页截图](images/img-047-190.png)
![第 47 页截图](images/img-047-191.png)
![第 47 页截图](images/img-047-192.png)

### 第 48 页
![第 48 页截图](images/img-048-193.png)
![第 48 页截图](images/img-048-194.png)
![第 48 页截图](images/img-048-195.png)

### 第 49 页
![第 49 页截图](images/img-049-199.png)
![第 49 页截图](images/img-049-200.png)
![第 49 页截图](images/img-049-201.png)

### 第 50 页
![第 50 页截图](images/img-050-202.png)
![第 50 页截图](images/img-050-203.png)
![第 50 页截图](images/img-050-204.png)

### 第 51 页
![第 51 页截图](images/img-051-205.png)
![第 51 页截图](images/img-051-206.png)
![第 51 页截图](images/img-051-207.png)
![第 51 页截图](images/img-051-209.png)

### 第 52 页
![第 52 页截图](images/img-052-210.png)

### 第 53 页
![第 53 页截图](images/img-053-211.png)
![第 53 页截图](images/img-053-212.png)
![第 53 页截图](images/img-053-213.png)
![第 53 页截图](images/img-053-214.png)
![第 53 页截图](images/img-053-216.png)

### 第 54 页
![第 54 页截图](images/img-054-217.png)
![第 54 页截图](images/img-054-218.png)
![第 54 页截图](images/img-054-219.png)
![第 54 页截图](images/img-054-221.png)

### 第 55 页
![第 55 页截图](images/img-055-223.png)
![第 55 页截图](images/img-055-224.png)
![第 55 页截图](images/img-055-225.png)

### 第 56 页
![第 56 页截图](images/img-056-226.png)
![第 56 页截图](images/img-056-227.png)
![第 56 页截图](images/img-056-228.png)
![第 56 页截图](images/img-056-229.png)
![第 56 页截图](images/img-056-230.png)
![第 56 页截图](images/img-056-231.png)
![第 56 页截图](images/img-056-232.png)

### 第 57 页
![第 57 页截图](images/img-057-234.png)
![第 57 页截图](images/img-057-235.png)
![第 57 页截图](images/img-057-236.png)
![第 57 页截图](images/img-057-237.png)
![第 57 页截图](images/img-057-238.png)
![第 57 页截图](images/img-057-239.png)
![第 57 页截图](images/img-057-240.png)
![第 57 页截图](images/img-057-241.png)
![第 57 页截图](images/img-057-242.png)
![第 57 页截图](images/img-057-243.png)

### 第 58 页
![第 58 页截图](images/img-058-245.png)
![第 58 页截图](images/img-058-246.png)
![第 58 页截图](images/img-058-247.png)

### 第 59 页
![第 59 页截图](images/img-059-248.png)
![第 59 页截图](images/img-059-249.png)
![第 59 页截图](images/img-059-250.png)

### 第 60 页
![第 60 页截图](images/img-060-252.png)
![第 60 页截图](images/img-060-253.png)
![第 60 页截图](images/img-060-254.png)
![第 60 页截图](images/img-060-255.png)
![第 60 页截图](images/img-060-256.png)

### 第 61 页
![第 61 页截图](images/img-061-258.png)
![第 61 页截图](images/img-061-259.png)
![第 61 页截图](images/img-061-260.png)
![第 61 页截图](images/img-061-261.png)
![第 61 页截图](images/img-061-262.png)
![第 61 页截图](images/img-061-263.png)

### 第 62 页
![第 62 页截图](images/img-062-264.png)
![第 62 页截图](images/img-062-265.png)
![第 62 页截图](images/img-062-266.png)
![第 62 页截图](images/img-062-267.png)
![第 62 页截图](images/img-062-268.png)
![第 62 页截图](images/img-062-269.png)

### 第 63 页
![第 63 页截图](images/img-063-270.png)
![第 63 页截图](images/img-063-271.png)
![第 63 页截图](images/img-063-272.png)
![第 63 页截图](images/img-063-273.png)
![第 63 页截图](images/img-063-274.png)
![第 63 页截图](images/img-063-275.png)
![第 63 页截图](images/img-063-276.png)
![第 63 页截图](images/img-063-277.png)

### 第 64 页
![第 64 页截图](images/img-064-278.png)
![第 64 页截图](images/img-064-280.png)
![第 64 页截图](images/img-064-282.png)

### 第 65 页
![第 65 页截图](images/img-065-283.png)

### 第 66 页
![第 66 页截图](images/img-066-284.png)
![第 66 页截图](images/img-066-285.png)

### 第 67 页
![第 67 页截图](images/img-067-286.png)
![第 67 页截图](images/img-067-287.png)
![第 67 页截图](images/img-067-288.png)
![第 67 页截图](images/img-067-289.png)
![第 67 页截图](images/img-067-290.png)
![第 67 页截图](images/img-067-291.png)

### 第 71 页
![第 71 页截图](images/img-071-293.png)
![第 71 页截图](images/img-071-294.png)
![第 71 页截图](images/img-071-295.png)

### 第 72 页
![第 72 页截图](images/img-072-296.png)
![第 72 页截图](images/img-072-297.png)
![第 72 页截图](images/img-072-298.png)
![第 72 页截图](images/img-072-299.png)
![第 72 页截图](images/img-072-300.png)
![第 72 页截图](images/img-072-301.png)
![第 72 页截图](images/img-072-302.png)

### 第 73 页
![第 73 页截图](images/img-073-304.png)
![第 73 页截图](images/img-073-305.png)
![第 73 页截图](images/img-073-306.png)
![第 73 页截图](images/img-073-307.png)
![第 73 页截图](images/img-073-308.png)
![第 73 页截图](images/img-073-309.png)

### 第 74 页
![第 74 页截图](images/img-074-310.png)
![第 74 页截图](images/img-074-311.png)
![第 74 页截图](images/img-074-312.png)
![第 74 页截图](images/img-074-313.png)
![第 74 页截图](images/img-074-314.png)
![第 74 页截图](images/img-074-315.png)

### 第 75 页
![第 75 页截图](images/img-075-316.png)
![第 75 页截图](images/img-075-317.png)
![第 75 页截图](images/img-075-318.png)

### 第 76 页
![第 76 页截图](images/img-076-319.png)
![第 76 页截图](images/img-076-320.png)
![第 76 页截图](images/img-076-321.png)
![第 76 页截图](images/img-076-322.png)
![第 76 页截图](images/img-076-323.png)
![第 76 页截图](images/img-076-324.png)

### 第 77 页
![第 77 页截图](images/img-077-326.png)
![第 77 页截图](images/img-077-327.png)
![第 77 页截图](images/img-077-328.png)
![第 77 页截图](images/img-077-329.png)
![第 77 页截图](images/img-077-330.png)
![第 77 页截图](images/img-077-331.png)

### 第 78 页
![第 78 页截图](images/img-078-332.png)
![第 78 页截图](images/img-078-333.png)
![第 78 页截图](images/img-078-334.png)
![第 78 页截图](images/img-078-335.png)
![第 78 页截图](images/img-078-336.png)
![第 78 页截图](images/img-078-337.png)

### 第 79 页
![第 79 页截图](images/img-079-338.png)
![第 79 页截图](images/img-079-339.png)
![第 79 页截图](images/img-079-341.png)
![第 79 页截图](images/img-079-343.png)

### 第 80 页
![第 80 页截图](images/img-080-344.png)
![第 80 页截图](images/img-080-345.png)
![第 80 页截图](images/img-080-346.png)
![第 80 页截图](images/img-080-348.png)

### 第 81 页
![第 81 页截图](images/img-081-349.png)

### 第 82 页
![第 82 页截图](images/img-082-351.png)

### 第 83 页
![第 83 页截图](images/img-083-352.png)
![第 83 页截图](images/img-083-353.png)
![第 83 页截图](images/img-083-354.png)

### 第 84 页
![第 84 页截图](images/img-084-355.png)
![第 84 页截图](images/img-084-356.png)
![第 84 页截图](images/img-084-357.png)

### 第 85 页
![第 85 页截图](images/img-085-358.png)
![第 85 页截图](images/img-085-359.png)
![第 85 页截图](images/img-085-360.png)
![第 85 页截图](images/img-085-361.png)

### 第 86 页
![第 86 页截图](images/img-086-362.png)
![第 86 页截图](images/img-086-363.png)
![第 86 页截图](images/img-086-364.png)
![第 86 页截图](images/img-086-365.png)
![第 86 页截图](images/img-086-366.png)
![第 86 页截图](images/img-086-367.png)
![第 86 页截图](images/img-086-368.png)
![第 86 页截图](images/img-086-369.png)
![第 86 页截图](images/img-086-370.png)

### 第 87 页
![第 87 页截图](images/img-087-371.png)
![第 87 页截图](images/img-087-373.png)
![第 87 页截图](images/img-087-374.png)

### 第 88 页
![第 88 页截图](images/img-088-376.png)

### 第 89 页
![第 89 页截图](images/img-089-377.png)
![第 89 页截图](images/img-089-378.png)
![第 89 页截图](images/img-089-380.png)
![第 89 页截图](images/img-089-381.png)
![第 89 页截图](images/img-089-382.png)
![第 89 页截图](images/img-089-383.png)

### 第 90 页
![第 90 页截图](images/img-090-384.png)
![第 90 页截图](images/img-090-386.png)
![第 90 页截图](images/img-090-387.png)
![第 90 页截图](images/img-090-388.png)

### 第 91 页
![第 91 页截图](images/img-091-390.png)
![第 91 页截图](images/img-091-391.png)

### 第 92 页
![第 92 页截图](images/img-092-392.png)
![第 92 页截图](images/img-092-393.png)
![第 92 页截图](images/img-092-394.png)
![第 92 页截图](images/img-092-395.png)
![第 92 页截图](images/img-092-396.png)
![第 92 页截图](images/img-092-397.png)
![第 92 页截图](images/img-092-398.png)
![第 92 页截图](images/img-092-402.png)

### 第 93 页
![第 93 页截图](images/img-093-404.png)
![第 93 页截图](images/img-093-405.png)
![第 93 页截图](images/img-093-406.png)
![第 93 页截图](images/img-093-407.png)
![第 93 页截图](images/img-093-408.png)
![第 93 页截图](images/img-093-409.png)

### 第 94 页
![第 94 页截图](images/img-094-410.png)
![第 94 页截图](images/img-094-411.png)
![第 94 页截图](images/img-094-413.png)

### 第 95 页
![第 95 页截图](images/img-095-414.png)
![第 95 页截图](images/img-095-415.png)
![第 95 页截图](images/img-095-416.png)
![第 95 页截图](images/img-095-417.png)
![第 95 页截图](images/img-095-418.png)

### 第 96 页
![第 96 页截图](images/img-096-420.png)
![第 96 页截图](images/img-096-421.png)
![第 96 页截图](images/img-096-423.png)
![第 96 页截图](images/img-096-424.png)

### 第 97 页
![第 97 页截图](images/img-097-425.png)
![第 97 页截图](images/img-097-426.png)

### 第 98 页
![第 98 页截图](images/img-098-428.png)
![第 98 页截图](images/img-098-430.png)
![第 98 页截图](images/img-098-432.png)

### 第 99 页
![第 99 页截图](images/img-099-433.png)
![第 99 页截图](images/img-099-434.png)
![第 99 页截图](images/img-099-435.png)

### 第 100 页
![第 100 页截图](images/img-100-436.png)
![第 100 页截图](images/img-100-437.png)
![第 100 页截图](images/img-100-438.png)
![第 100 页截图](images/img-100-439.png)

### 第 101 页
![第 101 页截图](images/img-101-440.png)
![第 101 页截图](images/img-101-441.png)
![第 101 页截图](images/img-101-442.png)
![第 101 页截图](images/img-101-443.png)
![第 101 页截图](images/img-101-444.png)
![第 101 页截图](images/img-101-445.png)
![第 101 页截图](images/img-101-446.png)

### 第 102 页
![第 102 页截图](images/img-102-447.png)
![第 102 页截图](images/img-102-448.png)
![第 102 页截图](images/img-102-449.png)
![第 102 页截图](images/img-102-450.png)
![第 102 页截图](images/img-102-451.png)
![第 102 页截图](images/img-102-452.png)

### 第 103 页
![第 103 页截图](images/img-103-453.png)
![第 103 页截图](images/img-103-454.png)
![第 103 页截图](images/img-103-455.png)
![第 103 页截图](images/img-103-456.png)

### 第 104 页
![第 104 页截图](images/img-104-457.png)
![第 104 页截图](images/img-104-458.png)

### 第 105 页
![第 105 页截图](images/img-105-459.png)
![第 105 页截图](images/img-105-460.png)
![第 105 页截图](images/img-105-461.png)
![第 105 页截图](images/img-105-462.png)
![第 105 页截图](images/img-105-463.png)

### 第 106 页
![第 106 页截图](images/img-106-464.png)
![第 106 页截图](images/img-106-465.png)
![第 106 页截图](images/img-106-466.png)
![第 106 页截图](images/img-106-468.png)
![第 106 页截图](images/img-106-469.png)
![第 106 页截图](images/img-106-470.png)
![第 106 页截图](images/img-106-471.png)
![第 106 页截图](images/img-106-472.png)

### 第 109 页
![第 109 页截图](images/img-109-473.png)
![第 109 页截图](images/img-109-474.png)
![第 109 页截图](images/img-109-475.png)
![第 109 页截图](images/img-109-476.png)

### 第 110 页
![第 110 页截图](images/img-110-477.png)
![第 110 页截图](images/img-110-478.png)
![第 110 页截图](images/img-110-479.png)
![第 110 页截图](images/img-110-481.png)

### 第 111 页
![第 111 页截图](images/img-111-482.png)

### 第 112 页
![第 112 页截图](images/img-112-483.png)
![第 112 页截图](images/img-112-484.png)
![第 112 页截图](images/img-112-485.png)
![第 112 页截图](images/img-112-486.png)
![第 112 页截图](images/img-112-487.png)
![第 112 页截图](images/img-112-489.png)
![第 112 页截图](images/img-112-490.png)

### 第 113 页
![第 113 页截图](images/img-113-491.png)
![第 113 页截图](images/img-113-492.png)
![第 113 页截图](images/img-113-493.png)
![第 113 页截图](images/img-113-494.png)
![第 113 页截图](images/img-113-495.png)
![第 113 页截图](images/img-113-496.png)
![第 113 页截图](images/img-113-497.png)

### 第 114 页
![第 114 页截图](images/img-114-498.png)
![第 114 页截图](images/img-114-499.png)
![第 114 页截图](images/img-114-500.png)

### 第 115 页
![第 115 页截图](images/img-115-501.png)
![第 115 页截图](images/img-115-502.png)
![第 115 页截图](images/img-115-503.png)

### 第 116 页
![第 116 页截图](images/img-116-504.png)
![第 116 页截图](images/img-116-505.png)
![第 116 页截图](images/img-116-506.png)
![第 116 页截图](images/img-116-507.png)
![第 116 页截图](images/img-116-508.png)

### 第 117 页
![第 117 页截图](images/img-117-510.png)
![第 117 页截图](images/img-117-511.png)
![第 117 页截图](images/img-117-512.png)
![第 117 页截图](images/img-117-513.png)
![第 117 页截图](images/img-117-514.png)
![第 117 页截图](images/img-117-515.png)

### 第 118 页
![第 118 页截图](images/img-118-516.png)
![第 118 页截图](images/img-118-517.png)
![第 118 页截图](images/img-118-518.png)
![第 118 页截图](images/img-118-519.png)
![第 118 页截图](images/img-118-520.png)
![第 118 页截图](images/img-118-521.png)

### 第 119 页
![第 119 页截图](images/img-119-522.png)
![第 119 页截图](images/img-119-523.png)
![第 119 页截图](images/img-119-524.png)
![第 119 页截图](images/img-119-525.png)
![第 119 页截图](images/img-119-526.png)
![第 119 页截图](images/img-119-527.png)
![第 119 页截图](images/img-119-528.png)
![第 119 页截图](images/img-119-529.png)

### 第 120 页
![第 120 页截图](images/img-120-530.png)
![第 120 页截图](images/img-120-532.png)
![第 120 页截图](images/img-120-534.png)

### 第 121 页
![第 121 页截图](images/img-121-535.png)
![第 121 页截图](images/img-121-536.png)
![第 121 页截图](images/img-121-538.png)
![第 121 页截图](images/img-121-539.png)

### 第 122 页
![第 122 页截图](images/img-122-540.png)
![第 122 页截图](images/img-122-541.png)
![第 122 页截图](images/img-122-542.png)
![第 122 页截图](images/img-122-543.png)
![第 122 页截图](images/img-122-544.png)
![第 122 页截图](images/img-122-545.png)

### 第 123 页
![第 123 页截图](images/img-123-546.png)
![第 123 页截图](images/img-123-547.png)

### 第 126 页
![第 126 页截图](images/img-126-549.png)
![第 126 页截图](images/img-126-550.png)
![第 126 页截图](images/img-126-551.png)

### 第 128 页
![第 128 页截图](images/img-128-552.png)
![第 128 页截图](images/img-128-554.png)

### 第 130 页
![第 130 页截图](images/img-130-556.png)
![第 130 页截图](images/img-130-557.png)
![第 130 页截图](images/img-130-561.png)

### 第 131 页
![第 131 页截图](images/img-131-562.png)
![第 131 页截图](images/img-131-564.png)

### 第 132 页
![第 132 页截图](images/img-132-565.png)

### 第 133 页
![第 133 页截图](images/img-133-567.png)
![第 133 页截图](images/img-133-568.png)

### 第 134 页
![第 134 页截图](images/img-134-570.png)
![第 134 页截图](images/img-134-571.png)
![第 134 页截图](images/img-134-573.png)
![第 134 页截图](images/img-134-574.png)
![第 134 页截图](images/img-134-575.png)
![第 134 页截图](images/img-134-576.png)

### 第 135 页
![第 135 页截图](images/img-135-577.png)
![第 135 页截图](images/img-135-578.png)
![第 135 页截图](images/img-135-579.png)
![第 135 页截图](images/img-135-580.png)
![第 135 页截图](images/img-135-581.png)

### 第 136 页
![第 136 页截图](images/img-136-582.png)
![第 136 页截图](images/img-136-583.png)
![第 136 页截图](images/img-136-584.png)
![第 136 页截图](images/img-136-585.png)
![第 136 页截图](images/img-136-586.png)
![第 136 页截图](images/img-136-587.png)
![第 136 页截图](images/img-136-588.png)
![第 136 页截图](images/img-136-589.png)

### 第 137 页
![第 137 页截图](images/img-137-590.png)

### 第 138 页
![第 138 页截图](images/img-138-591.png)
![第 138 页截图](images/img-138-592.png)
![第 138 页截图](images/img-138-594.png)
![第 138 页截图](images/img-138-595.png)
![第 138 页截图](images/img-138-596.png)
![第 138 页截图](images/img-138-597.png)

### 第 139 页
![第 139 页截图](images/img-139-598.png)
![第 139 页截图](images/img-139-600.png)
![第 139 页截图](images/img-139-601.png)
![第 139 页截图](images/img-139-602.png)
![第 139 页截图](images/img-139-603.png)

### 第 140 页
![第 140 页截图](images/img-140-605.png)
![第 140 页截图](images/img-140-606.png)
![第 140 页截图](images/img-140-607.png)

### 第 141 页
![第 141 页截图](images/img-141-608.png)
![第 141 页截图](images/img-141-609.png)
![第 141 页截图](images/img-141-610.png)
![第 141 页截图](images/img-141-611.png)

### 第 142 页
![第 142 页截图](images/img-142-612.png)
![第 142 页截图](images/img-142-613.png)
![第 142 页截图](images/img-142-614.png)
![第 142 页截图](images/img-142-615.png)
![第 142 页截图](images/img-142-616.png)
![第 142 页截图](images/img-142-617.png)
![第 142 页截图](images/img-142-618.png)
![第 142 页截图](images/img-142-620.png)
![第 142 页截图](images/img-142-621.png)
![第 142 页截图](images/img-142-622.png)
![第 142 页截图](images/img-142-623.png)

### 第 143 页
![第 143 页截图](images/img-143-624.png)
![第 143 页截图](images/img-143-626.png)
![第 143 页截图](images/img-143-627.png)
![第 143 页截图](images/img-143-628.png)

### 第 144 页
![第 144 页截图](images/img-144-629.png)
![第 144 页截图](images/img-144-631.png)
![第 144 页截图](images/img-144-633.png)
![第 144 页截图](images/img-144-635.png)

### 第 145 页
![第 145 页截图](images/img-145-636.png)
![第 145 页截图](images/img-145-637.png)

### 第 146 页
![第 146 页截图](images/img-146-638.png)
![第 146 页截图](images/img-146-639.png)
![第 146 页截图](images/img-146-640.png)
![第 146 页截图](images/img-146-642.png)
![第 146 页截图](images/img-146-643.png)

### 第 147 页
![第 147 页截图](images/img-147-644.png)
![第 147 页截图](images/img-147-645.png)
![第 147 页截图](images/img-147-646.png)

### 第 148 页
![第 148 页截图](images/img-148-647.png)
![第 148 页截图](images/img-148-648.png)
![第 148 页截图](images/img-148-649.png)
![第 148 页截图](images/img-148-650.png)

### 第 149 页
![第 149 页截图](images/img-149-651.png)
![第 149 页截图](images/img-149-652.png)
![第 149 页截图](images/img-149-653.png)
![第 149 页截图](images/img-149-654.png)
![第 149 页截图](images/img-149-655.png)
![第 149 页截图](images/img-149-656.png)
![第 149 页截图](images/img-149-657.png)

### 第 150 页
![第 150 页截图](images/img-150-658.png)
![第 150 页截图](images/img-150-659.png)
![第 150 页截图](images/img-150-660.png)
![第 150 页截图](images/img-150-661.png)
![第 150 页截图](images/img-150-662.png)
![第 150 页截图](images/img-150-663.png)
![第 150 页截图](images/img-150-664.png)

### 第 151 页
![第 151 页截图](images/img-151-665.png)
![第 151 页截图](images/img-151-666.png)
![第 151 页截图](images/img-151-667.png)
![第 151 页截图](images/img-151-669.png)

### 第 152 页
![第 152 页截图](images/img-152-670.png)
![第 152 页截图](images/img-152-671.png)
![第 152 页截图](images/img-152-672.png)
![第 152 页截图](images/img-152-673.png)
![第 152 页截图](images/img-152-674.png)

### 第 153 页
![第 153 页截图](images/img-153-675.png)
![第 153 页截图](images/img-153-676.png)
![第 153 页截图](images/img-153-677.png)
![第 153 页截图](images/img-153-678.png)

### 第 154 页
![第 154 页截图](images/img-154-679.png)

### 第 155 页
![第 155 页截图](images/img-155-680.png)
![第 155 页截图](images/img-155-681.png)
![第 155 页截图](images/img-155-683.png)
![第 155 页截图](images/img-155-684.png)
![第 155 页截图](images/img-155-685.png)
![第 155 页截图](images/img-155-686.png)
![第 155 页截图](images/img-155-687.png)
![第 155 页截图](images/img-155-688.png)

### 第 159 页
![第 159 页截图](images/img-159-689.png)
![第 159 页截图](images/img-159-690.png)
![第 159 页截图](images/img-159-691.png)
![第 159 页截图](images/img-159-692.png)
![第 159 页截图](images/img-159-693.png)
![第 159 页截图](images/img-159-694.png)
![第 159 页截图](images/img-159-695.png)

### 第 160 页
![第 160 页截图](images/img-160-696.png)
![第 160 页截图](images/img-160-697.png)
![第 160 页截图](images/img-160-698.png)
![第 160 页截图](images/img-160-699.png)

### 第 161 页
![第 161 页截图](images/img-161-701.png)
![第 161 页截图](images/img-161-702.png)
![第 161 页截图](images/img-161-703.png)
![第 161 页截图](images/img-161-704.png)
![第 161 页截图](images/img-161-705.png)
![第 161 页截图](images/img-161-706.png)

### 第 162 页
![第 162 页截图](images/img-162-708.png)
![第 162 页截图](images/img-162-709.png)
![第 162 页截图](images/img-162-710.png)
![第 162 页截图](images/img-162-711.png)
![第 162 页截图](images/img-162-712.png)
![第 162 页截图](images/img-162-713.png)
![第 162 页截图](images/img-162-714.png)

### 第 163 页
![第 163 页截图](images/img-163-715.png)
![第 163 页截图](images/img-163-716.png)
![第 163 页截图](images/img-163-717.png)

### 第 164 页
![第 164 页截图](images/img-164-718.png)
![第 164 页截图](images/img-164-719.png)
![第 164 页截图](images/img-164-720.png)

### 第 165 页
![第 165 页截图](images/img-165-721.png)
![第 165 页截图](images/img-165-722.png)
![第 165 页截图](images/img-165-723.png)
![第 165 页截图](images/img-165-724.png)
![第 165 页截图](images/img-165-725.png)

### 第 166 页
![第 166 页截图](images/img-166-726.png)
![第 166 页截图](images/img-166-727.png)
![第 166 页截图](images/img-166-728.png)
![第 166 页截图](images/img-166-729.png)

### 第 167 页
![第 167 页截图](images/img-167-730.png)
![第 167 页截图](images/img-167-731.png)
![第 167 页截图](images/img-167-732.png)
![第 167 页截图](images/img-167-733.png)
![第 167 页截图](images/img-167-734.png)
![第 167 页截图](images/img-167-735.png)
![第 167 页截图](images/img-167-736.png)
![第 167 页截图](images/img-167-737.png)
![第 167 页截图](images/img-167-738.png)

### 第 168 页
![第 168 页截图](images/img-168-739.png)
![第 168 页截图](images/img-168-740.png)

### 第 169 页
![第 169 页截图](images/img-169-741.png)
![第 169 页截图](images/img-169-742.png)
![第 169 页截图](images/img-169-743.png)
![第 169 页截图](images/img-169-744.png)

### 第 170 页
![第 170 页截图](images/img-170-745.png)
![第 170 页截图](images/img-170-746.png)
![第 170 页截图](images/img-170-747.png)

### 第 171 页
![第 171 页截图](images/img-171-748.png)
![第 171 页截图](images/img-171-749.png)
![第 171 页截图](images/img-171-750.png)
![第 171 页截图](images/img-171-751.png)

### 第 172 页
![第 172 页截图](images/img-172-752.png)
![第 172 页截图](images/img-172-753.png)

### 第 174 页
![第 174 页截图](images/img-174-754.png)

### 第 177 页
![第 177 页截图](images/img-177-757.png)

### 第 178 页
![第 178 页截图](images/img-178-758.png)
![第 178 页截图](images/img-178-759.png)
![第 178 页截图](images/img-178-760.png)
![第 178 页截图](images/img-178-762.png)

### 第 179 页
![第 179 页截图](images/img-179-763.png)

### 第 180 页
![第 180 页截图](images/img-180-765.png)

### 第 181 页
![第 181 页截图](images/img-181-767.png)
![第 181 页截图](images/img-181-768.png)
![第 181 页截图](images/img-181-770.png)
![第 181 页截图](images/img-181-771.png)
![第 181 页截图](images/img-181-772.png)

### 第 182 页
![第 182 页截图](images/img-182-773.png)
![第 182 页截图](images/img-182-775.png)
![第 182 页截图](images/img-182-776.png)
![第 182 页截图](images/img-182-777.png)

### 第 183 页
![第 183 页截图](images/img-183-778.png)
![第 183 页截图](images/img-183-780.png)

### 第 184 页
![第 184 页截图](images/img-184-781.png)
![第 184 页截图](images/img-184-782.png)
![第 184 页截图](images/img-184-783.png)
![第 184 页截图](images/img-184-784.png)
![第 184 页截图](images/img-184-785.png)

### 第 185 页
![第 185 页截图](images/img-185-788.png)
![第 185 页截图](images/img-185-789.png)
![第 185 页截图](images/img-185-790.png)
![第 185 页截图](images/img-185-791.png)
![第 185 页截图](images/img-185-792.png)

### 第 186 页
![第 186 页截图](images/img-186-793.png)
![第 186 页截图](images/img-186-795.png)

### 第 187 页
![第 187 页截图](images/img-187-797.png)
![第 187 页截图](images/img-187-798.png)
![第 187 页截图](images/img-187-799.png)
![第 187 页截图](images/img-187-800.png)
![第 187 页截图](images/img-187-801.png)
![第 187 页截图](images/img-187-802.png)
![第 187 页截图](images/img-187-803.png)

### 第 188 页
![第 188 页截图](images/img-188-804.png)
![第 188 页截图](images/img-188-805.png)
![第 188 页截图](images/img-188-806.png)
![第 188 页截图](images/img-188-807.png)
![第 188 页截图](images/img-188-808.png)
![第 188 页截图](images/img-188-809.png)
![第 188 页截图](images/img-188-810.png)
![第 188 页截图](images/img-188-811.png)
![第 188 页截图](images/img-188-812.png)
![第 188 页截图](images/img-188-813.png)

### 第 189 页
![第 189 页截图](images/img-189-814.png)
![第 189 页截图](images/img-189-815.png)
![第 189 页截图](images/img-189-816.png)
![第 189 页截图](images/img-189-817.png)
![第 189 页截图](images/img-189-818.png)
![第 189 页截图](images/img-189-820.png)

### 第 190 页
![第 190 页截图](images/img-190-821.png)
![第 190 页截图](images/img-190-822.png)
![第 190 页截图](images/img-190-823.png)
![第 190 页截图](images/img-190-824.png)

### 第 191 页
![第 191 页截图](images/img-191-825.png)
![第 191 页截图](images/img-191-826.png)
![第 191 页截图](images/img-191-827.png)
![第 191 页截图](images/img-191-829.png)

### 第 192 页
![第 192 页截图](images/img-192-830.png)
![第 192 页截图](images/img-192-831.png)
![第 192 页截图](images/img-192-832.png)
![第 192 页截图](images/img-192-833.png)
![第 192 页截图](images/img-192-835.png)
![第 192 页截图](images/img-192-836.png)
![第 192 页截图](images/img-192-837.png)

### 第 193 页
![第 193 页截图](images/img-193-838.png)
![第 193 页截图](images/img-193-839.png)
![第 193 页截图](images/img-193-840.png)
![第 193 页截图](images/img-193-842.png)
![第 193 页截图](images/img-193-843.png)
![第 193 页截图](images/img-193-844.png)
![第 193 页截图](images/img-193-845.png)
![第 193 页截图](images/img-193-846.png)

### 第 194 页
![第 194 页截图](images/img-194-847.png)
![第 194 页截图](images/img-194-848.png)
![第 194 页截图](images/img-194-850.png)
![第 194 页截图](images/img-194-851.png)

### 第 195 页
![第 195 页截图](images/img-195-852.png)
![第 195 页截图](images/img-195-853.png)
![第 195 页截图](images/img-195-855.png)
![第 195 页截图](images/img-195-856.png)
![第 195 页截图](images/img-195-857.png)
![第 195 页截图](images/img-195-858.png)

### 第 196 页
![第 196 页截图](images/img-196-859.png)
![第 196 页截图](images/img-196-860.png)
![第 196 页截图](images/img-196-861.png)

### 第 197 页
![第 197 页截图](images/img-197-862.png)
![第 197 页截图](images/img-197-864.png)
![第 197 页截图](images/img-197-866.png)

### 第 198 页
![第 198 页截图](images/img-198-867.png)
![第 198 页截图](images/img-198-868.png)
![第 198 页截图](images/img-198-869.png)
![第 198 页截图](images/img-198-870.png)
![第 198 页截图](images/img-198-871.png)
![第 198 页截图](images/img-198-872.png)
![第 198 页截图](images/img-198-873.png)
![第 198 页截图](images/img-198-874.png)

### 第 199 页
![第 199 页截图](images/img-199-876.png)
![第 199 页截图](images/img-199-877.png)

### 第 202 页
![第 202 页截图](images/img-202-878.png)
![第 202 页截图](images/img-202-879.png)
![第 202 页截图](images/img-202-880.png)
![第 202 页截图](images/img-202-881.png)

### 第 203 页
![第 203 页截图](images/img-203-883.png)
![第 203 页截图](images/img-203-884.png)
![第 203 页截图](images/img-203-885.png)
![第 203 页截图](images/img-203-886.png)

### 第 204 页
![第 204 页截图](images/img-204-890.png)

### 第 205 页
![第 205 页截图](images/img-205-892.png)
![第 205 页截图](images/img-205-893.png)
![第 205 页截图](images/img-205-894.png)
![第 205 页截图](images/img-205-895.png)
![第 205 页截图](images/img-205-896.png)

### 第 206 页
![第 206 页截图](images/img-206-897.png)
![第 206 页截图](images/img-206-898.png)
![第 206 页截图](images/img-206-899.png)
![第 206 页截图](images/img-206-900.png)
![第 206 页截图](images/img-206-901.png)

### 第 207 页
![第 207 页截图](images/img-207-902.png)
![第 207 页截图](images/img-207-903.png)
![第 207 页截图](images/img-207-904.png)
![第 207 页截图](images/img-207-905.png)

### 第 208 页
![第 208 页截图](images/img-208-906.png)
![第 208 页截图](images/img-208-907.png)
![第 208 页截图](images/img-208-908.png)

### 第 209 页
![第 209 页截图](images/img-209-909.png)
![第 209 页截图](images/img-209-910.png)
![第 209 页截图](images/img-209-911.png)
![第 209 页截图](images/img-209-912.png)
![第 209 页截图](images/img-209-913.png)

### 第 210 页
![第 210 页截图](images/img-210-914.png)
![第 210 页截图](images/img-210-915.png)
![第 210 页截图](images/img-210-916.png)
![第 210 页截图](images/img-210-917.png)

### 第 211 页
![第 211 页截图](images/img-211-918.png)
![第 211 页截图](images/img-211-919.png)

### 第 212 页
![第 212 页截图](images/img-212-920.png)
![第 212 页截图](images/img-212-921.png)
![第 212 页截图](images/img-212-922.png)
![第 212 页截图](images/img-212-923.png)
![第 212 页截图](images/img-212-924.png)
![第 212 页截图](images/img-212-925.png)
![第 212 页截图](images/img-212-926.png)
![第 212 页截图](images/img-212-927.png)
![第 212 页截图](images/img-212-928.png)

### 第 213 页
![第 213 页截图](images/img-213-930.png)
![第 213 页截图](images/img-213-931.png)
![第 213 页截图](images/img-213-932.png)
![第 213 页截图](images/img-213-933.png)

### 第 214 页
![第 214 页截图](images/img-214-934.png)
![第 214 页截图](images/img-214-935.png)
![第 214 页截图](images/img-214-936.png)
![第 214 页截图](images/img-214-937.png)

### 第 215 页
![第 215 页截图](images/img-215-939.png)
![第 215 页截图](images/img-215-940.png)

### 第 217 页
![第 217 页截图](images/img-217-941.png)

### 第 218 页
![第 218 页截图](images/img-218-947.png)
![第 218 页截图](images/img-218-948.png)
![第 218 页截图](images/img-218-949.png)

### 第 220 页
![第 220 页截图](images/img-220-950.png)
![第 220 页截图](images/img-220-952.png)
![第 220 页截图](images/img-220-953.png)

### 第 221 页
![第 221 页截图](images/img-221-954.png)

### 第 222 页
![第 222 页截图](images/img-222-956.png)
![第 222 页截图](images/img-222-958.png)

### 第 223 页
![第 223 页截图](images/img-223-959.png)

### 第 224 页
![第 224 页截图](images/img-224-961.png)
![第 224 页截图](images/img-224-963.png)
![第 224 页截图](images/img-224-965.png)
![第 224 页截图](images/img-224-966.png)
![第 224 页截图](images/img-224-968.png)
![第 224 页截图](images/img-224-970.png)
![第 224 页截图](images/img-224-972.png)
![第 224 页截图](images/img-224-974.png)
![第 224 页截图](images/img-224-976.png)

### 第 230 页
![第 230 页截图](images/img-230-978.png)
![第 230 页截图](images/img-230-979.png)

### 第 232 页
![第 232 页截图](images/img-232-983.png)

### 第 233 页
![第 233 页截图](images/img-233-984.png)

### 第 234 页
![第 234 页截图](images/img-234-985.png)

### 第 236 页
![第 236 页截图](images/img-236-986.png)

### 第 237 页
![第 237 页截图](images/img-237-987.png)

### 第 239 页
![第 239 页截图](images/img-239-988.png)

