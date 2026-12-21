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

The menu bar provides access to all major operations for your visual design project. 
Each platform (B4A, B4i, B4J) has slight variations in available commands.

#### 3.1.1 File Menu

The File menu contains commands for creating, opening, and saving layout files.

**New Layout**: Creates a new blank layout for the selected platform.
**Open**: Opens an existing layout file (.abds files for B4A/B4J, .layout files for B4i).
**Save**: Saves the current layout.
**Save As**: Saves the current layout with a new name or location.
**Import Layout**: Imports a layout from another project or from a .layout/.abds file.

**Platform Differences**:
- **B4A**: Can also create new .b4a layout files
- **B4i**: Uses .layout format with iOS-specific considerations
- **B4J**: Supports standard Java file operations

**Shortcuts**:
- **Ctrl+N** (Windows) / **Cmd+N** (macOS): New layout
- **Ctrl+O** (Windows) / **Cmd+O** (macOS): Open layout
- **Ctrl+S** (Windows) / **Cmd+S** (macOS): Save layout

#### 3.1.2 AddView Menu

Used to add visual views (views, panels, buttons, etc.) to your layout.

**Common Additions**:
- **Label**: Displays static text
- **Button**: Clickable button
- **EditText**: Text input field
- **Panel**: Container view
- **ImageView**: Displays images
- **ListView**: List of items (B4A only)
- **Map**: Map view (B4A with Google Maps library)

**Insertion Method**:
Views can be added by dragging from the Views Tree window or by selecting from the AddView menu.

#### 3.1.3 View Menu

Contains views-related operations and properties.

**View Operations**:
- **Bring to Front**: Moves the selected view to the front of the Z-order
- **Send to Back**: Moves the selected view to the back of the Z-order
- **Copy**: Copies the selected view
- **Cut**: Cuts the selected view to clipboard
- **Paste**: Pastes a copied/cut view
- **Duplicate**: Creates a duplicate of the selected view

**View Properties**:
- **Size**: Width and height settings
- **Position**: X and Y coordinates
- **Background**: Background color or image
- **Border**: Border settings

#### 3.1.4 Tools Menu

Contains tools for layout design and management.

**Generate Members**: Generates member variables and subs for all views in the layout.
**Change Grid**: Modifies the grid spacing in the design view.
**Snap to Grid**: Enables/disables snapping views to the grid.

#### 3.1.5 Windows Menu

Shows/hides various designer windows.

**Available Windows**:
- **Views Tree**: Tree view of all layout views
- **Files**: File management within the layout
- **Variants**: Layout variants for different screen sizes
- **Properties**: Properties panel for selected view
- **Error List**: Compile errors and warnings

#### 3.1.5 Context Menu (Right-Click)

When you right-click a view in the design surface, a context menu appears with quick access to common operations:

- **Add View**: Add a new view
- **Copy**: Copy the selected view
- **Cut**: Cut the selected view
- **Paste**: Paste from clipboard
- **Duplicate**: Duplicate the selected view
- **Bring to Front**: Move view to front
- **Send to Back**: Move view to back
- **Delete**: Delete the selected view
- **Properties**: Open view properties dialog

#### 3.1.6 Platform-Specific Menu Items

**B4A-specific**:
- Additional Android-specific view types
- Theme-related menu items

**B4i-specific**:
- iOS-specific view types
- Size class considerations

**B4J-specific**:
- Java Swing/AWT view types
- Platform-specific layout considerations

The menu structure may vary slightly depending on your B4X edition and version, but the core functionality remains consistent across platforms.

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

![Floating windows](images/img-019-031.png)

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

![Layout variants](images/img-034-112.png)

布局变体用于在同一个布局文件中适配不同屏幕尺寸/方向。

常见流程：
1. 在 Variants（变体）窗口点击新增变体。
2. 选择目标尺寸（如 `480 x 320, scale = 1` 的横屏）。
3. 为该变体调整视图位置/大小/锚点。
4. 将差异放在 `Script (Variant)`，通用规则放在 `Script (General)`。

示例（横屏时将工具栏放右侧并垂直居中）：
- 将 `ListView` 宽度减小，为右侧工具栏留空间
- `pnlToolBox` 设为右锚定、顶部锚定
- 在变体脚本中设置：`pnlToolBox.VerticalCenter = 50%y`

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

![Anchors](images/img-052-193.png)

锚点（Horizontal/Vertical Anchor）用于让布局适配不同屏幕尺寸。

#### 3.13.1 Horizontal Anchor（水平锚点）

- **LEFT**（默认）：左边缘相对父容器左边固定，使用 `Left`。
- **RIGHT**：右边缘相对父容器右边固定（`Left` 不再直接可用，由宽度和右锚点决定）。
- **BOTH**：左右两边都固定，宽度随父容器变化（类似 Designer Script 的 `SetLeftAndRight`）。

#### 3.13.2 Vertical Anchor（垂直锚点）

- **TOP**（默认）：顶部相对父容器顶部固定，使用 `Top`。
- **BOTTOM**：底部相对父容器底部固定。
- **BOTH**：上下两边都固定，高度随父容器变化（类似 `SetTopAndBottom`）。

#### 3.13.3 AnchorChecker

AnchorChecker 用于检查锚点设置是否合理，帮助发现布局缩放问题。

#### 3.13.4 示例项目

通过锚点示例可以观察不同锚点组合在屏幕尺寸变化时的行为。

#### 3.13.5 嵌套布局

嵌套布局时，锚点相对于直接父容器生效；复杂界面可拆分为多个 Panel/Pane。

### 3.14 Designer Scripts（设计器脚本）

![Designer Scripts](images/img-064-207.png)

Designer Scripts 用于在布局加载时按规则调整视图位置/大小，是比多变体更灵活的适配方案。

有两个作用域：
- **General（通用）脚本**：对所有变体生效
- **Variant（变体）脚本**：仅对当前变体生效

#### 3.14.1 总体说明

脚本可用于根据屏幕尺寸、方向或比例调整位置、字体、可见性等。常用尺寸变量：`%x`（宽度）、`%y`（高度）。

#### 3.14.2 菜单

脚本窗口提供保存/检查等基本操作。

#### 3.14.3 支持的属性

常见可设置属性：Left、Top、Width、Height、TextSize、Visible、Color 等（以实际版本支持为准）。

#### 3.14.4 支持的方法

常用方法示例：

```text
TextField1.SetLeftAndRight(10dip, 100%x - 10dip)
Button1.SetTopAndBottom(100%y - 60dip, 100%y - 10dip)
Label1.HorizontalCenter = 50%x
Label1.VerticalCenter = 50%y
```

也可使用 `Min`、`Max` 等计算方法。

#### 3.14.5 支持的关键字

如 `Activity`/根容器尺寸相关变量、条件判断等。

#### 3.14.6 自动完成

脚本编辑器支持自动完成 (Autocomplete)。

#### 3.14.7 Ctrl + Click 选择视图

在脚本中按住 Ctrl 点击视图名，可在 Designer 中定位对应视图。

#### 3.14.8 注意事项与技巧

- 优先少量规则解决适配：每次只添加一个脚本规则，观察布局变化后再添加下一条，避免因多规则叠加导致的意外。
- 变体脚本只放差异：`Script (General)` 中编写适用于所有变体的通用规则，`Script (Variant)` 中仅编写当前变体特有的偏移或隐藏规则。
- 与锚点配合使用：锚点是自适应布局的基础，脚本应在锚点已生效的基础上进行微调，而非试图通过脚本完全替代锚点功能。
- 调试技巧：使用 `AutoScaleRate(0.3)` 作为起点，根据实际设备比例微调 `rate` 参数；在脚本中使用 `Log()` 辅助定位问题。
- 版本兼容性：部分 `Autocomplete` 和 `Ctrl+Click` 功能取决于 B4X IDE 版本，建议保持 IDE 更新至最新版。

### 3.15 AutoScale

AutoScale 用于按屏幕物理尺寸缩放视图和文字（比单纯 `%x/%y` 更自然）。

常用函数：
- `AutoScaleRate(rate)`：设置缩放强度（0~1，常用 0.2~0.5，默认 0.3）
- `AutoScale(View)`：缩放单个视图
- `AutoScaleAll`：缩放当前布局中的所有视图

原理（基于 320x480, scale=1 基准变体）：

```text
delta = ((100%x + 100%y) / (320dip + 430dip) - 1)
rate = 0.3
scale = 1 + rate * delta
```

`AutoScale` 会按 `scale` 调整 Left/Top/Width/Height，若有 Text 也会调整 TextSize。

#### 3.15.1 只有一个布局变体的简单 AutoScale 示例

适合结构简单、比例固定的界面。

#### 3.15.2 竖屏和横屏两个变体的 AutoScale 示例

当横竖屏结构差异较大时，可分别设置变体并配合 AutoScale。

**示例流程**：
1. 在 Variants 窗口分别创建“竖屏（320×480）”和“横屏（480×320）”两个变体。
2. 为每个变体设置不同的 `AutoScaleRate`：竖屏通常使用 `0.3`，横屏可根据比例调整至 `0.2` 或 `0.4`。
3. 使用 `AutoScaleAll` 一键缩放当前变体的所有控件，或使用 `AutoScale(View)` 对单个控件进行微调。
4. 检查文字大小是否清晰，以及控件是否在屏幕边界内；必要时调整 `AutoScaleRate` 以获得最佳视觉效果。

**实用技巧**：
- 先在 320×480 的基准变体上调好 `AutoScaleRate`，再依比例转换至其他尺寸。
- 若横竖屏控件完全相同，可仅使用一个变体，通过 `AutoScale` 的 `rate` 参数自动适配；若结构差异大，必须分别设置变体。
- 结合 `锚点` 与 `AutoScale` 可获得最佳布局适配效果。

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


## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)

### 第 6 页
![第 6 页截图](images/img-006-004.png)
![第 6 页截图](images/img-006-005.png)
![第 6 页截图](images/img-006-006.png)
![第 6 页截图](images/img-006-007.png)

### 第 8 页
![第 8 页截图](images/img-008-008.png)

### 第 9 页
![第 9 页截图](images/img-009-011.png)
![第 9 页截图](images/img-009-012.png)

### 第 10 页
![第 10 页截图](images/img-010-013.png)

### 第 11 页
![第 11 页截图](images/img-011-014.png)

### 第 12 页
![第 12 页截图](images/img-012-015.png)

### 第 13 页
![第 13 页截图](images/img-013-016.png)
![第 13 页截图](images/img-013-018.png)
![第 13 页截图](images/img-013-019.png)
![第 13 页截图](images/img-013-020.png)

### 第 14 页
![第 14 页截图](images/img-014-021.png)

### 第 15 页
![第 15 页截图](images/img-015-022.png)
![第 15 页截图](images/img-015-023.png)
![第 15 页截图](images/img-015-024.png)
![第 15 页截图](images/img-015-025.png)

### 第 16 页
![第 16 页截图](images/img-016-026.png)
![第 16 页截图](images/img-016-027.png)

### 第 17 页
![第 17 页截图](images/img-017-028.png)
![第 17 页截图](images/img-017-029.png)

### 第 18 页
![第 18 页截图](images/img-018-030.png)

### 第 19 页
![第 19 页截图](images/img-019-031.png)
![第 19 页截图](images/img-019-032.png)
![第 19 页截图](images/img-019-033.png)
![第 19 页截图](images/img-019-034.png)
![第 19 页截图](images/img-019-035.png)
![第 19 页截图](images/img-019-037.png)
![第 19 页截图](images/img-019-038.png)
![第 19 页截图](images/img-019-039.png)

### 第 20 页
![第 20 页截图](images/img-020-040.png)
![第 20 页截图](images/img-020-041.png)
![第 20 页截图](images/img-020-042.png)
![第 20 页截图](images/img-020-043.png)
![第 20 页截图](images/img-020-044.png)
![第 20 页截图](images/img-020-045.png)
![第 20 页截图](images/img-020-046.png)

### 第 21 页
![第 21 页截图](images/img-021-047.png)
![第 21 页截图](images/img-021-048.png)
![第 21 页截图](images/img-021-049.png)
![第 21 页截图](images/img-021-050.png)
![第 21 页截图](images/img-021-051.png)
![第 21 页截图](images/img-021-053.png)
![第 21 页截图](images/img-021-054.png)
![第 21 页截图](images/img-021-055.png)

### 第 22 页
![第 22 页截图](images/img-022-056.png)

### 第 23 页
![第 23 页截图](images/img-023-057.png)
![第 23 页截图](images/img-023-058.png)
![第 23 页截图](images/img-023-059.png)
![第 23 页截图](images/img-023-060.png)
![第 23 页截图](images/img-023-061.png)
![第 23 页截图](images/img-023-062.png)

### 第 24 页
![第 24 页截图](images/img-024-063.png)
![第 24 页截图](images/img-024-064.png)
![第 24 页截图](images/img-024-065.png)
![第 24 页截图](images/img-024-066.png)
![第 24 页截图](images/img-024-067.png)

### 第 25 页
![第 25 页截图](images/img-025-068.png)
![第 25 页截图](images/img-025-069.png)
![第 25 页截图](images/img-025-070.png)
![第 25 页截图](images/img-025-071.png)
![第 25 页截图](images/img-025-072.png)
![第 25 页截图](images/img-025-073.png)
![第 25 页截图](images/img-025-074.png)
![第 25 页截图](images/img-025-075.png)
![第 25 页截图](images/img-025-076.png)
![第 25 页截图](images/img-025-077.png)
![第 25 页截图](images/img-025-078.png)
![第 25 页截图](images/img-025-080.png)

### 第 26 页
![第 26 页截图](images/img-026-082.png)
![第 26 页截图](images/img-026-083.png)
![第 26 页截图](images/img-026-084.png)
![第 26 页截图](images/img-026-085.png)

### 第 27 页
![第 27 页截图](images/img-027-086.png)
![第 27 页截图](images/img-027-087.png)
![第 27 页截图](images/img-027-088.png)
![第 27 页截图](images/img-027-089.png)
![第 27 页截图](images/img-027-090.png)
![第 27 页截图](images/img-027-092.png)
![第 27 页截图](images/img-027-093.png)

### 第 28 页
![第 28 页截图](images/img-028-094.png)
![第 28 页截图](images/img-028-095.png)
![第 28 页截图](images/img-028-096.png)
![第 28 页截图](images/img-028-097.png)
![第 28 页截图](images/img-028-098.png)
![第 28 页截图](images/img-028-099.png)
![第 28 页截图](images/img-028-100.png)

### 第 29 页
![第 29 页截图](images/img-029-101.png)
![第 29 页截图](images/img-029-102.png)
![第 29 页截图](images/img-029-103.png)

### 第 31 页
![第 31 页截图](images/img-031-104.png)
![第 31 页截图](images/img-031-105.png)
![第 31 页截图](images/img-031-106.png)
![第 31 页截图](images/img-031-107.png)

### 第 32 页
![第 32 页截图](images/img-032-110.png)

### 第 33 页
![第 33 页截图](images/img-033-111.png)

### 第 34 页
![第 34 页截图](images/img-034-112.png)
![第 34 页截图](images/img-034-113.png)
![第 34 页截图](images/img-034-115.png)

### 第 35 页
![第 35 页截图](images/img-035-117.png)
![第 35 页截图](images/img-035-118.png)
![第 35 页截图](images/img-035-119.png)
![第 35 页截图](images/img-035-120.png)

### 第 36 页
![第 36 页截图](images/img-036-121.png)
![第 36 页截图](images/img-036-122.png)
![第 36 页截图](images/img-036-123.png)

### 第 37 页
![第 37 页截图](images/img-037-124.png)
![第 37 页截图](images/img-037-126.png)

### 第 38 页
![第 38 页截图](images/img-038-127.png)
![第 38 页截图](images/img-038-128.png)
![第 38 页截图](images/img-038-130.png)
![第 38 页截图](images/img-038-131.png)
![第 38 页截图](images/img-038-132.png)

### 第 39 页
![第 39 页截图](images/img-039-133.png)
![第 39 页截图](images/img-039-134.png)
![第 39 页截图](images/img-039-135.png)
![第 39 页截图](images/img-039-136.png)
![第 39 页截图](images/img-039-137.png)

### 第 40 页
![第 40 页截图](images/img-040-139.png)
![第 40 页截图](images/img-040-140.png)
![第 40 页截图](images/img-040-141.png)
![第 40 页截图](images/img-040-142.png)
![第 40 页截图](images/img-040-143.png)
![第 40 页截图](images/img-040-144.png)

### 第 41 页
![第 41 页截图](images/img-041-145.png)
![第 41 页截图](images/img-041-146.png)
![第 41 页截图](images/img-041-148.png)

### 第 42 页
![第 42 页截图](images/img-042-150.png)
![第 42 页截图](images/img-042-151.png)

### 第 43 页
![第 43 页截图](images/img-043-152.png)

### 第 44 页
![第 44 页截图](images/img-044-153.png)
![第 44 页截图](images/img-044-154.png)
![第 44 页截图](images/img-044-155.png)
![第 44 页截图](images/img-044-156.png)
![第 44 页截图](images/img-044-157.png)
![第 44 页截图](images/img-044-158.png)

### 第 45 页
![第 45 页截图](images/img-045-159.png)
![第 45 页截图](images/img-045-160.png)

### 第 46 页
![第 46 页截图](images/img-046-161.png)
![第 46 页截图](images/img-046-162.png)
![第 46 页截图](images/img-046-163.png)
![第 46 页截图](images/img-046-164.png)

### 第 47 页
![第 47 页截图](images/img-047-165.png)
![第 47 页截图](images/img-047-166.png)
![第 47 页截图](images/img-047-172.png)

### 第 48 页
![第 48 页截图](images/img-048-173.png)
![第 48 页截图](images/img-048-174.png)
![第 48 页截图](images/img-048-175.png)
![第 48 页截图](images/img-048-177.png)
![第 48 页截图](images/img-048-178.png)
![第 48 页截图](images/img-048-179.png)

### 第 49 页
![第 49 页截图](images/img-049-181.png)
![第 49 页截图](images/img-049-182.png)
![第 49 页截图](images/img-049-183.png)

### 第 50 页
![第 50 页截图](images/img-050-184.png)
![第 50 页截图](images/img-050-185.png)
![第 50 页截图](images/img-050-186.png)

### 第 51 页
![第 51 页截图](images/img-051-187.png)
![第 51 页截图](images/img-051-188.png)
![第 51 页截图](images/img-051-189.png)
![第 51 页截图](images/img-051-190.png)
![第 51 页截图](images/img-051-191.png)

### 第 52 页
![第 52 页截图](images/img-052-193.png)
![第 52 页截图](images/img-052-194.png)
![第 52 页截图](images/img-052-196.png)
![第 52 页截图](images/img-052-197.png)
![第 52 页截图](images/img-052-198.png)

### 第 53 页
![第 53 页截图](images/img-053-199.png)
![第 53 页截图](images/img-053-200.png)
![第 53 页截图](images/img-053-201.png)
![第 53 页截图](images/img-053-202.png)

### 第 57 页
![第 57 页截图](images/img-057-203.png)

### 第 61 页
![第 61 页截图](images/img-061-204.png)

### 第 62 页
![第 62 页截图](images/img-062-205.png)

### 第 64 页
![第 64 页截图](images/img-064-207.png)
![第 64 页截图](images/img-064-209.png)

### 第 65 页
![第 65 页截图](images/img-065-211.png)
![第 65 页截图](images/img-065-212.png)
![第 65 页截图](images/img-065-213.png)
![第 65 页截图](images/img-065-214.png)
![第 65 页截图](images/img-065-215.png)
![第 65 页截图](images/img-065-216.png)
![第 65 页截图](images/img-065-217.png)
![第 65 页截图](images/img-065-218.png)
![第 65 页截图](images/img-065-221.png)

### 第 66 页
![第 66 页截图](images/img-066-222.png)
![第 66 页截图](images/img-066-223.png)
![第 66 页截图](images/img-066-225.png)
![第 66 页截图](images/img-066-226.png)
![第 66 页截图](images/img-066-227.png)
![第 66 页截图](images/img-066-228.png)
![第 66 页截图](images/img-066-229.png)
![第 66 页截图](images/img-066-231.png)

### 第 67 页
![第 67 页截图](images/img-067-233.png)
![第 67 页截图](images/img-067-235.png)

### 第 68 页
![第 68 页截图](images/img-068-237.png)
![第 68 页截图](images/img-068-238.png)
![第 68 页截图](images/img-068-240.png)

### 第 69 页
![第 69 页截图](images/img-069-241.png)
![第 69 页截图](images/img-069-242.png)
![第 69 页截图](images/img-069-243.png)

### 第 70 页
![第 70 页截图](images/img-070-244.png)
![第 70 页截图](images/img-070-246.png)

### 第 71 页
![第 71 页截图](images/img-071-248.png)
![第 71 页截图](images/img-071-249.png)
![第 71 页截图](images/img-071-250.png)
![第 71 页截图](images/img-071-251.png)
![第 71 页截图](images/img-071-252.png)

### 第 72 页
![第 72 页截图](images/img-072-253.png)
![第 72 页截图](images/img-072-254.png)
![第 72 页截图](images/img-072-255.png)
![第 72 页截图](images/img-072-256.png)
![第 72 页截图](images/img-072-257.png)
![第 72 页截图](images/img-072-258.png)
![第 72 页截图](images/img-072-259.png)

### 第 73 页
![第 73 页截图](images/img-073-260.png)
![第 73 页截图](images/img-073-261.png)
![第 73 页截图](images/img-073-262.png)
![第 73 页截图](images/img-073-263.png)
![第 73 页截图](images/img-073-264.png)
![第 73 页截图](images/img-073-265.png)

### 第 74 页
![第 74 页截图](images/img-074-266.png)
![第 74 页截图](images/img-074-267.png)
![第 74 页截图](images/img-074-268.png)
![第 74 页截图](images/img-074-269.png)
![第 74 页截图](images/img-074-270.png)
![第 74 页截图](images/img-074-271.png)
![第 74 页截图](images/img-074-272.png)
![第 74 页截图](images/img-074-273.png)

### 第 75 页
![第 75 页截图](images/img-075-274.png)
![第 75 页截图](images/img-075-275.png)
![第 75 页截图](images/img-075-276.png)

### 第 76 页
![第 76 页截图](images/img-076-277.png)
![第 76 页截图](images/img-076-278.png)
![第 76 页截图](images/img-076-279.png)
![第 76 页截图](images/img-076-280.png)
![第 76 页截图](images/img-076-281.png)

### 第 77 页
![第 77 页截图](images/img-077-284.png)
![第 77 页截图](images/img-077-285.png)

### 第 78 页
![第 78 页截图](images/img-078-286.png)
![第 78 页截图](images/img-078-287.png)
![第 78 页截图](images/img-078-288.png)

### 第 79 页
![第 79 页截图](images/img-079-289.png)

### 第 80 页
![第 80 页截图](images/img-080-290.png)
![第 80 页截图](images/img-080-291.png)
![第 80 页截图](images/img-080-292.png)

### 第 81 页
![第 81 页截图](images/img-081-293.png)

### 第 82 页
![第 82 页截图](images/img-082-294.png)

### 第 83 页
![第 83 页截图](images/img-083-295.png)
![第 83 页截图](images/img-083-296.png)
![第 83 页截图](images/img-083-297.png)
![第 83 页截图](images/img-083-298.png)
![第 83 页截图](images/img-083-302.png)
![第 83 页截图](images/img-083-303.png)
![第 83 页截图](images/img-083-305.png)

### 第 85 页
![第 85 页截图](images/img-085-307.png)
![第 85 页截图](images/img-085-308.png)

### 第 86 页
![第 86 页截图](images/img-086-309.png)
![第 86 页截图](images/img-086-310.png)
![第 86 页截图](images/img-086-311.png)

### 第 89 页
![第 89 页截图](images/img-089-312.png)
![第 89 页截图](images/img-089-313.png)
![第 89 页截图](images/img-089-314.png)

### 第 90 页
![第 90 页截图](images/img-090-315.png)

### 第 91 页
![第 91 页截图](images/img-091-316.png)

### 第 92 页
![第 92 页截图](images/img-092-317.png)
![第 92 页截图](images/img-092-318.png)
![第 92 页截图](images/img-092-319.png)
![第 92 页截图](images/img-092-320.png)
![第 92 页截图](images/img-092-321.png)
![第 92 页截图](images/img-092-322.png)

### 第 93 页
![第 93 页截图](images/img-093-323.png)
![第 93 页截图](images/img-093-324.png)
![第 93 页截图](images/img-093-325.png)
![第 93 页截图](images/img-093-329.png)

### 第 94 页
![第 94 页截图](images/img-094-330.png)
![第 94 页截图](images/img-094-331.png)
![第 94 页截图](images/img-094-332.png)

### 第 97 页
![第 97 页截图](images/img-097-333.png)
![第 97 页截图](images/img-097-334.png)

### 第 98 页
![第 98 页截图](images/img-098-335.png)
![第 98 页截图](images/img-098-336.png)

### 第 99 页
![第 99 页截图](images/img-099-337.png)

### 第 102 页
![第 102 页截图](images/img-102-339.png)
![第 102 页截图](images/img-102-340.png)
![第 102 页截图](images/img-102-341.png)
![第 102 页截图](images/img-102-342.png)

### 第 104 页
![第 104 页截图](images/img-104-343.png)
![第 104 页截图](images/img-104-344.png)
![第 104 页截图](images/img-104-345.png)

### 第 105 页
![第 105 页截图](images/img-105-346.png)
![第 105 页截图](images/img-105-347.png)

### 第 110 页
![第 110 页截图](images/img-110-348.png)
![第 110 页截图](images/img-110-349.png)
![第 110 页截图](images/img-110-350.png)

