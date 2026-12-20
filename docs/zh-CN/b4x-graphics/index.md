---
title: "B4X 图形"
description: "B4X 图形（B4X 手册简体中文版）"
source_title: "B4X Graphics"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XGraphics.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X 图形

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Graphics](https://www.b4x.com/guides/B4XGraphics.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言（B4A / B4i / B4J / B4R）。本手册介绍 B4A、B4i、B4J 中的图形与绘制，以及 XUI/BitmapCreator 相关内容。

![B4X 平台](images/img-001-000.png)

## 2 图形 / 绘制

本指南介绍 B4X 语言中的图形与绘制。示例源码包含 B4A、B4i、B4J 三个平台版本。

### 2.1 概述

要绘制图形，需要使用 `Canvas`（画布）对象。

### 2.2 提示

建议尽可能使用 XUI 图形，即使只做单平台项目也如此。

XUI 是跨平台的，代码在三个平台上基本相同。

### 2.3 Canvas 对象

不同 B4X 平台中的 Canvas 对象有所不同。

- 在 B4A、B4i 和 XUI 中，Canvas 需要一个“容器”对象。
- 在 B4J 中，Canvas 本身是节点。

#### 2.3.1 Canvas 初始化

##### 2.3.1.1 XUI

```b4x
Private xui As XUI
Private cvs As B4XCanvas
Private pnl As B4XView

cvs.Initialize(pnl)
```

##### 2.3.1.2 BC BitmapCreator

```b4x
Private bc As BitmapCreator
bc.Initialize(Width, Height)
```

##### 2.3.1.3 B4A

```b4x
Private cvs As Canvas
cvs.Initialize(Activity) ' 或 Panel / ImageView
```

##### 2.3.1.4 B4i

```b4x
Private cvs As Canvas
cvs.Initialize(Panel1)
```

##### 2.3.1.5 B4J

```b4x
Private cvs As Canvas
cvs.Initialize(pnl)
```

#### 2.3.2 刷新 / Invalidate

##### 2.3.2.1 XUI

绘制后调用：

```b4x
cvs.Invalidate
```

##### 2.3.2.2 B4A

```b4x
Activity.Invalidate
```

##### 2.3.2.3 B4i

```b4x
cvs.Refresh
```

##### 2.3.2.4 B4J

B4J Canvas 通常直接显示绘制结果。

### 2.4 绘制方法

各平台方法名称相似但参数略有差异。优先使用 XUI 可减少差异。

#### 2.4.1 XUI 绘制方法

常用方法：

```b4x
cvs.DrawLine(x1, y1, x2, y2, Color, StrokeWidth)
cvs.DrawRect(Rect As B4XRect, Color, Filled, StrokeWidth)
cvs.DrawCircle(x, y, Radius, Color, Filled, StrokeWidth)
cvs.DrawText(Text, x, y, Font, Color, Alignment)
cvs.DrawBitmap(Bitmap, SrcRect, DestRect)
cvs.DrawPath(Path, Color, Filled, StrokeWidth)
cvs.ClipPath(Path)
cvs.RemoveClip
cvs.ClearRect(Rect)
```

#### 2.4.2 B4A 绘制方法

```b4x
cvs.DrawLine(x1, y1, x2, y2, Color, StrokeWidth)
cvs.DrawRect(Rect, Color, Filled, StrokeWidth)
cvs.DrawCircle(x, y, Radius, Color, Filled, StrokeWidth)
cvs.DrawText(Text, x, y, Typeface, TextSize, Color, Align)
cvs.DrawBitmap(Bitmap, SrcRect, DestRect)
```

#### 2.4.3 B4i 绘制方法

```b4x
cvs.DrawLine(x1, y1, x2, y2, Color, StrokeWidth)
cvs.DrawRect(Rect, Color, Filled, StrokeWidth)
cvs.DrawCircle(x, y, Radius, Color, Filled, StrokeWidth)
cvs.DrawText(Text, x, y, Font, Color, Align)
```

#### 2.4.4 B4J 绘制方法

```b4x
cvs.DrawLine(x1, y1, x2, y2, Paint, StrokeWidth)
cvs.DrawRect(x, y, w, h, Paint, Filled, StrokeWidth)
cvs.DrawCircle(x, y, Radius, Paint, Filled, StrokeWidth)
cvs.DrawText(Text, x, y, Font, Paint)
```

### 2.5 BitmapCreator

`BitmapCreator`（BC）是一个高性能位图绘制库，适合像素级操作、离屏绘制和图像效果。

基本用法：

```b4x
Private bc As BitmapCreator
bc.Initialize(Width, Height)
bc.DrawRect(bc.TargetRect, xui.Color_White, True, 0)
```

#### 2.5.1 BC 绘制方法

常见方法包括：
- `DrawRect`
- `DrawCircle`
- `DrawLine`
- `DrawText`
- `DrawBitmap`
- `DrawPath`

#### 2.5.2 BC 其他方法/对象

- `CopyPixelsFromBitmap`
- `GetBitmap`
- `SetColor`
- `GetColor`
- `TargetRect`

#### 2.5.3 BC 异步绘制方法

BitmapCreator 提供异步绘制能力，可避免阻塞 UI。

#### 2.5.4 BCBrush

`BCBrush` 用于渐变/画刷填充。

#### 2.5.5 BCPath

`BCPath` 用于路径绘制。

### 2.6 BitmapCreatorEffects b4xlib

`BitmapCreatorEffects` 提供常见图像效果（模糊、阴影等）。

### 2.7 绘图程序：第一步

示例程序展示如何初始化画布并绘制基本图形。

#### 2.7.1 / 2.7.2 初始化

```b4x
Private cvs As B4XCanvas
Private pnl As B4XView
cvs.Initialize(pnl)
```

#### 2.7.3 画线

```b4x
cvs.DrawLine(10dip, 10dip, 200dip, 10dip, xui.Color_Black, 2dip)
```

#### 2.7.4 画矩形

```b4x
Dim r As B4XRect
r.Initialize(10dip, 20dip, 200dip, 120dip)
cvs.DrawRect(r, xui.Color_Blue, False, 2dip)
```

#### 2.7.5 画圆

```b4x
cvs.DrawCircle(100dip, 100dip, 40dip, xui.Color_Red, True, 1dip)
```

#### 2.7.6 画文本

```b4x
cvs.DrawText("B4X", 20dip, 180dip, xui.CreateDefaultBoldFont(20), xui.Color_Black, "LEFT")
cvs.Invalidate
```

### 2.8 绘图程序：SimpleDrawMethods

示例演示多种绘制方法组合（线、矩形、圆、文本、路径等）。

### 2.9 BitmapCreator 示例程序

#### 2.9.1 BitmapCreatorDemo1

演示像素处理与绘制。

##### 2.9.1.1 去除绿色

通过遍历像素并修改颜色分量实现。

#### 2.9.2 BitmapCreatorDemo2

演示 B4XCanvas 与 BitmapCreator 的对比。

## 3 图表（Graphs）

本章展示如何使用 Canvas/BitmapCreator 绘制自定义图表（坐标轴、网格、刻度、曲线）。

### 3.1 图表变量定义

定义图表区域、边距、数据范围等变量。

### 3.2 网格变量定义

定义网格线数量、颜色、步长等。

### 3.3 源代码

核心步骤：

1. 初始化图表区域
2. 绘制网格
3. 绘制 X/Y 刻度
4. 绘制曲线

```b4x
Private Sub DrawGrid
    ' draw horizontal / vertical grid lines
End Sub

Private Sub DrawScaleX
End Sub

Private Sub DrawScaleY
End Sub

Private Sub DrawCurves
End Sub
```

（完整实现见原书源码，跨平台版本在 B4A/B4i/B4J 文件夹中。）

## 4 xGraph XUI CustomView

`xGraph` 是基于 XUI 的图表自定义视图，可在 B4A、B4i、B4J 中复用。

## 5 xChart XUI CustomView

`xChart` 是 XUI 图表自定义视图，支持常见图表类型（如折线图/柱状图，具体以库版本为准）。

## 6 xGauges XUI CustomView

`xGauges` 用于仪表盘类显示（指针、刻度、范围等）。

## 7 B4A 视图背景绘制

本章为 B4A 特有内容，介绍 Drawable 背景。

### 7.1 View Drawables

#### 7.1.1 ColorDrawable

```b4x
Dim cd As ColorDrawable
cd.Initialize(Colors.LightGray, 10dip)
Button1.Background = cd
```

#### 7.1.2 GradientDrawable

```b4x
Dim gd As GradientDrawable
gd.Initialize("TR_BL", Array As Int(Colors.White, Colors.Blue))
Button1.Background = gd
```

#### 7.1.3 BitmapDrawable

使用位图作为背景。

#### 7.1.4 StateListDrawable

用于按状态（按下、选中、禁用等）切换背景。

#### 7.1.5 NinePatchDrawable

用于可拉伸的九宫格图片背景。

> 说明：本章为 Phase 2 初稿，已覆盖图形手册的主要章节与关键代码；原书中大量截图与部分示例细节可在后续校订时继续补图与逐段精校。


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

### 第 31 页
![第 31 页截图](images/img-031-008.png)

### 第 33 页
![第 33 页截图](images/img-033-009.png)
![第 33 页截图](images/img-033-010.png)
![第 33 页截图](images/img-033-011.png)
![第 33 页截图](images/img-033-012.png)

### 第 34 页
![第 34 页截图](images/img-034-013.png)

### 第 35 页
![第 35 页截图](images/img-035-014.png)
![第 35 页截图](images/img-035-015.png)

### 第 36 页
![第 36 页截图](images/img-036-016.png)
![第 36 页截图](images/img-036-017.png)
![第 36 页截图](images/img-036-018.png)
![第 36 页截图](images/img-036-019.png)

### 第 40 页
![第 40 页截图](images/img-040-020.png)
![第 40 页截图](images/img-040-021.png)

### 第 41 页
![第 41 页截图](images/img-041-022.png)
![第 41 页截图](images/img-041-023.png)

### 第 42 页
![第 42 页截图](images/img-042-024.png)

### 第 44 页
![第 44 页截图](images/img-044-026.png)

### 第 45 页
![第 45 页截图](images/img-045-028.png)
![第 45 页截图](images/img-045-029.png)

### 第 46 页
![第 46 页截图](images/img-046-030.png)

### 第 47 页
![第 47 页截图](images/img-047-031.png)
![第 47 页截图](images/img-047-032.png)
![第 47 页截图](images/img-047-033.png)

### 第 48 页
![第 48 页截图](images/img-048-034.png)
![第 48 页截图](images/img-048-036.png)
![第 48 页截图](images/img-048-038.png)
![第 48 页截图](images/img-048-040.png)
![第 48 页截图](images/img-048-042.png)
![第 48 页截图](images/img-048-044.png)
![第 48 页截图](images/img-048-052.png)
![第 48 页截图](images/img-048-054.png)

### 第 49 页
![第 49 页截图](images/img-049-058.png)
![第 49 页截图](images/img-049-059.png)
![第 49 页截图](images/img-049-060.png)

### 第 50 页
![第 50 页截图](images/img-050-062.png)
![第 50 页截图](images/img-050-064.png)
![第 50 页截图](images/img-050-066.png)
![第 50 页截图](images/img-050-068.png)
![第 50 页截图](images/img-050-070.png)
![第 50 页截图](images/img-050-072.png)
![第 50 页截图](images/img-050-074.png)
![第 50 页截图](images/img-050-076.png)
![第 50 页截图](images/img-050-078.png)
![第 50 页截图](images/img-050-080.png)
![第 50 页截图](images/img-050-082.png)
![第 50 页截图](images/img-050-084.png)
![第 50 页截图](images/img-050-086.png)
![第 50 页截图](images/img-050-088.png)
![第 50 页截图](images/img-050-092.png)

### 第 60 页
![第 60 页截图](images/img-060-094.png)

### 第 62 页
![第 62 页截图](images/img-062-096.png)

### 第 63 页
![第 63 页截图](images/img-063-104.png)

### 第 64 页
![第 64 页截图](images/img-064-105.png)

### 第 65 页
![第 65 页截图](images/img-065-106.png)
![第 65 页截图](images/img-065-108.png)
![第 65 页截图](images/img-065-110.png)
![第 65 页截图](images/img-065-112.png)
![第 65 页截图](images/img-065-114.png)

### 第 66 页
![第 66 页截图](images/img-066-116.png)
![第 66 页截图](images/img-066-117.png)

### 第 67 页
![第 67 页截图](images/img-067-118.png)

### 第 68 页
![第 68 页截图](images/img-068-119.png)

### 第 69 页
![第 69 页截图](images/img-069-120.png)

### 第 74 页
![第 74 页截图](images/img-074-121.png)

