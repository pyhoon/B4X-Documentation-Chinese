---
title: "B4X XUI"
description: "B4X XUI（B4X 手册简体中文版）"
source_title: "B4X XUI"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XXUI.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X XUI

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X XUI](https://www.b4x.com/guides/B4XXUI.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言（B4A / B4i / B4J / B4R），并支持通过 B4XPages、XUI 等库实现跨平台开发。

![B4X 平台](images/img-001-000.png)

## 2 总体说明

XUI（B4X User Interface，B4X 用户界面）是一组跨平台且使用原生 UI 的库。

XUI 库的目的，是让 B4A、B4J 和 B4i 项目之间更容易共享代码。对于面向多个平台的 B4X 开发者，这是一个重要的库。

两个核心概念：

- 三个平台的 XUI 库 API（应用程序编程接口）相同。
- 需要时，可以非常简单地在 XUI 对象和原生对象之间切换。

第二点很重要：XUI 类型是在相同原生对象之上的另一层“视图/包装器”，并不取代原生类型。
即使你只面向单一平台，也可以使用 XUI 库提供的一些新功能。

## 3 XUI 对象

支持的 XUI 对象包括：

- **B4XView**：任何视图或节点都可以赋给 B4XView 对象。B4XView 类型包含通用方法，也包括并非所有类型都原生支持的方法。
- **B4XBitmap**：Bitmap（B4A、B4i）和 Image（B4J）的包装器。为 B4J 增加 B4A/B4i Bitmap 中可用的功能（Resize、Crop、Rotate、保存为 Jpeg 等）。
- **B4XCanvas**：跨平台画布。
- **B4XFont**：TypeFace（B4A）和 Font（B4i、B4J）的包装器，用于图形绘制。
- **B4XPath**：包装 B4A `android.graphics.Path`、B4i `UIBezierPath`、B4J `com.sun.javafx.geom.Path2D`。
- **B4XRect**：包装 B4ARect、B4iRect 和 B4JRect，用于图形。
- **XUI**：包含各种方法和实用工具。

### 3.1 B4XView

任何视图或节点都可以赋给 `B4XView` 对象。B4XView 类型包含通用方法，包括某些原生类型本身没有直接暴露的方法。

常用成员（节选，按原文）：

- `BringToFront`：将视图置于前面。
- `Checked As Boolean`：获取/设置选中状态（selected/value）。支持：B4A CheckBox/RadioButton/ToggleButton/Switch；B4i Switch；B4J CheckBox/RadioButton/ToggleButton。
- `Color As Int`：背景颜色；不可用时返回 0。
- `EditTextHint As String`：提示文本。支持：B4A EditText；B4i TextField；B4J TextArea/TextField。
- `Enabled As Boolean`：是否启用。
- `Font As B4XFont`：字体（字体与字号）。
- `GetAllViewsRecursive As IterableList`：递归遍历所有子视图（含嵌套子视图）。支持：B4A Activity/Panel；B4i Panel；B4J Pane。
- `GetView(Index As Int) As B4XView`：按索引获取子视图。
- `Height/Width/Left/Top As Int`：尺寸与位置。
- `LoadLayout(LayoutFile As String)`：加载布局（Panel/Pane）。
- `NumberOfViews As Int`（只读）：直接子视图数量。
- `Parent As B4XView`（只读）：父视图。
- `Progress As Int`：进度值（0-100）。支持：B4A ProgressBar；B4J ProgressView/ProgressIndicator；B4i ProgressView。
- `RemoveAllViews` / `RemoveViewFromParent`：移除视图。
- `RequestFocus As Boolean`：请求焦点。
- `Rotation As Float`：旋转角度（度）。
- `ScrollViewContentHeight/Width`、`ScrollViewOffsetX/Y`、`ScrollViewInnerPanel`：滚动视图相关。
- `SendToBack`：置于后面。
- `SetBitmap(Bitmap As B4XBitmap)`：设置位图/图片。
- `SetColorAndBorder(BackgroundColor, BorderWidth, BorderColor, BorderCornerRadius)`：设置颜色与边框。
- `SetLayoutAnimated(Duration, Left, Top, Width, Height)` / `SetVisibleAnimated(Duration, Visible)`：动画布局/可见性。
- `SetRotationAnimated(Duration, Degree)`：动画旋转。
- `SetTextAlignment(Vertical As String, Horizontal As String)`：设置文本对齐（`CENTER`/`LEFT`/`RIGHT`/`TOP`/`BOTTOM`）。
- `SetTextSizeAnimated(Duration, TextSize)`：动画文字大小。
- `Text` / `TextColor` / `TextSize`：文本属性。
- `Visible As Boolean`：可见性。

示例：将原生视图当作 B4XView 使用。

```b4x
Dim xlbl As B4XView = lbl
xlbl.Text = "Hello"
xlbl.SetColorAndBorder(xui.Color_Red, 2dip, xui.Color_Black, 10dip)
```

### 3.2 B4XBitmap

`B4XBitmap` 是 Bitmap（B4A、B4i）和 Image（B4J）的包装器。

优点：
- 统一的跨平台 API。
- 在 B4J 中也可使用 `Resize`、`Crop`、`Rotate`、保存为 Jpeg 等功能。

#### 3.2.1 示例

##### 3.2.1.1 定义 B4XBitmap

```b4x
Private bmp As B4XBitmap
```

##### 3.2.1.2 初始化 Bitmap/Image

```b4x
bmp = xui.LoadBitmap(File.DirAssets, "image.png")
```

（按平台与实际路径调整。）

##### 3.2.1.3 绘制位图

使用 `B4XCanvas.DrawBitmap` 将位图绘制到画布。

##### 3.2.1.4 保存位图

```b4x
bmp.WriteToStream(out, 100, "JPEG")
```

### 3.3 B4XCanvas

`B4XCanvas` 是跨平台画布，用于绘制线条、矩形、圆、文本、路径等。

常用方法：

- `Initialize(Target As B4XView)`：初始化画布目标。
- `DrawLine(x1, y1, x2, y2, Color, StrokeWidth)`：画线。
- `DrawRect(Rect, Color, Filled, StrokeWidth)`：画矩形。
- `DrawCircle(x, y, Radius, Color, Filled, StrokeWidth)`：画圆。
- `DrawText(Text, x, y, Font, Color, Alignment)`：画文本。
- `DrawTextRotated(Text, x, y, Font, Color, Alignment, Degrees)`：画旋转文本。
- `DrawBitmap(Bitmap, SrcRect, DestRect)`：绘制位图。
- `DrawBitmapRotated(Bitmap, SrcRect, DestRect, Degrees)`：绘制旋转位图。
- `DrawPath(Path, Color, Filled, StrokeWidth)` / `DrawPathRotated(...)`：绘制路径。
- `ClipPath(Path)` / `RemoveClip`：裁剪路径。
- `ClearRect(Rect)`：清除区域。
- `Invalidate`：刷新显示。
- `MeasureText(Text, Font)`：测量文本尺寸。
- `CreateBitmap`：从画布内容创建位图。

#### 3.3.1 示例

##### 3.3.1.1 声明目标 B4XView

```b4x
Private pnl As B4XView
Private cvs As B4XCanvas
```

##### 3.3.1.2 初始化 B4XCanvas

```b4x
cvs.Initialize(pnl)
```

##### 3.3.1.3 画线

```b4x
cvs.DrawLine(10dip, 10dip, 100dip, 10dip, xui.Color_Black, 2dip)
```

##### 3.3.1.4 画矩形

```b4x
Dim r As B4XRect
r.Initialize(10dip, 20dip, 110dip, 80dip)
cvs.DrawRect(r, xui.Color_Blue, False, 2dip)
```

##### 3.3.1.5 画圆

```b4x
cvs.DrawCircle(100dip, 100dip, 30dip, xui.Color_Red, True, 1dip)
```

##### 3.3.1.6 画文本

```b4x
cvs.DrawText("Hello", 20dip, 50dip, xui.CreateDefaultFont(16), xui.Color_Black, "LEFT")
```

##### 3.3.1.7 ClipPath / 3.3.1.8 DrawPath

```b4x
Dim p As B4XPath
p.Initialize(50dip, 50dip)
p.LineTo(100dip, 100dip)
p.LineTo(0, 100dip)
cvs.DrawPath(p, xui.Color_Green, True, 1dip)
```

##### 3.3.1.9 DrawPolygon

可通过 `B4XPath` 构造多边形后绘制。

##### 3.3.1.10 MeasureText

```b4x
Dim r As B4XRect = cvs.MeasureText("Hello", xui.CreateDefaultFont(16))
```

### 3.4 B4XFont

`B4XFont` 是字体包装器，用于图形绘制。

#### 3.4.1 示例

```b4x
Dim fnt As B4XFont = xui.CreateDefaultFont(20)
```

也可以创建字体图标（如 FontAwesome / MaterialIcons）或自定义字体，按平台字体文件配置加载。

### 3.5 B4XPath

`B4XPath` 用于构造路径（线段、曲线、多边形等），可用于 `DrawPath` 和 `ClipPath`。

```b4x
Dim path As B4XPath
path.Initialize(0, 0)
path.LineTo(100dip, 0)
path.LineTo(100dip, 100dip)
```

### 3.6 B4XRect

`B4XRect` 表示矩形区域。

```b4x
Dim r As B4XRect
r.Initialize(Left, Top, Right, Bottom)
```

可用于绘制、裁剪和清除区域：

```b4x
cvs.ClearRect(r)
```

### 3.7 As 关键字

在 B4A/B4J/B4i 中，可以把原生对象赋给 XUI 类型（或反向转换）来使用对应 API。这也是 XUI “易于切换”的基础。

## 4 B4A / B4i / B4J / XUI 兼容性

使用 XUI 时应注意：

- 公共代码优先使用 `B4XView`、`XUI`、`B4XBitmap`、`B4XCanvas`。
- 平台差异通过条件编译处理（例如 `#If B4A` / `#If B4i` / `#If B4J`）。
- 必要时再转换为原生对象调用平台专用 API。

## 5 XUI 进程对象

XUI 库中的 `XUI` 对象提供常用工具方法，例如：

- 颜色：`Color_RGB`、`Color_ARGB`、`Color_Black` 等
- 字体：`CreateDefaultFont`、`CreateDefaultBoldFont`、`CreateFont` 等
- 位图：`LoadBitmap`、`LoadBitmapResize`
- 对话框：`MsgboxAsync`、`Msgbox2Async`
- 文件：`DefaultFolder`
- 子程序调度：`SubExists` 等辅助能力（按平台）

## 6 第一个示例

一个典型的 XUI 示例会在 B4XPages 项目中使用 `B4XView` 和 `XUI`，让同一套代码在 B4A、B4i、B4J 运行。

```b4x
Sub Class_Globals
   Private Root As B4XView
   Private xui As XUI
End Sub

Private Sub B4XPage_Created (Root1 As B4XView)
   Root = Root1
   Root.LoadLayout("MainPage")
End Sub
```

## 7 图形入门

使用 `B4XCanvas` 可实现跨平台绘图。

```b4x
Private cvs As B4XCanvas
Private pnl As B4XView

Private Sub B4XPage_Created (Root1 As B4XView)
   Root = Root1
   Root.LoadLayout("MainPage")
   cvs.Initialize(pnl)
   Draw
End Sub

Private Sub Draw
   cvs.ClearRect(cvs.TargetRect)
   cvs.DrawLine(10dip, 10dip, 100dip, 100dip, xui.Color_Black, 2dip)
   cvs.Invalidate
End Sub
```

## 8 简单绘图方法

常见绘图方法包括：

- 线：`DrawLine`
- 矩形：`DrawRect`
- 圆：`DrawCircle`
- 文本：`DrawText`
- 路径：`DrawPath`
- 位图：`DrawBitmap`

绘制后通常调用 `Invalidate` 刷新显示。

## 9 《B4X 自定义视图》手册中的其他示例

更多 XUI/自定义视图示例可参见《B4X 自定义视图》手册及配套源码。

## 10 论坛中的其他示例

可在 B4X 论坛中搜索 `XUI`、`B4XCanvas`、`B4XView` 获取示例与讨论。

## 11 库

### 11.1 B4X 库（*.b4xlib）

B4X 库是跨平台库包（`.b4xlib`），可包含代码、布局和资源。

#### 11.1.1 B4X 库的 XML 帮助文件

要在 B4X Help Viewer 中显示 b4xlib 帮助，可使用 b4xlib2XML 工具生成 XML 帮助文件（参见《B4X 帮助工具》手册）。


## 12 原文截图（按页补充）
以下为原书对应页面截图，供对照阅读。

### 第 1 页
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)

### 第 5 页
![第 5 页截图](images/img-005-004.png)
![第 5 页截图](images/img-005-005.png)
![第 5 页截图](images/img-005-006.png)
![第 5 页截图](images/img-005-007.png)

### 第 18 页
![第 18 页截图](images/img-018-008.png)
![第 18 页截图](images/img-018-009.png)
![第 18 页截图](images/img-018-010.png)
![第 18 页截图](images/img-018-011.png)
![第 18 页截图](images/img-018-013.png)

### 第 19 页
![第 19 页截图](images/img-019-014.png)
![第 19 页截图](images/img-019-015.png)
![第 19 页截图](images/img-019-016.png)
![第 19 页截图](images/img-019-017.png)

### 第 21 页
![第 21 页截图](images/img-021-018.png)
![第 21 页截图](images/img-021-019.png)

### 第 25 页
![第 25 页截图](images/img-025-020.png)
![第 25 页截图](images/img-025-021.png)
![第 25 页截图](images/img-025-022.png)

### 第 33 页
![第 33 页截图](images/img-033-023.png)

### 第 39 页
![第 39 页截图](images/img-039-027.png)

### 第 41 页
![第 41 页截图](images/img-041-028.png)
![第 41 页截图](images/img-041-029.png)
![第 41 页截图](images/img-041-030.png)
![第 41 页截图](images/img-041-031.png)

### 第 42 页
![第 42 页截图](images/img-042-032.png)

### 第 43 页
![第 43 页截图](images/img-043-033.png)
![第 43 页截图](images/img-043-034.png)

### 第 44 页
![第 44 页截图](images/img-044-035.png)
![第 44 页截图](images/img-044-036.png)
![第 44 页截图](images/img-044-037.png)
![第 44 页截图](images/img-044-038.png)

### 第 48 页
![第 48 页截图](images/img-048-039.png)
![第 48 页截图](images/img-048-040.png)

### 第 49 页
![第 49 页截图](images/img-049-041.png)
![第 49 页截图](images/img-049-043.png)

### 第 52 页
![第 52 页截图](images/img-052-044.png)
![第 52 页截图](images/img-052-045.png)

### 第 53 页
![第 53 页截图](images/img-053-046.png)

