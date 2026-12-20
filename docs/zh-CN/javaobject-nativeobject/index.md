---
title: "B4X JavaObject 与 NativeObject"
description: "B4X JavaObject 与 NativeObject（B4X 手册简体中文版）"
source_title: "B4X JavaObject-NativeObject"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XJavaObject_NativeObject.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X JavaObject 与 NativeObject

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X JavaObject / NativeObject](https://www.b4x.com/guides/B4XJavaObject_NativeObject.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言。

B4X 套件支持的平台比任何其他工具都多：

ANDROID | IOS | WINDOWS | MAC | LINUX | ARDUINO | RASPBERRY PI | ESP8266 | 以及更多……

![B4X 平台](images/img-001-000.png)

![B4A](images/img-005-004.png) ![B4i](images/img-005-005.png) ![B4J](images/img-005-006.png) ![B4R](images/img-005-007.png)


- **B4A** — Android

  B4A 是一款 100% 免费的 Android 应用开发工具，包含快速开发任何类型 Android 应用所需的全部功能。

- **B4i** — iOS

  B4i 是用于开发原生 iOS 应用的工具。
  B4i 遵循与 B4A 相同的理念，让你可以复用大部分代码，为 Android 和 iOS 构建应用。

- **B4J** — Java / Windows / Mac / Linux / Raspberry PI

  B4J 是一款 100% 免费的桌面、服务器和物联网（IoT）解决方案开发工具。
  使用 B4J，你可以轻松创建桌面应用（UI）、控制台程序（非 UI）和服务器解决方案。
  编译后的应用可以在 Windows、Mac、Linux 和 ARM 板卡（如 Raspberry Pi）上运行。

- **B4R** — Arduino / ESP8266

  B4R 是一款 100% 免费的原生 Arduino 和 ESP8266 程序开发工具。
  B4R 遵循其他 B4X 工具相同的理念，提供简单而强大的开发工具。
  B4R、B4A、B4J 和 B4i 共同构成物联网（IoT）的最佳开发解决方案。

- **B4XPages**

  B4XPages 是 B4A、B4i 和 B4J 的内部库，用于轻松开发跨平台程序。
  B4XPages 在《B4XPages 跨平台项目》手册中有详细说明。
  即使你只想在一个平台上开发，使用 B4XPages 库也很有价值，因为它能让程序流程更简单，尤其对 B4A 而言。

## 2 总体说明

JavaObject 可用于访问 B4A 或 B4J 中未直接暴露的 Android/Java 对象或属性。
B4A 和 B4J 使用相同的库。

NativeObject 类似于 JavaObject，但用于 B4i。

要使用 JavaObject 或 NativeObject，你应当了解或学习操作系统的构成方式及其工作方式。

本手册的目的不是作为例程百科全书，而是通过示例提供一个“入门点”，帮助你更好地理解如何使用它。

## 3 B4A JavaObject

JavaObject 库的目的与 Reflection（反射）库类似。两个库都允许你基于 Java 反射特性直接调用 Java API。

JavaObject 的设计与 Reflection 库不同，在大多数情况下更易于使用。但是 JavaObject 并不能完全取代 Reflection 库，因为它不支持其所有功能。在很多情况下，你可以同时使用两个库（两者都是轻量级库）。

JavaObject 的方式更“面向对象”。你声明一个 JavaObject 对象，然后用它“包装”其他对象，并提供三个方法：`SetField`、`GetField` 和 `RunMethod`。

JavaObject 变量类似于 Object 变量，但额外提供了反射方法。

注意：

- JavaObject 只能访问公共 (public) 方法和字段（不像 Reflection 库）。
- JavaObject 不包含 Reflection 库中用于访问 Context 等字段的辅助方法。需要这些字段时，可以同时使用两个库。
- JavaObject 实例几乎没有开销。最好创建多个 JavaObject，而不是重复使用单个实例。

### 3.1 B4A JavaObject 方法

#### 3.1.1 CreateEvent

`CreateEvent (Interface As String, EventName As String, DefaultReturnValue As Object)`

创建接口实例并将其绑定到对象。

- `Interface`：完整接口名称。
- `EventName`：事件子程序的前缀。
- `DefaultReturnValue`：如果事件子程序未返回值（例如 Activity 已暂停），则返回该默认值。

B4A 示例：

```b4x
Sub Activity_Create(FirstTime As Boolean)

   Dim btn As Button
   btn.Initialize("")
   Activity.AddView(btn, 0, 0, 200dip, 200dip)
   Dim jo As JavaObject = btn
   Dim e As Object = jo.CreateEvent("android.view.View.OnTouchListener", "btnTouch",
False)
   jo.RunMethod("setOnTouchListener", Array As Object(e))
End Sub
```

事件例程：

```b4x
Sub btnTouch_Event (MethodName As String, Args() As Object) As Object
   Dim MotionEvent As JavaObject = Args(1) 'args(0) is View
   Dim x As Float = MotionEvent.RunMethod("getX", Null)
   Dim y As Float = MotionEvent.RunMethod("getY", Null)
   Log(x & ", " & y)
   Dim Action As Int = MotionEvent.RunMethod("getAction", Null)
   Log("Action = " & Action)
   Return True
End Sub
```

Android 文档：View.OnTouchListener、MotionEvent。

#### 3.1.2 CreateEventFromUI

`CreateEventFromUI (Interface As String, EventName As String, ReturnValue As Object)`

与 `CreateEvent` 类似。事件将被发送到消息队列，然后再处理（类似于 `CallSubDelayed`）。

#### 3.1.3 GetField

`GetField (Field As String)`

获取指定字段的值。

#### 3.1.4 GetFieldJO

`GetFieldJO (Field As String)`

与 `GetField` 类似，但返回 `JavaObject` 而不是 `Object`。

#### 3.1.5 InitializeArray

`InitializeArray (ClassName As String, Values As Object())`

创建具有指定类和数值的数组。

返回 `JavaObject`。

#### 3.1.6 InitializeContext

仅 B4A 可用。
使用当前上下文（当前 Activity 或 Service）初始化对象。

返回 `JavaObject`。

#### 3.1.7 InitializeNewInstance

`InitializeNewInstance (ClassName As String, Params As Object())`

创建指定类的新实例。

- `ClassName`：完整类名。
- `Params`：传递给构造函数的对象数组（或 `Null`）。

返回 `JavaObject`。

#### 3.1.8 InitializeStatic

`InitializeStatic (ClassName As String)`

初始化对象。该对象将包装指定类（用于静态访问）。

- `ClassName`：完整类名。

返回 `JavaObject`。

#### 3.1.9 IsInitialized

返回 `Boolean`。

#### 3.1.10 RunMethod

`RunMethod (MethodName As String, Params As Object())`

运行指定方法并返回方法返回值。

- `MethodName`：区分大小写的方法名。
- `Params`：方法参数（或 `Null`）。

返回 `Object`。

B4A 示例：获取并设置 Label 的内边距 (padding)。

```b4x
Private joLabel1 As JavaObject = Label1      'wrap the Label object
Log("Label1 Left padding = " & joLabel1.RunMethod("getPaddingLeft", Null))
Log("Label1 Top padding = " & joLabel1.RunMethod("getPaddingTop", Null))
Log("Label1 Right padding = " & joLabel1.RunMethod("getPaddingRight", Null))
Log("Label1 Bottom padding = " & joLabel1.RunMethod("getPaddingBottom", Null))

joLabel1.RunMethod("setPadding", Array As Object(10dip, 10dip, 10dip, 10dip))
```


![RunMethod 文档示例](images/img-011-011.png)
Android 文档：View。
不要害怕！这是一个很大的章节！要查看 padding 方法，需要向下滚动很深。

#### 3.1.11 RunMethodJO

`RunMethodJO (MethodName As String, Params As Object())`

与 `RunMethod` 类似，但返回 `JavaObject` 而不是 `Object`。

#### 3.1.12 SetField

`SetField (FieldName As String, Value As Object)`

设置指定字段的值。

### 3.2 如何使用

下面以给 View 添加 `Ellipsize` 属性为例。该属性在 B4A 中已实现，但 `MARQUEE` 模式（允许在 TextView 中滚动文本）未直接暴露。

首先，需要查看 Android 文档。

![Android 文档搜索](images/img-008-008.png)

在右上角的搜索框中输入 `ellipsize`。

![搜索 ellipsize](images/img-008-009.png)

第一个搜索结果：

点击 `TextView` 链接。


![Android 文档（Ellipsize）](images/img-013-012.png)
在 `Public methods`（公共方法）下可以找到该类的所有公共方法。

这是一个很大的章节！

向下滚动，直到找到 `setEllipsize`。

![setEllipsize 文档](images/img-011-010.png)


![setEllipsize 说明](images/img-013-014.png)
从文档中可以看到，需要设置 `setSingleLine`，并且必须添加一个参数。点击 `TextUtils.TruncateAt` 可以看到可用参数。


![TextUtils.TruncateAt](images/img-013-015.png)

![Ellipsize 方法说明](images/img-013-016.png)

![Ellipsize 参数](images/img-013-017.png)
示例代码（ellipsize MARQUEE）：

```b4x
Private lblTest As Label

Private jo = TextView As JavaObject
jo.RunMethod("setSingleLine", Array As Object(True))
jo.RunMethod("setEllipsize", Array As Object("MARQUEE"))
jo.RunMethod("setSelected", Array As Object(True)) ' needed for MARQUEE
```

通用例程：

```b4x
'Sets the Ellipsizing of a TextView (Label, EditText)
'original text 'This is a test text'
'Mode can be
'"START"     ... This is a te
'"MIDDLE"    This is ... text
'"END"       This is a tes...
'"MARQUEE"   This is a test t   scrolling text
Sub setEllipsize(TextView As Label, Mode As String)
   Dim jo = TextView As JavaObject
   jo.RunMethod("setSingleLine", Array As Object(True))
   jo.RunMethod("setEllipsize", Array As Object(Mode))
   jo.RunMethod("setSelected", Array As Object(True)) ' needed for MARQUEE
End Sub
```

要禁用 Ellipsize 属性，请使用：

```b4x
jo.RunMethod("setEllipsize", Null)
```

你也可以限制滚动次数：

```b4x
jo.RunMethod("setMarqueeRepeatLimit", Array As Object(Limit))
```

要熟练掌握这些用法，需要大量探索和测试。

### 3.3 B4A 示例

以下部分示例来自论坛中的 View Utils 等线程。

#### 3.3.1 获取 B4A Context

这两个例程配合使用。

##### 3.3.1.1 GetBA

```b4x
Sub GetBA As JavaObject
    Dim jo As JavaObject
    Dim cls As String = Me
    cls = cls.SubString("class ".Length)
    jo.InitializeStatic(cls)
    Return jo.GetFieldJO("processBA")
End Sub
```

##### 3.3.1.2 GetContext

```b4x
Sub GetContext As JavaObject
    Return GetBA.GetField("context")
End Sub
```

#### 3.3.2 屏幕英寸密度

获取两个方向上每英寸的像素数。
要得到每毫米的像素数，请将 `xdpi` 和 `ydpi` 除以 25.4。

```b4x
Private jo As JavaObject
Private xdpi, ydpi As Double
jo = Root
jo = jo.RunMethodJO("getResources", Null)
jo = jo.RunMethodJO("getDisplayMetrics", Null)
xdpi = jo.GetField("xdpi")
ydpi = jo.GetField("ydpi")
```

简写形式：

```b4x
Private jo As JavaObject
Private xdpi, ydpi As Double
jo = Root
jo = jo.RunMethodJO("getResources", Null).RunMethodJO("getDisplayMetrics", Null)
xdpi = jo.GetField("xdpi")
ydpi = jo.GetField("ydpi")
```

#### 3.3.3 ViewUtils

这些方法与 View 有关，已发布在论坛。

##### 3.3.3.1 getParent

此属性已在 B4A 中加入。

```b4x
'Returns the parent view of the given view
Sub getParent(v As View) As View
    Dim jo = v As JavaObject
    Return jo.RunMethod("getParent", Null)
End Sub
```

##### 3.3.3.2 getRootView

```b4x
'Returns the root view of the given view, it's mainly the Activity
Sub getRootView(v As View) As View
    Dim jo = v As JavaObject
    Return jo.RunMethod("getRootView", Null)
End Sub
```

##### 3.3.3.3 setRotation

```b4x
'Sets the rotation angle of the given view
'v = view
'Angle = rotation angle in degrees
Sub setRotation(v As View, Angle As Float)
    Dim jo = v As JavaObject
    jo.RunMethod("setRotation", Array As Object(Angle))
End Sub
```

##### 3.3.3.4 setRotationX

```b4x
'Sets the rotation angle around the X axis of the given view
'v = view
'Angle = rotation angle in degrees
Sub setRotationX(v As View, Angle As Float)
    Dim jo = v As JavaObject
    jo.RunMethod("setRotationX", Array As Object(Angle))
End Sub
```

##### 3.3.3.5 setRotationY

```b4x
'Sets the rotation angle around the Y axis of the given view
'v = view
'Angle = rotation angle in degrees
Sub setRotationY(v As View, Angle As Float)
    Dim jo = v As JavaObject
    jo.RunMethod("setRotationY", Array As Object(Angle))
End Sub
```

##### 3.3.3.6 setPivotX

```b4x
'Sets the X pivot point of the given view
'v = view
'X = X coordinate of the pivot in pixels
'reference upper left corner, default pivot middle of the view
Sub setPivotX(v As View, X As Float)
    Dim jo = v As JavaObject
    jo.RunMethod("setPivotX", Array As Object(X))
End Sub
```

##### 3.3.3.7 getPivotX

```b4x
'Gets the X pivot point of the given view
Sub getPivotX(v As View) As Float
    Dim jo = v As JavaObject
    Return jo.RunMethod("getPivotX", Null)
End Sub
```

##### 3.3.3.8 setPivotY

```b4x
'Sets the Y pivot point of the given view
'v = view
'Y = Y coordinate of the pivot in pixels
'reference upper left corner, default pivot middle of the view
Sub setPivotY(v As View, Y As Float)
    Dim jo = v As JavaObject
    jo.RunMethod("setPivotY", Array As Object(Y))
End Sub
```

##### 3.3.3.9 getPivotY

```b4x
'Gets the Y pivot point of the given view
Sub getPivotY(v As View) As Float
    Dim jo = v As JavaObject
    Return jo.RunMethod("getPivotY", Null)
End Sub
```

#### 3.3.4 EditText Utils

这些方法与 EditText 视图有关，来自论坛 EditText Utils。
下面的方法也可以不封装成子程序，直接使用，例如：

```b4x
Dim jo = edt As JavaObject

jo.RunMethod("setTextIsSelectable", Array As Object(True))
jo.RunMethod("setCursorVisible", Array As Object(True))
jo.RunMethod("setSelection", Array As Object(5, 10))
```

##### 3.3.4.1 setCursorVisible

```b4x
'Sets the cursor visible or hides it
Sub setCursorVisible(edt As EditText, Visible As Boolean)
    Dim jo = edt As JavaObject
    jo.RunMethod("setCursorVisible", Array As Object(Visible))
End Sub
```

##### 3.3.4.2 setTextIsSelectable

```b4x
'Sets the text selectable or not selectable
Sub setTextIsSelectable(edt As EditText, Selectable As Boolean)
    Dim jo = edt As JavaObject
    jo.RunMethod("setTextIsSelectable", Array As Object(Selectable))
End Sub
```

##### 3.3.4.3 setSelection

```b4x
'Selects the text between the two indexes.
Sub setSelection(edt As EditText, StartIndex As Int, EndIndex As Int)
    Dim jo = edt As JavaObject
    jo.RunMethod("setSelection", Array As Object(StartIndex, EndIndex))
End Sub
```

##### 3.3.4.4 getSelectionStart

```b4x
'Gets the selection start index
Sub getSelectionStart(edt As EditText) As Int
    Dim jo = edt As JavaObject
    Return jo.RunMethod("getSelectionStart", Null)
End Sub
```

##### 3.3.4.5 getSelectionEnd

```b4x
'Gets the selection end index
Sub getSelectionEnd(edt As EditText) As Int
    Dim jo = edt As JavaObject
    Return jo.RunMethod("getSelectionEnd", Null)
End Sub
```

##### 3.3.4.6 getLineHeight

```b4x
'Gets the line height
Sub getLineHeight(edt As EditText) As Int
   Dim jo = edt As JavaObject
   Return jo.RunMethod("getLineHeight", Null)
End Sub
```

##### 3.3.4.7 getLineCount

```b4x
'Gets the line count
Sub getLineCount(edt As EditText) As Int
   Dim jo = edt As JavaObject
   Return jo.RunMethod("getLineCount", Null)
End Sub
```

##### 3.3.4.8 getHighLightColor / setHighLightColor

```b4x
'Sets the highlight color
Sub setHighLightColor(edt As EditText, Color As Int)
   Private joEdt = edt As JavaObject
   joEdt.RunMethod("setHighlightColor", Array(Color))
End Sub

'Gets the highlight color
Sub getHighLightColor(edt As EditText) As Int
   Private joEdt = edt As JavaObject
   Return joEdt.RunMethod("getHighlightColor", Null)
End Sub
```

##### 3.3.4.9 GetXYCursor

```b4x
'gets the x and y coordinates, in pixels, of the cursor in an EditText view
'the Y coordinate is at the base line, on top or on bottom of the line
'retuens an array of Ints
'X = xy(0) and Y = xy(1)
'the reference is the top left corner of the EditText
'YPosition can be "BaseLine", "TopOfLine", "BottomOfLine"
Private Sub GetXYCursor(edt As EditText, YPosition As String) As Int()
   Private joEditText, joLayout As JavaObject
   Private PaddingLeft, PaddingTop, ScrollY, Pos, Line, LineBaseline, LineTop,
LineBottom As Int
   Private xy(2) As Int

  joEditText = edt
  PaddingLeft = joEditText.RunMethod("getPaddingLeft", Null)
  PaddingTop = joEditText.RunMethod("getPaddingTop", Null)
  ScrollY = joEditText.RunMethod("getScrollY", Null)
' pos = edt.SelectionStart
  Pos = joEditText.RunMethod("getSelectionStart", Null)
  joLayout = joEditText.RunMethod("getLayout", Null)
  Line = joLayout.RunMethod("getLineForOffset", Array As Object(Pos)) 'line numbsr
  LineBaseline = joLayout.RunMethod("getLineBaseline", Array As Object(Line))
  LineTop = joLayout.RunMethod("getLineTop", Array As Object(Line))
  LineBottom = joLayout.RunMethod("getLineBottom", Array As Object(Line))

   xy(0) = joLayout.RunMethod("getPrimaryHorizontal", Array As Object(Pos)) +
PaddingLeft ' X coordinate
   Select Case YPosition
      Case "BaseLine"
         xy(1) = LineBaseline + PaddingTop - ScrollY 'base line   Y coordinate
      Case "TopOfLine"
         xy(1) = LineTop + PaddingTop - ScrollY      'top of the line   Y coordinate
      Case "BottomOfLine"
         xy(1) = LineBottom + PaddingTop - ScrollY 'text bottom line
   End Select
   Return xy
End Sub
```

#### 3.3.5 Label Utils

论坛中的 LabelUtils 示例。

以下方法也可以不封装为子程序，直接使用：

```b4x
Private jobj As JavaObject
Private lblTest As Label
'
'
jobj = lblTest
jobj.RunMethod("setLines", Array As Object(2))
jobj.RunMethod("setEllipsize", Array As Object("END"))
```

##### 3.3.5.1 setEllipsize

此属性已在 B4A 中加入。

```b4x
'Sets the Ellipsizing of a TextView (Label, EditText)
' Mode can be
'    original text 'This is a test text'
'"START"          ... This is a te
'"MIDDLE"        This is ... text
'"END"             This is a tes...
'"MARQUEE      This is a test t
Sub setEllipsize(TextView As Label, Mode As String)
    Dim jo = TextView As JavaObject
    jo.RunMethod("setSingleLine", Array As Object(True))
    jo.RunMethod("setEllipsize", Array As Object(Mode))
    jo.RunMethod("setSelected", Array As Object(True)) ' needed for MARQUEE
End Sub
```

##### 3.3.5.2 resetEllipsize

```b4x
'Removes the Ellipsizing of a TextView (Label, EditText)
Sub resetEllipsize(TextView As Label)
    Dim jo = TextView As JavaObject
    jo.RunMethod("setSingleLine", Array As Object(False))
End Sub
```

##### 3.3.5.3 setSingleLIne

```b4x
'Sets the TextView to single line
Sub setSingleLine(TextView As Label, SingleLine As Boolean)
    Dim jo = TextView As JavaObject
    jo.RunMethod("setSingleLine", Array As Object(SingleLine))
End Sub
```


![setLines 示例](images/img-023-023.png)
##### 3.3.5.4 setLines

```b4x
'Limits the line number to the given value
Sub setLines(TextView As Label, LineNumber As Int)
    Dim jo = TextView As JavaObject
    jo.RunMethod("setLines", Array As Object(LineNumber))
End Sub
```

##### 3.3.5.5 setMarqueeRepeat

```b4x
'Sets the Marquee repeat limit
' default is three times
' set -1 for repeat indefinitely
Sub setMarqueeRepeatLimit(TextView As Label, Limit As Int)
    Dim jo = TextView As JavaObject
    jo.RunMethod("setMarqueeRepeatLimit", Array As Object(Limit))
End Sub
```

##### 3.3.5.6 停止或启用水平滚动

```b4x
jobj.RunMethod("setHorizontallyScrolling", Array As Object(False))
'or
jobj.RunMethod("setHorizontallyScrolling", Array As Object(True))
```

##### 3.3.5.7 setShadowLayer

```b4x
'Adds a shadow to a text
'lbl = the view to add a shadow, can be and EditText or a Label
'Radius = parameter for blur, radius = 1 no blur, the bigger radius the more blur
'dx = horizontal offset of the shadow in pixels
'dy = vertical offset of the shadow in pixels
'Color = shadow color
Sub setShadowLayer(lbl As View, Radius As Float, dx As Float, dy As Float, Color As Int)
    Dim jo = lbl As JavaObject
    jo.RunMethod("setShadowLayer", Array(Radius, dx, dy , Color))
End Sub
```


![B4J JavaObject](images/img-024-024.png)
## 4 B4J JavaObject

### 4.1 B4J JavaObject 方法

#### 4.1.1 CreateEvent

`CreateEvent (Interface As String, EventName As String, DefaultReturnValue As Object)`

创建接口实例并将其绑定到对象。

- `Interface`：完整接口名称。
- `EventName`：事件子程序的前缀。
- `DefaultReturnValue`：如果事件子程序未返回值，则返回该默认值。

（用法与 B4A 类似；请参考对应平台的 Java/Android 文档与事件签名。）

#### 4.1.2 CreateEventFromUI

`CreateEventFromUI (Interface As String, EventName As String, ReturnValue As Object)`

与 `CreateEvent` 类似。事件将被发送到消息队列，然后再处理（类似于 `CallSubDelayed`）。

#### 4.1.3 GetField

`GetField (Field As String)` — 获取指定字段的值。

#### 4.1.4 GetFieldJO

`GetFieldJO (Field As String)` — 与 `GetField` 类似，但返回 `JavaObject`。

#### 4.1.5 InitializeArray

`InitializeArray (ClassName As String, Values As Object())` — 创建具有指定类和数值的数组，返回 `JavaObject`。

#### 4.1.6 InitializeContext

仅 B4A 可用（在 B4A 中使用当前 Activity 或 Service 上下文初始化对象）。

#### 4.1.7 InitializeNewInstance

`InitializeNewInstance (ClassName As String, Params As Object())` — 创建指定类的新实例。返回 `JavaObject`。

#### 4.1.8 InitializeStatic

`InitializeStatic (ClassName As String)` — 包装指定类以进行静态访问。返回 `JavaObject`。

#### 4.1.9 IsInitialized

返回 `Boolean`。

#### 4.1.10 RunMethod

`RunMethod (MethodName As String, Params As Object())` — 运行指定方法并返回结果。

#### 4.1.11 RunMethodJO

`RunMethodJO (MethodName As String, Params As Object())` — 与 `RunMethod` 类似，但返回 `JavaObject`。

#### 4.1.12 SetField

`SetField (FieldName As String, Value As Object)` — 设置指定字段的值。


![Java 文档](images/img-025-025.png)
### 4.2 如何使用

你需要查看 Java 文档。

在左上角可以找到所有包 (Packages)，其下方是所有类 (Classes)。

### 4.3 B4J 示例

相关论坛示例：

- <https://www.b4x.com/android/forum/threads/google-map-with-custom-style.84894/#content>
- <https://www.b4x.com/android/forum/threads/jgauges.70538/#content>
- <https://www.b4x.com/android/forum/threads/excel-charts-and-templates-with-jpoi-library.57689/#content>
- <https://www.b4x.com/android/forum/threads/class-textflow-similar-to-b4a-b4i-richstring.61237/#content>
- <https://www.b4x.com/android/forum/threads/jcanvasext-extends-canvas-methods.86407/#content>
- <https://www.b4x.com/android/forum/threads/using-javaobject-and-javafx-linechart.34777/#content>

#### 4.3.1 setMouseTransparent

允许鼠标事件传递到下层节点。

在 B4J 中，当一个节点（例如 Pane）覆盖其他节点时，鼠标事件不会传递给下层节点。
这与 B4i 相同，在 B4A 中则相反。
在 B4i 中可以使用 `UserInteractionEnabled` 属性。
在 B4J 中可以使用以下代码允许鼠标事件传递到下层节点：

```b4x
Private jo = MyNode As JavaObject
jo.RunMethod("setMouseTransparent", Array As Object(True))
```

默认值为 `False`。

#### 4.3.2 setTextAlignment

标准的 `Alignment` 属性在多行标签中不能正确工作，它会基于第一行对齐内容。
可以改用以下代码：

```b4x
Dim jo As JavaObject = Label1
jo.RunMethod("setTextAlignment", Array("CENTER"))
```

#### 4.3.3 Graphics jCanvasExt

jCanvasExt 类可在论坛中找到：
<https://www.b4x.com/android/forum/threads/jcanvasext-extends-canvas-methods.86407/#content>

Java 文档：

<https://docs.oracle.com/javase/8/javafx/api/javafx/scene/canvas/GraphicsContext.html>

#### 4.3.4 GoogleMaps

GoogleMaps 库基于开源项目 GMapsFX。
其底层使用带有 Google Maps JavaScript API V3 的 JavaFX WebView。

库文档：

- <https://www.b4x.com/android/forum/threads/googlemapsdemo.91906/#content>
- <https://www.b4x.com/android/forum/threads/class-googlemapsextra.56871/#content>


![B4i NativeObject](images/img-028-026.png)
## 5 B4i NativeObject

### 5.1 B4i NativeObject 方法

#### 5.1.1 ArrayFromEdgeInsets

`ArrayFromEdgeInsets (EdgeInsets As NSData*)` — 将 `UIEdgeInsets` 转换为包含 Left、Top、Right、Bottom 值的数组。返回 `Float()`。

#### 5.1.2 ArrayFromPoint

`ArrayFromPoint(Point As NSData*)` — 将 `CGPoint` 转换为包含 X、Y 值的数组。返回 `Float()`。

#### 5.1.3 ArrayFromRange

`ArrayFromRange (Range As NSData*)` — 将 `NSRange` 转换为包含 location 和 length 的数组。返回 `Int()`。

#### 5.1.4 ArrayFromRect

`ArrayFromRect (Rect As NSData*)` — 将 `CGRect` 转换为数组（X、Y、Width、Height）。返回 `Float()`。

#### 5.1.5 ArrayFromSize

`ArrayFromSize (Size As NSData*)` — 将 `CGSize` 转换为数组（Width、Height）。返回 `Float()`。

#### 5.1.6 ArrayToNSData

`ArrayToNSData (Values() As Object)` — 将 B4X 数组转换为 `NSData`（用于传递原生结构/数组）。返回 `NSData*`。

#### 5.1.7 AsBoolean

`AsBoolean` — 将当前对象作为布尔值返回。

#### 5.1.8 AsNumber

`AsNumber` — 将当前对象作为数字返回。

#### 5.1.9 AsString

`AsString` — 将当前对象作为字符串返回。

#### 5.1.10 ColorToUIColor

`ColorToUIColor (Color As Int)` — 将 B4i 颜色转换为 `UIColor`。返回 `Object`。

#### 5.1.11 CreateBlock

`CreateBlock (SubName As String, NumberOfParameters As Int, Delayed As Boolean)` — 创建一个可传递给原生 API 的 block。返回 `Object`。

#### 5.1.12 GetField

`GetField (Field As String)` — 获取字段值。

#### 5.1.13 Initialize

`Initialize (ClassName As String)` — 初始化并包装指定类/对象。

#### 5.1.14 IsInitialized

返回 `Boolean`。

#### 5.1.15 MakeEdgeInsets

`MakeEdgeInsets (Left As Float, Top As Float, Right As Float, Bottom As Float)` — 创建 `UIEdgeInsets`。返回 `Object`。

#### 5.1.16 MakePoint

`MakePoint (X As Float, Y As Float)` — 创建 `CGPoint`。返回 `Object`。

#### 5.1.17 MakeRange

`MakeRange (Location As Int, Length As Int)` — 创建 `NSRange`。返回 `Object`。

#### 5.1.18 MakeRect

`MakeRect (X As Float, Y As Float, Width As Float, Height As Float)` — 创建 `CGRect`。返回 `Object`。

#### 5.1.19 MakeSize

`MakeSize (Width As Float, Height As Float)` — 创建 `CGSize`。返回 `Object`。

#### 5.1.20 NSDataToArray

`NSDataToArray (Data As NSData*)` — 将 `NSData` 转换为 B4X 数组。

#### 5.1.21 RunMethod

`RunMethod (Method As String, Params() As Object)` — 运行方法。

#### 5.1.22 RunMethodWithBlocks

`RunMethodWithBlocks (Method As String, Params() As Object)` — 运行带 block 参数的方法。

#### 5.1.23 SetField

`SetField (Field As String, Value As Object)` — 设置字段值。

#### 5.1.24 Tag

`Tag As Object` — 用于存储附加数据的标签属性。

#### 5.1.25 UIColorToColor

`UIColorToColor (UIColor As Object)` — 将 `UIColor` 转换为 B4i 颜色。返回 `Int`。

### 5.2 如何使用

与 JavaObject 类似，NativeObject 用于访问 B4i 中未直接暴露的 iOS 原生 API。你需要查阅 Apple/iOS 文档，了解目标类、方法和属性名称，然后通过 `RunMethod`、`GetField`、`SetField` 等进行调用。


![NativeObject 示例](images/img-028-027.png)
### 5.3 B4i 示例

#### 5.3.1 设置按钮文本颜色

```b4x
Private Sub SetButtonTextColor(btn As Button, State As Int, Color As Int)
   Dim no As NativeObject = btn
   Dim col As Int = no.ColorToUIColor(Color)
   no.RunMethod("setTitleColor:forState:", Array(col, State))
End Sub
```

#### 5.3.2 隐藏状态栏

```b4x
Private Sub HideStatusBar
   Dim no As NativeObject = Main
   no.GetField("application").RunMethod("setStatusBarHidden:animated:", Array(True, True))
End Sub
```

#### 5.3.3 将状态栏设置为浅色主题

```b4x
Private Sub SetStatusBarLight
   Dim no As NativeObject = Main
   no.GetField("application").RunMethod("setStatusBarStyle:", Array(1))
End Sub
```

#### 5.3.4 检查状态栏状态

```b4x
Private Sub IsStatusBarHidden As Boolean
   Dim no As NativeObject = Main
   Return no.GetField("application").RunMethod("isStatusBarHidden", Null).AsBoolean
End Sub
```

#### 5.3.5 获取边框属性

```b4x
Private Sub GetBorderWidth(v As View) As Float
   Dim no As NativeObject = v
   Return no.GetField("layer").GetField("borderWidth").AsNumber
End Sub
```

#### 5.3.6 获取当前设备语言

```b4x
Private Sub GetCurrentLanguage As String
   Dim no As NativeObject
   no = no.Initialize("NSLocale").RunMethod("preferredLanguages", Null)
   Return no.RunMethod("objectAtIndex:", Array(0)).AsString
End Sub
```

#### 5.3.7 设置导航栏文本颜色

```b4x
Private Sub SetNavigationBarTextColor(Color As Int)
   Dim no As NativeObject = NavControl
   Dim attr As NativeObject
   attr = attr.Initialize("NSMutableDictionary")
   attr.RunMethod("setObject:forKey:", Array(no.ColorToUIColor(Color), "NSColor"))
   no.GetField("navigationBar").SetField("titleTextAttributes", attr)
End Sub
```


### 5.4 原文补充截图

以下截图来自原书对应章节，供对照参考：

![原文截图](images/img-001-001.png)

![原文截图](images/img-001-002.png)

![原文截图](images/img-014-018.png)

![原文截图](images/img-014-019.png)

![原文截图](images/img-014-020.png)

![原文截图](images/img-014-021.png)

![原文截图](images/img-015-022.png)

![原文截图](images/img-030-028.png)

![原文截图](images/img-030-030.png)

![原文截图](images/img-030-031.png)
