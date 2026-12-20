---
title: "B4X 可视化设计器"
description: "B4X 可视化设计器（B4X 手册简体中文版）"
source_title: "B4X Visual Designer"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XVisualDesigner.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X 可视化设计器

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Visual Designer](https://www.b4x.com/guides/B4XVisualDesigner.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

> 说明：本章为 Phase 2 初稿。已覆盖 Visual Designer 的主要结构与关键工作流（布局、属性、变体、锚点、脚本、AutoScale、DesignerUtils 等）；原书 110 页中的大量逐步截图与细节将在后续校订中继续补图精校。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言（B4A / B4i / B4J / B4R），并支持通过 B4XPages、XUI 等实现跨平台开发。

![B4X 平台](images/img-001-000.png)

## 2 布局

设计布局是开发者的重要工作。良好、清晰的界面会直接影响用户对应用的第一印象。

建议参考：

- Android 设计指南
- Apple 人机界面指南

在页面导航上，应优先使用各平台标准控件，而不是重复造轮子。不同设备屏幕尺寸不同，应该尽量使用少量布局变体，并结合锚点、脚本和 AutoScale 来适配。

根据应用类型，你可以：

- 为手机和平板分别准备布局
- 为竖屏/横屏准备不同变体
- 在平板上并排显示手机上需要分页显示的内容

没有通用模板，布局应根据应用信息密度、页面数量和目标设备来设计。

## 3 Visual Designer（可视化设计器）

Visual Designer 用于可视化地创建和编辑布局文件（`.bal`）。

![Visual Designer 概览](images/img-008-009.png)

### 3.1 菜单

#### 3.1.1 File（文件）菜单

常用命令包括新建布局、打开、保存、另存为等（具体项随平台略有差异）。

### 3.2 AddView（添加视图）菜单

用于向布局中添加视图。

#### 3.2.1 B4A AddView 菜单

包含 B4A 常用视图（Label、Button、EditText、Panel 等）以及自定义视图。

#### 3.2.2 B4i AddView 菜单

包含 B4i 常用视图与自定义视图。

#### 3.2.3 B4J AddView 菜单

包含 B4J 常用节点/控件与自定义视图。

#### 3.2.4 WYSIWYG Designer 菜单（B4A、B4J）

B4A/B4J 支持所见即所得 (WYSIWYG) 连接方式。

#### 3.2.5 Tools（工具）菜单

包含 Generate Members（生成成员）、Change grid（更改网格）等工具。

#### 3.2.6 Windows（窗口）菜单

用于显示/隐藏 Designer 的各个窗口。

### 3.3 Visual Designer 窗口

#### 3.3.1 Views 窗口（Views Tree / Files / Variants）

##### 3.3.1.1 Views Tree（视图树）窗口

显示当前布局中的视图层级结构，可选择、重命名、组织视图。

##### 3.3.1.2 Files（文件）窗口

显示布局相关文件。

##### 3.3.1.3 Variants（变体）窗口

管理布局变体（例如不同屏幕尺寸、方向、平台变体）。

#### 3.3.2 Properties（属性）窗口

显示并编辑所选视图的属性（名称、位置、尺寸、颜色、字体、锚点等）。

#### 3.3.3 Script（通用）/（变体）窗口

用于编写 Designer Script：

- General Script：适用于所有变体
- Variant Script：仅适用于当前变体

#### 3.3.4 Abstract Designer（抽象设计器）窗口

用于在抽象画布中编辑布局位置和大小，不依赖真实设备屏幕。

### 3.4 浮动窗口

Designer 窗口支持多种停靠方式：

#### 3.4.1 Float（浮动）
#### 3.4.2 Dock（停靠）
#### 3.4.3 Dock as Document（作为文档停靠）
#### 3.4.4 Auto Hide（自动隐藏）
#### 3.4.5 Maximize（最大化）
#### 3.4.6 New Horizontal / Vertical Tab Group（新建水平/垂直选项卡组）

### 3.5 WYSIWYG Designer

B4A/B4J 可连接设备/模拟器或桌面运行环境进行所见即所得预览。

#### 3.5.1 连接设备或模拟器

按平台连接后，Designer 中的修改可更直观地反映到真实显示效果。

### 3.6 工具

#### 3.6.1 Generate Members（生成成员）

`Tools > Generate Members` 可根据布局中的视图自动生成变量声明和事件子程序骨架。

典型用途：

- 为选中的视图生成 `Private` 变量
- 生成 `Click`、`TextChanged` 等事件处理子程序

#### 3.6.2 Change grid（更改网格）

可调整 Designer 网格大小，便于对齐视图。

### 3.7 图像文件

布局中使用的图像文件通常放在 `Files` 文件夹（或 B4XPages 的共享文件流程中）。在属性中选择图片时，应确保文件名和路径正确。

### 3.8 属性列表

#### 3.8.1 Main properties（主要属性）

常见属性：`Name`、`Text`、`Enabled`、`Visible`、`Tag` 等。

#### 3.8.2 Common properties（通用属性）

位置与尺寸：`Left`、`Top`、`Width`、`Height`；以及字体、颜色、对齐等。

#### 3.8.3 Activity / Main 属性

##### 3.8.3.1 B4A Activity 属性
##### 3.8.3.2 B4i Main 属性
##### 3.8.3.3 B4J Main 属性

不同平台的根容器属性略有不同。

#### 3.8.4 Color properties（颜色属性）

可在属性窗口中设置颜色，也可通过 Designer Script 或代码设置。

### 3.9 布局变体（Layout variants）

布局变体用于适配不同屏幕尺寸、方向或平台条件。

常见做法：

- 新建变体（例如 `320x480, scale=1`）
- 为不同变体调整视图位置/大小
- 使用通用脚本 + 变体脚本减少重复

建议尽量少用变体，优先用锚点和脚本自动适配。

### 3.10 Abstract Designer（抽象设计器）

Abstract Designer 让你在不依赖具体设备分辨率的情况下编辑布局。

#### 3.10.1 选择屏幕尺寸

##### 3.10.1.1 B4A 选择屏幕尺寸
##### 3.10.1.2 B4i 选择屏幕尺寸
##### 3.10.1.3 B4J 选择屏幕尺寸

#### 3.10.2 Zoom（缩放）

可缩放设计视图以便编辑。

#### 3.10.3 上下文菜单

右键视图可使用常用操作：

- Add View（添加视图）
- Cut / Copy / Paste / Duplicate（剪切/复制/粘贴/复制副本）
- Undo / Redo（撤销/重做）
- Horizontal / Vertical Anchor（水平/垂直锚点）
- Bring To Front / Send To Back（置前/置后）
- Generate（生成成员）

#### 3.10.4 选择视图

可在 Abstract Designer 或 Views Tree 中选择视图；复杂布局建议用视图树。

#### 3.10.5 示例

通过选择屏幕尺寸、放置视图、设置锚点和变体，可构建适配不同设备的界面。

### 3.11 跨平台复制布局（B4A、B4i、B4J）

布局可以在 B4A、B4i、B4J 之间复制/复用，但需注意平台差异：

- 视图类型名称或属性可能不同
- 部分平台特有视图不可直接通用
- 使用 XUI Views 和通用视图更利于跨平台

### 3.12 用代码添加视图

#### 3.12.1 B4A 用代码添加视图

```b4x
Dim btn As Button
btn.Initialize("btn")
Activity.AddView(btn, 10dip, 10dip, 100dip, 50dip)
```

#### 3.12.2 B4i 用代码添加视图

```b4x
Dim btn As Button
btn.Initialize("btn", btn.STYLE_SYSTEM)
Page1.RootPanel.AddView(btn, 10, 10, 100, 50)
```

#### 3.12.3 B4J 用代码添加视图

```b4x
Dim btn As Button
btn.Initialize("btn")
MainForm.RootPane.AddNode(btn, 10, 10, 100, 50)
```

（实际项目中建议优先使用 B4XPages 与 B4XView。）

### 3.13 锚点（Anchors）

锚点控制视图在父容器尺寸变化时如何调整位置和大小。

#### 3.13.1 Horizontal Anchor（水平锚点）

常见选项：Left、Right、Both。

- Left：保持左边距
- Right：保持右边距
- Both：左右都固定，宽度随容器变化

#### 3.13.2 Vertical Anchor（垂直锚点）

常见选项：Top、Bottom、Both。

- Top：保持上边距
- Bottom：保持下边距
- Both：上下都固定，高度随容器变化

#### 3.13.3 AnchorChecker

AnchorChecker 用于检查锚点设置是否合理，帮助发现布局缩放问题。

#### 3.13.4 示例项目

通过锚点示例可以观察不同锚点组合在屏幕尺寸变化时的行为。

#### 3.13.5 嵌套布局

嵌套布局时，锚点相对于直接父容器生效；复杂界面可拆分为多个 Panel/Pane。

### 3.14 Designer Scripts（设计器脚本）

Designer Scripts 用于在布局加载时按规则调整视图属性。

#### 3.14.1 总体说明

脚本可用于根据屏幕尺寸、方向或比例调整位置、字体、可见性等。

#### 3.14.2 菜单

脚本窗口提供保存/检查等基本操作。

#### 3.14.3 支持的属性

常见可设置属性：Left、Top、Width、Height、TextSize、Visible、Color 等（以实际版本支持为准）。

#### 3.14.4 支持的方法

例如 `Min`、`Max` 等计算方法。

#### 3.14.5 支持的关键字

如 `Activity`/根容器尺寸相关变量、条件判断等。

#### 3.14.6 自动完成

脚本编辑器支持自动完成 (Autocomplete)。

#### 3.14.7 Ctrl + Click 选择视图

在脚本中按住 Ctrl 点击视图名，可在 Designer 中定位对应视图。

#### 3.14.8 注意事项与技巧

- 优先少量规则解决适配
- 变体脚本只放差异
- 与锚点配合使用

### 3.15 AutoScale

AutoScale 用于按比例缩放布局，使界面在不同屏幕尺寸下保持比例。

#### 3.15.1 只有一个布局变体的简单 AutoScale 示例

适合结构简单、比例固定的界面。

#### 3.15.2 竖屏和横屏两个变体的 AutoScale 示例

当横竖屏结构差异较大时，可分别设置变体并配合 AutoScale。

### 3.16 UI Cloud（B4A 和 B4i）

UI Cloud 是 B4A/B4i 的在线布局/界面相关服务（按原文版本说明使用）。

### 3.17 Designer Script Extensions / DesignerUtils 类

DesignerUtils（Designer Script Extensions）扩展了 Designer Script 的能力，可在脚本中调用自定义方法。

示例能力：

- 按类批量设置属性
- 统一设置文本大小
- 水平分布控件
- 创建工具栏等辅助布局逻辑

#### 3.17.1 为 Designer 定义例程

可在代码中定义供脚本调用的方法（按 DesignerUtils 机制）。

#### 3.17.2 制作 b4xlib 库

可将 DesignerUtils/扩展逻辑打包为 b4xlib 复用。

#### 3.17.3 DesignerUtils 方法（B4X 代码）

- `AddRuntimeView`
- `GetAllLayoutParents`
- `GetViewByName`
- `GetViewData`
- `GetViewsByClass`
- `Initialize`
- `RemoveLayoutData`

#### 3.17.4 DesignerUtils 方法（脚本代码）

- `AddClass`
- `CollectViewsData`
- `Color`
- `CreateToolbar`
- `SetText`
- `SetTextAndSize`
- `SetTextSizeSteps`
- `SpreadControlsHorizontally`
- `ToChr`

（具体参数与行为以随书源码/库版本为准。）

## 4 直接从 IDE 打开布局文件

### 4.1 在代码中直接打开

在 IDE 中可通过代码旁的布局引用快速打开对应布局。

### 4.2 从 Files Manager 选项卡打开

也可在 Files Manager（文件管理器）中直接打开布局文件。
