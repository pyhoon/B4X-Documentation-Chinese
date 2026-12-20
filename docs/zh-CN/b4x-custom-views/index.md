---
title: "B4X 自定义视图"
description: "B4X 自定义视图（B4X 手册简体中文版）"
source_title: "B4X Custom Views"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XCustomViews.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X 自定义视图

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Custom Views](https://www.b4x.com/guides/B4XCustomViews.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 总体说明

本指南面向进阶用户，主题是 CustomView（自定义视图），覆盖 B4A、B4i、B4J 和 XUI。

示例项目按 B4XPages 项目结构组织：B4A、B4i、B4J 文件夹 + `Shared Files`。

## 2 类模块

B4X 中有两种类模块：

- Standard Class（标准类）
- CustomView Class（自定义视图类）

### 2.1 入门

类是对象的模板。通过类可以创建多个实例对象。类既定义数据（状态），也定义行为（方法/事件）。

与 `Type` 相比：Type 只定义数据结构；类还定义行为。
与代码模块相比：代码模块只是子程序集合，不持有上下文引用；类对象保存了初始化时的上下文引用，因此可以处理事件、使用 `CallSub` 等。

示例（Person）：

```b4x
'Class Person module
Sub Class_Globals
   Private FirstName, LastName As String
   Private BirthDate As Long
End Sub

Sub Initialize (aFirstName As String, aLastName As String, aBirthDate As Long)
   FirstName = aFirstName
   LastName = aLastName
   BirthDate = aBirthDate
End Sub

Public Sub GetName As String
   Return FirstName & " " & LastName
End Sub

Public Sub GetCurrentAge As Int
   Return GetAgeAt(DateTime.Now)
End Sub

Public Sub GetAgeAt(Date As Long) As Int
   Private diff As Long
   diff = Date - BirthDate
   Return Floor(diff / DateTime.TicksPerDay / 365)
End Sub
```

#### 2.1.1 添加类模块

通过 `Project`（项目）> `Add New Module`（添加新模块）> `Class module`（类模块）添加。

#### 2.1.2 多态

不同类可实现相同的公共接口，从而以统一方式调用。

#### 2.1.3 自引用

在类内部使用 `Me` 引用当前实例。

#### 2.1.4 Activity 对象（仅 B4A）

B4A 中类模块与 Activity/Service 上下文相关；B4XPages 可简化这一问题。

## 3 标准类

### 3.1 标准类结构

```b4x
Sub Class_Globals

End Sub

Public Sub Initialize

End Sub
```

标准类用于封装数据与逻辑，不直接作为 Designer 自定义视图使用。

## 4 自定义视图（CustomViews）

CustomView 是可在 Designer 中使用或通过代码添加的可复用视图组件。

### 4.1 CustomView 类型

- 平台特定 CustomView
- XUI 跨平台 CustomView（推荐）

### 4.2 CustomView 类结构

默认模板（XUI）：

```b4x
#Event: ExampleEvent (Value As Int)
#DesignerProperty: Key: BooleanExample, DisplayName: Boolean Example, FieldType: Boolean, DefaultValue: True

Sub Class_Globals
    Private mEventName As String 'ignore
    Private mCallBack As Object 'ignore
    Public mBase As B4XView
    Private xui As XUI
    Public Tag As Object
End Sub

Public Sub Initialize (Callback As Object, EventName As String)
    mEventName = EventName
    mCallBack = Callback
End Sub

Public Sub DesignerCreateView (Base As Object, Lbl As Label, Props As Map)
    mBase = Base
    Tag = mBase.Tag
    mBase.Tag = Me
End Sub

Public Sub GetBase As B4XView
    Return mBase
End Sub
```


常见组成：

- 事件声明
- Designer 属性声明
- 全局变量
- `Initialize`
- `DesignerCreateView`
- 属性 get/set
- 事件触发逻辑

#### 4.2.1 事件声明

```b4x
#Event: Click
#Event: LongClick
```

#### 4.2.2 Designer 属性声明

```b4x
#DesignerProperty: Key: Text, DisplayName: Text, FieldType: String, DefaultValue: Hello
```

#### 4.2.3 全局变量声明

```b4x
Sub Class_Globals
   Private mEventName As String
   Private mCallBack As Object
   Public mBase As B4XView
   Private xui As XUI
End Sub
```

#### 4.2.4 Initialize

```b4x
Public Sub Initialize (Callback As Object, EventName As String)
   mEventName = EventName
   mCallBack = Callback
End Sub
```

#### 4.2.5 DesignerCreateView

```b4x
Public Sub DesignerCreateView (Base As Object, Lbl As Label, Props As Map)
   mBase = Base
   '初始化视图与属性
End Sub
```

#### 4.2.6 从容器访问 CustomView

当 CustomView 放在 xCustomListView 等容器中时，可通过容器项的自定义视图引用访问其公共方法/属性。

#### 4.2.7 获取 Base 面板

```b4x
Public Sub GetBase As B4XView
   Return mBase
End Sub
```

### 4.3 通过代码添加自定义视图

```b4x
Private cv As MyCustomView
cv.Initialize(Me, "cv")
cv.DesignerCreateView(BasePanel, DummyLabel, Props)
```

（具体参数按视图实现而定；有的库提供 `AddToParent` 辅助方法。）

### 4.4 添加属性

通过公共变量/属性例程暴露：

```b4x
Public Sub setText(Value As String)
   mText = Value
End Sub

Public Sub getText As String
   Return mText
End Sub
```

### 4.5 添加事件

#### 4.5.1 类中的代码

```b4x
If SubExists(mCallBack, mEventName & "_Click") Then
   CallSub(mCallBack, mEventName & "_Click")
End If
```

#### 4.5.2 类中的事件声明

```b4x
#Event: Click
```

#### 4.5.3 调用模块中的代码

```b4x
Sub cv_Click
   Log("Clicked")
End Sub
```

### 4.6 Designer 中的自定义视图与属性

在 Designer（可视化设计器）中添加 CustomView 后，可在属性面板中设置 `#DesignerProperty` 定义的属性。

### 4.7 给 CustomView 添加布局

可以在 `DesignerCreateView` 中加载布局：

```b4x
mBase.LoadLayout("MyLayout")
```

### 4.8 库

#### 4.8.1 生成 B4X 库 (*.b4xlib)

B4XLibrary 是跨平台库格式。可将类模块、布局和资源打包为 `.b4xlib`。

##### 4.8.1.1 AdditionalLibraries 文件夹

将生成的 `.b4xlib` 放到附加库的 `B4X` 文件夹中。

##### 4.8.1.2 B4X 库的 XML 帮助文件

可使用 b4xlib2XML 工具生成帮助文件供 B4X Help Viewer 使用。

#### 4.8.2 编译为平台专用库

也可编译为 jar/xml（B4A/B4J）或 iOS 库（B4i）等平台专用格式，但跨平台推荐 `.b4xlib`。

### 4.9 程序流程

典型流程：

1. `Initialize`
2. `DesignerCreateView`（Designer 创建时）
3. 视图显示与事件响应
4. `Base_Resize`（B4i/B4J 常见）

### 4.10 Intellisense 帮助

#### 4.10.1 Sub Class_Globals 前的注释

可作为类说明显示。

#### 4.10.2 例程前的注释

会显示在 IDE 提示中。

#### 4.10.3 事件例程前的注释

用于说明事件参数与用途。

### 4.11 XUI CustomViews

XUI 自定义视图使用 `B4XView` 和 `XUI`，可在 B4A/B4i/B4J 共用。

#### 4.11.1 XUI CustomView 类结构

```b4x
#DesignerProperty: Key: BooleanExample, DisplayName: Boolean Example, FieldType: Boolean, DefaultValue: True
#Event: ExampleEvent (Value As Int)

Sub Class_Globals
   Private mEventName As String
   Private mCallBack As Object
   Public mBase As B4XView
   Private xui As XUI
   Public Tag As Object
End Sub

Public Sub Initialize (Callback As Object, EventName As String)
   mEventName = EventName
   mCallBack = Callback
End Sub

Public Sub DesignerCreateView (Base As Object, Lbl As Label, Props As Map)
   mBase = Base
   Tag = mBase.Tag
   mBase.Tag = Me
End Sub
```

### 4.12 GetView

如果 CustomView 包含多个视图，可提供方法返回内部视图引用。

### 4.13 在代码中添加多个 CustomView

可循环创建多个实例并设置不同属性/事件名前缀。

## 5 第一个示例：xCustomButton

本示例演示一个简单的 XUI 自定义按钮。

### 5.1 事件声明

```b4x
#Event: Click
#Event: LongClick
```

### 5.2 Designer 属性

定义文本、颜色、圆角等属性。

### 5.3 类帮助头

在类顶部添加说明注释。

### 5.4 全局变量

```b4x
Private mEventName As String
Private mCallBack As Object
Public mBase As B4XView
Private xui As XUI
```

### 5.5 Initialize

```b4x
Public Sub Initialize (Callback As Object, EventName As String)
   mEventName = EventName
   mCallBack = Callback
End Sub
```

### 5.6 DesignerCreateView

初始化基础面板、读取 Props、绘制初始外观。

### 5.7 Base_Resize（B4i / B4J）

在尺寸变化时重新布局/重绘。

### 5.8 AddToParent

提供代码添加时的便捷方法（可选）。

### 5.9 InitClass

初始化内部状态。

### 5.10 Click / LongClick 事件

检测触摸/点击并回调：

```b4x
If SubExists(mCallBack, mEventName & "_Click") Then
   CallSub(mCallBack, mEventName & "_Click")
End If
```

### 5.11 属性例程

提供 `getText`/`setText` 等属性。

### 5.12 主代码

#### 5.12.1 Globals

```b4x
Private xCustomButton1 As xCustomButton
```

#### 5.12.2 程序启动 B4XPage_Created

加载布局并使用自定义视图。

### 5.13 Click 事件例程

```b4x
Sub xCustomButton1_Click
   Log("Clicked")
End Sub
```

### 5.14 创建 b4xlib 库

将类打包为 `.b4xlib` 以便复用。

## 6 XUI xLimitBar

`xLimitBar` 示例展示更复杂的自定义视图：带游标、范围限制和绘图。

### 6.1 事件声明

声明值变化等事件。

### 6.2 Designer 属性

定义颜色、范围、初始值等。

### 6.3 全局变量

包含画布、游标位置、最小/最大值等。

### 6.4 Initialize

保存回调和事件名。

### 6.5 DesignerCreateView

创建内部视图并读取属性。

### 6.6 Base_Resize

尺寸变化时重绘。

### 6.7 AddToParent

支持代码创建。

### 6.8 InitClass / 6.9 InitCursors

初始化状态与游标。

### 6.10 绘制背景和背景线

使用 `B4XCanvas` 绘制。

### 6.11 DrawCursors

绘制游标并刷新。

### 6.12 游标移动

处理触摸事件，更新值并触发事件。

### 6.13 属性

暴露最小值、最大值、当前值等属性。

### 6.14 制作 B4X 库

将 xLimitBar 打包为 `.b4xlib` 供跨平台使用。

> 说明：本章为 Phase 2 初稿，已覆盖 CustomView 的核心结构与两个示例的主流程；原书中的逐步截图和完整源码细节可在后续校订时继续补齐。


## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-000.png)
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)

### 第 5 页
![第 5 页截图](images/img-005-004.png)
![第 5 页截图](images/img-005-005.png)

### 第 8 页
![第 8 页截图](images/img-008-006.png)
![第 8 页截图](images/img-008-007.png)
![第 8 页截图](images/img-008-008.png)
![第 8 页截图](images/img-008-009.png)
![第 8 页截图](images/img-008-010.png)
![第 8 页截图](images/img-008-011.png)

### 第 14 页
![第 14 页截图](images/img-014-012.png)
![第 14 页截图](images/img-014-013.png)

### 第 24 页
![第 24 页截图](images/img-024-014.png)
![第 24 页截图](images/img-024-015.png)

### 第 25 页
![第 25 页截图](images/img-025-016.png)

### 第 26 页
![第 26 页截图](images/img-026-017.png)
![第 26 页截图](images/img-026-018.png)
![第 26 页截图](images/img-026-019.png)
![第 26 页截图](images/img-026-020.png)

### 第 31 页
![第 31 页截图](images/img-031-021.png)
![第 31 页截图](images/img-031-022.png)

### 第 33 页
![第 33 页截图](images/img-033-023.png)
![第 33 页截图](images/img-033-025.png)

### 第 34 页
![第 34 页截图](images/img-034-026.png)
![第 34 页截图](images/img-034-027.png)
![第 34 页截图](images/img-034-028.png)

### 第 36 页
![第 36 页截图](images/img-036-029.png)
![第 36 页截图](images/img-036-030.png)
![第 36 页截图](images/img-036-031.png)
![第 36 页截图](images/img-036-032.png)
![第 36 页截图](images/img-036-033.png)

### 第 38 页
![第 38 页截图](images/img-038-034.png)
![第 38 页截图](images/img-038-035.png)
![第 38 页截图](images/img-038-036.png)

### 第 41 页
![第 41 页截图](images/img-041-037.png)
![第 41 页截图](images/img-041-039.png)

### 第 42 页
![第 42 页截图](images/img-042-040.png)
![第 42 页截图](images/img-042-041.png)
![第 42 页截图](images/img-042-042.png)
![第 42 页截图](images/img-042-043.png)
![第 42 页截图](images/img-042-044.png)
![第 42 页截图](images/img-042-045.png)
![第 42 页截图](images/img-042-046.png)

### 第 43 页
![第 43 页截图](images/img-043-047.png)

### 第 44 页
![第 44 页截图](images/img-044-048.png)

### 第 45 页
![第 45 页截图](images/img-045-049.png)
![第 45 页截图](images/img-045-050.png)
![第 45 页截图](images/img-045-051.png)
![第 45 页截图](images/img-045-052.png)

### 第 48 页
![第 48 页截图](images/img-048-053.png)

### 第 49 页
![第 49 页截图](images/img-049-054.png)

### 第 50 页
![第 50 页截图](images/img-050-055.png)
![第 50 页截图](images/img-050-057.png)

### 第 59 页
![第 59 页截图](images/img-059-059.png)

### 第 62 页
![第 62 页截图](images/img-062-060.png)
![第 62 页截图](images/img-062-062.png)

### 第 63 页
![第 63 页截图](images/img-063-063.png)
![第 63 页截图](images/img-063-064.png)
![第 63 页截图](images/img-063-065.png)
![第 63 页截图](images/img-063-066.png)
![第 63 页截图](images/img-063-067.png)
![第 63 页截图](images/img-063-068.png)

### 第 70 页
![第 70 页截图](images/img-070-069.png)
![第 70 页截图](images/img-070-070.png)

### 第 76 页
![第 76 页截图](images/img-076-071.png)

