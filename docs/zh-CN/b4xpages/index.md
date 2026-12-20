---
title: "B4XPages 跨平台项目"
description: "B4XPages 跨平台项目（B4X 手册简体中文版）"
source_title: "B4XPages - Cross Platform"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4XPages 跨平台项目

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4XPages - Cross Platform](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言。

B4X 套件支持的平台比任何其他工具都多：

ANDROID | IOS | WINDOWS | MAC | LINUX | ARDUINO | RASPBERRY PI | ESP8266 | 以及更多……

![B4X 平台](images/img-001-000.png)

- **B4A** — Android
- **B4i** — iOS
- **B4J** — Java / Windows / Mac / Linux / Raspberry PI
- **B4R** — Arduino / ESP8266
- **B4XPages** — 用于在 B4A、B4i 和 B4J 之间开发跨平台项目的内部库。

## 2 第一步

本指南展示了为 B4A、B4i 和 B4J 开发跨平台项目的最佳实践，目标是尽可能复用相同代码。

跨平台项目是什么意思？
主要目标是让三个平台的大部分代码保持一致。

为了开发跨平台项目，应遵循一些简单的“规则”：

1. 使用 B4XPages 跨平台框架来管理页面。
2. 尽可能使用标准 XUI 库中的 B4XViews。
   它们是平台特定标准视图的超集。
3. 尽可能使用 XUI Views 库中的视图。
   这些是跨平台自定义视图 (CustomView)。
4. 尽可能使用 XUI CustomViews。
5. 当你添加公共模块时：
   - a. 如果是项目的新模块，将其复制到父文件夹。
   - b. 如果已在父文件夹中，使用相对路径链接它。
   - c. 对于可用于其他项目的模块，使用绝对路径链接。
   - d. 不要复制到项目文件夹中，除非它是平台专用模块。

这样，当你修改某个公共模块并保存时，其他 IDE 中的代码会自动更新。

你应该在一开始就决定要使用哪些平台。
即使只做单平台项目，遵循上述简单规则也很有价值。因为 B4XViews 具有一些对应平台视图未直接暴露的属性，而且它们是跨平台的。

开发时，我更喜欢先从 B4J 开始（测试不需要设备），然后再适配其他平台。

### 2.1 AdditionalLibraries 文件夹结构

如果尚未设置，建议按如下方式组织 AdditionalLibraries 文件夹结构：

- 每个平台一个子文件夹：B4A、B4i、B4J、B4R。
- 另一个 `B4X` 文件夹用于 B4X 库（`xxx.b4xlib` 文件）。
- 可在 `B4X` 子文件夹中添加 `Snippet` 文件夹，用于代码片段。

当你安装新版 B4X 平台时，所有标准库会自动更新，但附加库不会被包含在内。使用专门的附加库文件夹的好处是，安装新版本时不需要重新处理这些库。

IDE 启动时，会先在 B4X 平台的 `Libraries` 文件夹中查找可用库，然后再在附加库文件夹中查找。

要设置附加库文件夹，请在 IDE 菜单中点击 `Tools`（工具）> `Configure Paths`（配置路径）。

在我的系统中，我还添加了 `B4XlibXMLFiles` 文件夹用于 XML 帮助文件。
标准库和附加库都有 XML 文件，但 B4X 库没有。

如果你使用 B4X Help Viewer，并且有这些帮助文件可用，就会希望拥有它们。B4X Help Viewer 在《B4X 帮助工具》手册中说明。

要从 b4xlib 库生成 XML 文件，可以使用 Erel 编写的这个工具：
[Tool] b4xlib - XML generation。

`#Region Shared Files` 块用于在编译期间将共享文件复制到各平台的 `Files` 文件夹。

```b4x
#Region Shared Files
#CustomBuildAction: folders ready, %WINDIR%\System32\Robocopy.exe,"..\..\Shared Files" "..\Files"
'Ctrl + click to sync files: ide://run?file=%WINDIR%\System32\Robocopy.exe&args=..\..\Shared+Files&args=..\Files&FilesSync=True
#End Region

'Ctrl + click to export as zip: ide://run?File=%B4X%\Zipper.jar&Args=Project.zip

Sub Class_Globals
   Private Root As B4XView
   Private xui As XUI
End Sub

Public Sub Initialize

End Sub

'This event will be called once, before the page becomes visible.
Private Sub B4XPage_Created (Root1 As B4XView)
   Root = Root1
   Root.LoadLayout("MainPage")
End Sub

'You can see the list of page related events in the B4XPagesManager object. The event name is B4XPage.

Sub Button1_Click
   xui.MsgboxAsync("Hello world!", "B4X")
End Sub
```

建议添加在章节“从其他平台启动 IDE”中描述的三行代码，方便在不同 IDE 间切换。

### 3.6.1 B4XPage 事件

B4XPagesManager 对象中可以看到与页面相关的事件列表。事件名统一为 `B4XPage` 前缀。

常用事件包括：

- `B4XPage_Created (Root1 As B4XView)`：页面创建时调用一次，在页面可见之前。
- `B4XPage_Appear`：页面即将显示时调用。
- `B4XPage_Disappear`：页面即将隐藏时调用。
- `B4XPage_Background`：应用进入后台时调用。
- `B4XPage_Foreground`：应用回到前台时调用。
- `B4XPage_Resize (Width As Int, Height As Int)`：页面尺寸改变时调用。
- `B4XPage_CloseRequest As ResumableSub`：页面请求关闭时调用（可用于拦截返回/关闭）。

#### 3.6.1.1 B4XPage_CloseRequest

`B4XPage_CloseRequest` 是一个 `ResumableSub`，可以返回 `True` 或 `False` 来决定是否允许关闭。

示例：

```b4x
Private Sub B4XPage_CloseRequest As ResumableSub
   Dim sf As Object = xui.Msgbox2Async("Exit?", "Title", "Yes", "Cancel", "No", Null)
   Wait For (sf) Msgbox_Result (Result As Int)
   If Result = xui.DialogResponse_Positive Then
      Return True
   End If
   Return False
End Sub
```

### 3.6.2 B4XPage 方法

常用方法（通过 `B4XPages` 对象访问）：

- `AddPage (Id As String, B4XPage As Object)`：添加新页面。

```b4x
Private Page1 As B4XPage1
Page1.Initialize
B4XPages.AddPage("Page 1", Page1)
```

  每个页面用一个不区分大小写的字符串 ID 标识（如 `"Page 1"`）。主页面 ID 为 `"MainPage"`。

- `ShowPage (Id As String)`：显示页面。若页面已在栈中：
  - B4A：页面会移动到栈顶。
  - B4i：该页面之上的页面会被移除。
  - B4J：不相关（可同时显示多个页面）。

- `ClosePage (B4XPage As Object)`：关闭页面（页面不会被销毁）。在当前页面中可使用 `Me`。在 B4i 中只能关闭顶部页面。

```b4x
B4XPages.ClosePage(Me)
```

- `SetTitle (B4XPage As Object, Title As Object)`：设置页面标题（B4A 中可用 `CSBuilder`）。第一个参数是页面对象，不是页面 ID。

```b4x
B4XPages.SetTitle(Me, "My title")
```

- `GetPage (Id As String) As Object`：返回页面实例，应转换为正确类型。

```b4x
Private Page2 As B4XPage2 = B4XPages.GetPage("Page 2")
B4XPages.SetTitle(Page2, "This is page 2")
```

- `GetPageId (B4XPage As Object) As String`：根据页面对象返回页面 ID。

```b4x
Private Page3ID As String = B4XPages.GetPageId(Page3)
```

- `MainPage`：主页面对象。

### 3.6.3 从其他平台启动 IDE

可在 `B4XMainPage` 顶部加入以下注释链接（Ctrl + 点击打开对应 IDE）：

```b4x
'B4A ide://run?file=%WINDIR%\System32\cmd.exe&Args=/c&Args=start&Args=..\..\B4A\%PROJECT_NAME%.b4a
'B4i ide://run?file=%WINDIR%\System32\cmd.exe&Args=/c&Args=start&Args=..\..\B4i\%PROJECT_NAME%.b4i
'B4J ide://run?file=%WINDIR%\System32\cmd.exe&Args=/c&Args=start&Args=..\..\B4J\%PROJECT_NAME%.b4j
```

`%PROJECT_NAME%` 是保留关键字，表示当前项目名。

### 3.6.4 生成项目 zip 文件

可使用以下链接导出 zip：

```b4x
'Ctrl + click to export as zip: ide://run?File=%B4X%\Zipper.jar&Args=\%PROJECT_NAME%.zip
```

## 4 B4A / B4i / B4J / XUI 兼容性

跨平台项目应优先使用 XUI 视图与跨平台自定义视图。下表列出常见对应关系：

| B4J | B4A | B4i | XUI | CustomView |
| --- | --- | --- | --- | --- |
| Button | Button | Button | B4XView | --- |
| Canvas | Canvas | Canvas | B4XCanvas | --- |
| CheckBox | CheckBox | Switch | --- | B4XSwitch |
| ComboBox | Spinner | Picker | --- | B4XComboBox |
| ImageView | ImageView | ImageView | B4XView | --- |
| Image | Bitmap | Bitmap | B4XBitmap | --- |
| Label | Label | Label | B4XView | --- |
| ListView | ListView | --- | --- | xCustomListView |
| Pane | Panel | Panel | B4XView | --- |
| ProgressBar | ProgressBar | ProgressView | B4XView | --- |
| ScrollPane | ScrollView/HorizontalScrollView | ScrollView | B4XView | --- |
| Slider | SeekBar | Slider | --- | B4XSeekbar |
| TextField | EditText | TextField | B4XView | --- |
| WebView | WebView | WebView | --- | --- |

说明：`xCustomListView` 是标准库；`B4XSwitch`、`B4XComboBox`、`B4XSeekbar` 在 `XUI Views.b4xlib` 中。

## 5 复制布局与移动视图

### 5.1 复制布局

可以在平台之间复制布局。可复制的视图类型包括：CheckBox/Switch、Button、Label、Panel/Pane、ToggleButton、SeekBar/Slider、Spinner/ComboBox/ChoiceBox（B4A/B4i）、ImageView、ProgressBar/ProgressView/ProgressIndicator、RadioButton、EditText/TextView/TextField/TextArea、WebView、Custom Views。

操作方式：在一个平台的 Designer 中选择视图并复制，然后粘贴到另一个平台的 Designer。可能需要根据尺寸或颜色属性做少量调整。

注意：复制 CustomView 前，请先在目标项目中勾选所需库，否则可能丢失视图。

### 5.2 在页面之间移动视图

可以将视图从一个页面移动到另一个页面：

```b4x
Dim v As B4XView = SomeOtherPage.View1
v.RemoveViewFromParent
Root.AddView(v, 10dip, 10dip, 100dip, 100dip)
```

## 6 从另一个页面访问对象

要从另一个页面访问对象，应将该对象声明为 `Public`（或在模块中用 `Dim` 暴露）。

示例：

```b4x
'Page2
Public lblTest As B4XView
```

```b4x
'Page3
Public Page2 As B4XPage2 = B4XPages.GetPage("Page 2")
Page2.lblTest.Text = "Page 3 was displayed."
```

`B4XPages.GetPage("Page 2")` 中的参数是页面 ID（与 `B4XPages.AddPage` 的第一个参数一致）。

## 7 B4X 模板

创建新项目时可基于模板。模板是扩展名为 `.b4xtemplate` 的 zip 文件，应放在内部库或附加库文件夹中。

- 文件名中的 `$APPNAME$` 会被替换为项目名。
- B4X 平台自带模板包括 `B4XPages.b4xtemplate`、`B4XTurtle.b4xtemplate`。
- 可自定义模板以包含 `%PROJECT_NAME%` 相关的 IDE 跳转与 zip 导出链接。

## 8 两页项目示例：B4XPagesTwoPages

本章演示一个包含两个页面的 B4XPages 项目（B4XTwoPages）。

### 8.1 操作步骤

1. 创建新的 B4XPages 项目。
2. 在 B4XMainPage 中准备导航逻辑。
3. 添加第二个页面（类模块）。
4. 在 MainPage 中创建并添加第二页。
5. 通过按钮切换页面。

### 8.2 项目设置

按常规 B4XPages 项目结构组织：B4A/B4i/B4J 三个平台文件夹 + `Shared Files` + `B4XMainPage.bas`。

### 8.3 在 Build Configurations 中修改包名

在 B4A/B4i 中，需要在构建配置 (Build Configurations) 中设置正确的包名 (Package name) / 应用标识符。

### 8.4 向项目添加新的 B4XPage

添加一个新的类模块（例如 `B4XPage1`），并使用 B4XPage 模板代码。

### 8.5 B4XMainPage 代码

```b4x
Sub Class_Globals
   Private Root As B4XView
   Private xui As XUI

   Private Page1 As B4XPage1
   Private lblPage1 As B4XView
   Private xcbxMainPage As B4XComboBox

   Public SelectedIndex As Int 'Selected index from the xMain B4XComboBox
   Public SelectedItem As String 'selected item from the xMain B4XComboBox
End Sub

Public Sub Initialize
End Sub

'This event will be called once, before the page becomes visible.
Private Sub B4XPage_Created (Root1 As B4XView)
   Root = Root1
   Root.LoadLayout("MainPage")

   Page1.Initialize 'initializes Page1
   B4XPages.AddPage("Page 1", Page1)   'adds Page1 to the B4XPages list

   FillComboBox
End Sub

Private Sub FillComboBox
   Private i As Int
   Private lst As List

   lst.Initialize
   For i = 0 To 10
      lst.Add("Main " & i)
   Next
   xcbxMainPage.SetItems(lst)

   xcbxMainPage.SelectedIndex = SelectedIndex
   SelectedItem = xcbxMainPage.SelectedItem
End Sub

'Display Page1
Private Sub btnPage1_Click
   B4XPages.ShowPage("Page 1")
End Sub

Private Sub xcbxMainPage_SelectedIndexChanged (Index As Int)
   SelectedIndex = Index
   SelectedItem = xcbxMainPage.SelectedItem
End Sub

'Updates the MainPage
Public Sub Update
   lblPage1.Text = Page1.SelectedItem
End Sub
```

注意：不要将页面变量名与模块名写成同名（例如 `Private Page1 As Page1`），在 B4i 中会报错。

### 8.6 B4XPage1 代码

```b4x
Sub Class_Globals
   Private Root As B4XView 'ignore
   Private xui As XUI 'ignore

   Private lblMain As B4XView
   Private xcbxPage1 As B4XComboBox

   Public SelectedIndex As Int
   Public SelectedItem As String
End Sub

Public Sub Initialize
End Sub

Private Sub B4XPage_Created (Root1 As B4XView)
   Root = Root1
   Root.LoadLayout("Page1")

   FillComboBox
End Sub

Private Sub B4XPage_Appear
   lblMain.Text = B4XPages.MainPage.SelectedItem
End Sub

Private Sub B4XPage_Disappear
   B4XPages.MainPage.Update
End Sub

Private Sub FillComboBox
   Private i As Int
   Private lst As List

   lst.Initialize
   For i = 0 To 10
      lst.Add("Page1 " & i)
   Next
   xcbxPage1.SetItems(lst)

   xcbxPage1.SelectedIndex = 0
   SelectedItem = xcbxPage1.SelectedItem
End Sub

Private Sub xcbxPage1_SelectedIndexChanged (Index As Int)
   SelectedIndex = Index
   SelectedItem = xcbxPage1.SelectedItem
End Sub
```

### 8.7 创建 B4XPages 项目 zip 文件

可使用 B4XMainPage 顶部的导出链接生成整个项目的 zip 文件：

```b4x
'Ctrl + click to export as zip: ide://run?File=%B4X%\Zipper.jar&Args=\%PROJECT_NAME%.zip
```

按住 Ctrl 并点击该行即可生成 zip。

## 9 SecondProgram 项目的 B4XPages 版本

本章说明如何将 SecondProgram 项目改造为 B4XPages 版本。

### 9.1 项目结构

将公共代码移动到 `B4XMainPage`，平台特定代码保留在 Main 模块或按需隔离。

### 9.2 B4J 代码适配

B4J 中页面对应窗体 (Form)；使用 B4XPages 后由框架管理页面显示与生命周期事件。

### 9.3 B4A 适配

B4A 中多个页面由单个 Activity 承载的面板表示，避免了传统多 Activity 生命周期带来的复杂性。

### 9.4 B4i 适配

B4i 中页面由 NavBarController 中的页面表示。

### 9.5 结论

B4XPages 让跨平台页面管理更统一，也让 B4A 的程序流程更接近 B4J/B4i。

## 10 B4XPages：页面导航与程序流程

B4XPages 提供统一的页面栈与导航模型：

- 使用 `ShowPage` 显示页面。
- 使用 `ClosePage` 关闭页面。
- 使用 `B4XPage_CloseRequest` 拦截关闭。
- `B4XPage_Appear` / `B4XPage_Disappear` 用于页面可见性变化。

在 B4A 中，这避免了 Activity 暂停/恢复带来的许多问题；事件不会像传统 Activity 那样因生命周期而丢失或排队到意外时机。

## 11 B4XPagesNavBar

B4XPagesNavBar 是与导航栏相关的示例/工具（见原文与论坛示例）。在跨平台项目中，可结合 B4XPages 管理页面，并按平台需要调整导航栏外观与行为。

## 12 论坛中的其他项目

可在 B4X 论坛中搜索 `B4XPages` 获取更多示例项目与模板。

- B4XPages 示例与讨论：<https://www.b4x.com/android/forum/pages/results/?query=b4xpages>
- 官方文档与手册：<https://www.b4x.com/android/documentation.html>


## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-001.png)
![第 1 页截图](images/img-001-002.png)

### 第 4 页
![第 4 页截图](images/img-004-004.png)
![第 4 页截图](images/img-004-005.png)
![第 4 页截图](images/img-004-006.png)
![第 4 页截图](images/img-004-007.png)

### 第 5 页
![第 5 页截图](images/img-005-008.png)

### 第 6 页
![第 6 页截图](images/img-006-010.png)
![第 6 页截图](images/img-006-012.png)
![第 6 页截图](images/img-006-013.png)

### 第 10 页
![第 10 页截图](images/img-010-014.png)
![第 10 页截图](images/img-010-015.png)
![第 10 页截图](images/img-010-016.png)
![第 10 页截图](images/img-010-017.png)

### 第 11 页
![第 11 页截图](images/img-011-018.png)
![第 11 页截图](images/img-011-019.png)
![第 11 页截图](images/img-011-023.png)

### 第 12 页
![第 12 页截图](images/img-012-024.png)
![第 12 页截图](images/img-012-025.png)
![第 12 页截图](images/img-012-026.png)
![第 12 页截图](images/img-012-027.png)

### 第 13 页
![第 13 页截图](images/img-013-029.png)
![第 13 页截图](images/img-013-031.png)
![第 13 页截图](images/img-013-032.png)
![第 13 页截图](images/img-013-033.png)
![第 13 页截图](images/img-013-034.png)
![第 13 页截图](images/img-013-035.png)
![第 13 页截图](images/img-013-036.png)
![第 13 页截图](images/img-013-037.png)

### 第 16 页
![第 16 页截图](images/img-016-038.png)
![第 16 页截图](images/img-016-039.png)
![第 16 页截图](images/img-016-040.png)
![第 16 页截图](images/img-016-041.png)
![第 16 页截图](images/img-016-042.png)
![第 16 页截图](images/img-016-043.png)

### 第 19 页
![第 19 页截图](images/img-019-044.png)

### 第 21 页
![第 21 页截图](images/img-021-045.png)
![第 21 页截图](images/img-021-046.png)
![第 21 页截图](images/img-021-047.png)

### 第 24 页
![第 24 页截图](images/img-024-048.png)

### 第 25 页
![第 25 页截图](images/img-025-049.png)
![第 25 页截图](images/img-025-050.png)
![第 25 页截图](images/img-025-051.png)

### 第 26 页
![第 26 页截图](images/img-026-052.png)
![第 26 页截图](images/img-026-053.png)
![第 26 页截图](images/img-026-055.png)
![第 26 页截图](images/img-026-056.png)

### 第 27 页
![第 27 页截图](images/img-027-058.png)
![第 27 页截图](images/img-027-060.png)

### 第 28 页
![第 28 页截图](images/img-028-062.png)
![第 28 页截图](images/img-028-063.png)
![第 28 页截图](images/img-028-064.png)

### 第 30 页
![第 30 页截图](images/img-030-065.png)
![第 30 页截图](images/img-030-066.png)
![第 30 页截图](images/img-030-067.png)
![第 30 页截图](images/img-030-069.png)

### 第 31 页
![第 31 页截图](images/img-031-071.png)
![第 31 页截图](images/img-031-072.png)
![第 31 页截图](images/img-031-074.png)
![第 31 页截图](images/img-031-075.png)
![第 31 页截图](images/img-031-076.png)
![第 31 页截图](images/img-031-077.png)
![第 31 页截图](images/img-031-079.png)

### 第 32 页
![第 32 页截图](images/img-032-081.png)
![第 32 页截图](images/img-032-082.png)

### 第 37 页
![第 37 页截图](images/img-037-084.png)
![第 37 页截图](images/img-037-085.png)
![第 37 页截图](images/img-037-086.png)
![第 37 页截图](images/img-037-087.png)
![第 37 页截图](images/img-037-088.png)

### 第 38 页
![第 38 页截图](images/img-038-089.png)
![第 38 页截图](images/img-038-090.png)
![第 38 页截图](images/img-038-092.png)
![第 38 页截图](images/img-038-093.png)
![第 38 页截图](images/img-038-094.png)

### 第 39 页
![第 39 页截图](images/img-039-095.png)
![第 39 页截图](images/img-039-096.png)
![第 39 页截图](images/img-039-098.png)
![第 39 页截图](images/img-039-100.png)
![第 39 页截图](images/img-039-101.png)

### 第 40 页
![第 40 页截图](images/img-040-102.png)
![第 40 页截图](images/img-040-103.png)
![第 40 页截图](images/img-040-104.png)
![第 40 页截图](images/img-040-105.png)

### 第 41 页
![第 41 页截图](images/img-041-106.png)
![第 41 页截图](images/img-041-107.png)
![第 41 页截图](images/img-041-108.png)
![第 41 页截图](images/img-041-109.png)
![第 41 页截图](images/img-041-110.png)

### 第 43 页
![第 43 页截图](images/img-043-111.png)
![第 43 页截图](images/img-043-112.png)

### 第 45 页
![第 45 页截图](images/img-045-114.png)

### 第 47 页
![第 47 页截图](images/img-047-116.png)

