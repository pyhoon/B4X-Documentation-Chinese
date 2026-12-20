---
title: "B4X 帮助工具"
description: "B4X 帮助工具（B4X 手册简体中文版）"
source_title: "B4X Help Tools"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XHelpTools.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4X 帮助工具

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00 · B4R 4.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Help tools (Booklets.zip)](https://www.b4x.com/android/files/Booklets.zip)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X 是一套适用于不同平台的编程语言。

B4X 套件支持的平台比任何其他工具都多：

ANDROID | IOS | WINDOWS | MAC | LINUX | ARDUINO | RASPBERRY PI | ESP8266 | 以及更多……

![B4X 平台](images/img-001-000.png)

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

## 2 帮助工具

要查找有关 B4X 的许多问题的答案，以下工具非常有用。

### 2.1 Erel 的编程教学

Erel 制作了涵盖不同主题的视频教程。

这些教程可以在论坛的以下链接中找到：<https://www.b4x.com/etp.html>

### 2.2 论坛中的搜索功能

![论坛搜索框](images/img-005-012.png)

在左上角可以找到论坛的搜索框 (Search)。根据窗口大小，它也可能出现在右上角。

输入问题或任意关键词，然后按回车 (Return)。

该功能会显示与你的请求匹配的帖子。

示例：输入关键词 `ScrollView`。

![输入关键词 ScrollView](images/img-005-015.png)

菜单下方会显示结果列表。

点击某一项即可打开对应主题。

![搜索结果列表](images/img-006-016.png)

然后会显示结果：

![搜索结果页面](images/img-007-018.png)

点击标题即可打开所选帖子。

在左侧可以看到论坛列表，并可按产品进行筛选。

![按产品筛选](images/img-007-017.png)

以 B4i 为例：

![B4i 筛选示例](images/img-009-019.png)

### 2.3 使用 Google 搜索论坛

有时使用 Google 搜索引擎在论坛中搜索会很方便。

示例：

```text
site:b4x.com -"Search Results" "[B4X] B4XPages" "Android Tutorial" -questions
```

- `-"Search Results"`：搜索结果页面。
- `"[B4X] B4XPages"`：搜索文本过滤条件。
- `"Android Tutorial"`：子论坛。

可用的子论坛包括：

- `"Android Question"`
- `"Android Tutorial"`
- `"Android Example"`
- `"Android Library"`
- `"iOS Question"`
- `"iOS Tutorial"`
- `"iOS Example"`
- `"iOS Library"`
- `"B4J Question"`
- `"B4J Tutorial"`
- `"B4J Example"`
- `"B4J Library"`
- 等等

### 2.4 论坛中的最新库小组件

在右上角可以找到“最新库” (Latest libraries) 小组件，它列出了最近更新的库版本。

![最新库小组件](images/img-010-020.png)

### 2.5 库的 Google 表格

该站点展示了论坛中所有可用的库。

![库的 Google 表格](images/img-010-021.png)

列说明：

- Library name：库名称。
- Short description：简短描述。
- Files Names (without extension) for each platform：各平台的文件名（不含扩展名）。
- Last update：最后更新时间。
- Author：作者。
- IDE Comment：IDE 注释，在 IDE 的库管理器 (Libraries Manager) 选项卡中显示。
- Forum link：论坛链接（图中未显示）。

### 2.6 在论坛中提问

如果你已经使用论坛搜索功能查找过问题的答案，但没有找到解决方案，可以在论坛中提问。

下面列出了提问时需要注意的几个要点。
这是快速获得具体解决方案的最佳方式。
该列表总结自论坛中的这个主题：
[For new(er) members: How to post a question / issue](https://www.b4x.com/android/forum/threads/for-new-er-members-how-to-post-a-question-issue.139120/)。
编号与论坛帖子中的编号略有不同。

#### 2.6.1 在论坛提问之前

请先假设你不是第一个遇到这个问题的人。

1. 你是否已经在论坛中查找过解决方案？
2. 你是否已按照说明安装 B4X？
3. 你是否已阅读相关教程和/或文档？
   - [B4X] Erel Teaches Programming - video tutorials。
   - B4X 手册（B4X Booklets）。

#### 2.6.2 如何在论坛中提问

在提问之前，请为正确的平台和问题类型选择正确的子论坛。

点击 Forums（论坛）选项卡以显示所有论坛。
选择正确的论坛。

![论坛选项卡](images/img-011-023.png)

点击 `Post New Thread`（发布新主题）按钮开始。

![发布新主题按钮](images/img-011-024.png)

然后：

1. 始终为你的问题新建一个主题。
2. 为标题写一个有意义的句子。
3. 描述问题是什么（完整的句子，不要只写 3 个词，也不要写“我的车坏了——猜猜是什么问题”）。
4. 请将代码放在代码标签（CODE TAGS）中，并将日志 (Logs) 中的错误信息以文本形式发布。
   给帮助者一个起点：一段代码示例，或一个精简后的项目，让我们可以查看、分析，并为你指出正确的方向……
   帮助者甚至可能基于你正在进行的工作提供一个完整可用的解决方案！

   要添加代码示例，请使用代码插入功能：

   ![代码插入功能](images/img-012-025.png)

   可以直接在工具箱 (ToolBox) 中使用：

   ![工具箱中的代码按钮](images/img-012-028.png)

   也可以在插入 (Insert) 功能中使用：

   ![插入菜单中的代码功能](images/img-012-029.png)

   会显示如下窗口，你可以将 IDE 中的代码直接复制进去。

   ![代码插入窗口](images/img-013-030.png)

   添加一些代码后，结果如下。

   ![插入代码后的效果](images/img-013-032.png)

5. 请不要发布屏幕截图！
   为了帮助你，我们需要能够复制代码进行测试。
   要从 IDE 复制代码，只需将其选中并复制即可。
   要从 IDE 复制错误信息：右键单击日志 (Logs) 选项卡，然后选择“复制” (Copy)。

   ![复制日志](images/img-014-035.png)

6. 如果无法发布代码或错误信息，请发布一个小型项目。

   B4A：

   ![B4A 导出为 zip](images/img-014-033.png)

   B4i：

   ![B4i 导出为 zip](images/img-015-037.png)

   B4J：

   ![B4J 导出为 zip](images/img-015-040.png)

7. 请使用搜索功能。你的问题以前很可能已经被回答过。
8. 如果你要发布来自 B4A 日志 (Logs) 的错误信息（B4J 和 B4i 也是如此），请发布整个错误信息，而不是只发布一部分。

   只发布部分日志是没有用的，例如下面这样的内容：

   ```text
   ** Activity (main) Create, isFirst = true **
   Error occurred on line: 109 (Main)
   java.lang.RuntimeException: Object should first be initialized (Label).
   ```

9. 如果你希望快速得到答案：
   不要让人费劲去帮你。
   不要在代码里放很多不相关的内容。
   **应该**发布一个能复现问题的小项目。
10. 在 Windows 上，文件资源管理器默认不显示已知文件类型的扩展名。你必须更改这一点，因为显示这些文件扩展名非常重要。

    打开文件资源管理器 (File Explorer)（不是 Internet Explorer）。
    点击“视图” (View)。
    勾选“文件扩展名” (File name extensions)。

    ![显示文件扩展名](images/img-016-041.png)

11. 如果你在项目中使用了附加库或其他文件，请将它们添加到帖子中。否则，我们无法测试你的项目。

12. 你可以将小图片添加到帖子中。
    点击工具栏上的此图标：

    ![上传图片图标](images/img-017-042.png)

    会打开一个对话框：

    ![上传图片对话框](images/img-017-044.png)

    点击“选择文件” (Choose File) 并选择要添加的图片。

    如果是大图片，请使用论坛的“附件” (Attach files) 功能。

    ![附件功能](images/img-017-045.png)

13. 如果你从某个网站下载了库，请在帖子中提供链接。

14. 如果你已经得到答案，请在标题前加上 `[SOLVED]`（已解决）标签。

    点击“Thread Tools” / “编辑主题” (Edit Thread)。

    ![Thread Tools](images/img-017-046.png)

    ![编辑主题](images/img-018-049.png)

    在标题前添加 `[SOLVED]`（已解决），然后点击“保存” (Save)。

    ![添加 SOLVED 标签](images/img-018-050.png)

15. 在发布问题之前，请检查拼写（在 Word 等文本编辑器中）！
    错误的单词可能导致意思完全不同。

### 2.7 在论坛中回答问题

如果你想回答某个问题：

1. 请使用代码标签来包裹代码。

   可以直接在工具箱 (ToolBox) 中使用：

   ![代码标签按钮](images/img-014-034.png)

   或者在插入 (Insert) 功能中使用：

   ![插入代码功能](images/img-014-036.png)

2. 请不要以截图形式发布代码。
   我们需要能够复制代码进行测试。
3. 如果可能，请在 IDE 中测试你提供的代码。
4. 如果你发布的是完整项目：
   - 使用“文件” (File) > “导出为 zip” (Export As Zip)。
   - 不要包含 bin 或 objects 文件夹，也不要包含 .meta 文件。
5. 如果你想修改某个帖子，请不要引用整段代码。
   那样会让阅读变得困难，因为同一段代码会出现两次。只需说明，例如“在第 56 行，我把……改成了……”。
6. 不要引用前一条帖子，除非确实有必要。
   当你引用前一条帖子时，你回答的是谁？是原始问题，还是前一个回复？
7. 使用“赞” (Like) 按钮。

   不要为了说“谢谢”而专门发一条新帖子！

   ![Like 按钮](images/img-019-051.png)

8. 如果你已经得到答案，请在标题前加上 `[SOLVED]`（已解决）标签。

### 2.8 B4X 帮助查看器

这个程序用于显示 XML 帮助文件。它最初由 Andrew Graham（agrham）为 B4A 编写。
我在获得 Andrew 同意后对其进行了修改，使其可以显示 B4A、B4J、B4i、B4R 和 b4xlib 的 XML 帮助文件。

该程序可以从论坛下载。

![B4X Help Viewer](images/img-018-047.png)

在左上角可以选择平台。

- `B4XXMLhelp`：用于 b4xlib 库的 XML 文件。

![平台与库类型选择](images/img-018-049.png)

在这里可以选择“标准” (Standard) 或“附加” (Additional) 库。

![标准或附加库](images/img-018-050.png)

这里会显示所选平台和库类型下可用库的列表。

![库列表](images/img-019-054.png)

然后会显示所选库的对象列表。

![对象列表](images/img-020-064.png)

在对象列表下方，会显示所有字段 (F)、方法 (M)、事件 (E) 和属性 (P) 的列表。

右侧显示所选项目的详细信息。

左上角标题包含程序名称、版本以及当前所选库的完整路径。

#### 2.8.1 工具栏

右上角有一个工具栏：

![工具栏](images/img-020-065.png)

包含以下按钮：

- ![Setup paths](images/img-020-056.png) `Setup paths`：显示路径设置窗体，可在其中定义不同库的路径，并选择要使用的平台。
- ![搜索](images/img-020-057.png) 搜索引擎：用于搜索当前选中的库。
- ![在线帮助](images/img-020-058.png) 在线帮助链接：链接到论坛中的在线帮助，也链接到本手册。
- ![B4X 论坛](images/img-021-070.png) 链接到 B4X 论坛。
- ![Android 开发者](images/img-021-071.png) 链接到 Android 开发者网站。
- ![iOS 开发者](images/img-022-073.png) 链接到 iOS 开发者网站。
- ![Java 开发者](images/img-023-076.png) 链接到 Java 开发者网站。
- ![B4X 文档](images/img-023-076.png) 链接到 B4X 文档页面。这与在 B4X IDE 中点击 `Online Help`（在线帮助）效果相同。

当你点击某个方形按钮时，会看到工具提示 (tooltip)。

如果在按钮表面之外释放鼠标，则不会触发任何操作。

#### 2.8.2 Setup paths

首次运行程序时，或者点击 ![Setup paths](images/img-020-056.png) 时，会显示如下窗体。

它已经预设了一些默认路径。
你可以取消勾选不使用的平台，以后需要时再启用。

![Setup paths 窗体](images/img-023-078.png)

如果你的路径不同，请直接输入，或使用文件夹按钮选择目录。

B4A 的目录通常类似如下（其他平台类似）：

- `C:\Program Files (x86)\Anywhere Software\B4A\Libraries\`（32 位）
- `C:\Program Files\Anywhere Software\B4A\Libraries\`（64 位）

附加库 (Additional Libraries) 文件夹应具有如下结构：

![附加库文件夹结构](images/img-023-081.png)

- `B4A`、`B4i`、`B4J` 和 `B4R`：每个平台一个文件夹。
- `B4X`：用于 b4xlib 库的文件夹。
- `B4XlibXMLFiles`：用于 b4xlib XML 帮助文件的文件夹。

#### 2.8.3 b4xlib XML 帮助文件

标准库和附加库由两个文件组成：一个库文件和一个扩展名为 `xml` 的帮助文件。
b4xlib 默认没有 XML 文件。
为了能够显示这些库的帮助，Erel 编写了 `b4xlib2XML` 程序，用于为 b4xlib 生成 XML 文件。

`b4xlib2XML` 程序可从以下地址下载：
<https://www.b4x.com/android/forum/threads/tool-b4xlib-xml-generation.101450/#content>

b4xlib 库在《B4X XUI》手册中有详细说明。

如果你看到以下消息：

![找不到 B4A 路径](images/img-023-082.png)

这表示 B4A 未安装在默认文件夹中。

点击文件夹按钮，选择你保存 B4A 程序的文件夹，打开 `Libraries` 文件夹并选择 `Core.xml`。

#### 2.8.4 Search engine

用于搜索当前选中的库。

![Search engine](images/img-024-084.png)

示例：
- 选中的库：`Core`
- 输入：`DrawRect`

结果如下：

![搜索结果](images/img-025-086.png)

会得到 `Canvas` 对象和两个方法。

点击列表中的项目即可显示其帮助。

点击关闭按钮可离开搜索结果列表。

### 2.9 帮助文档 - B4A 对象浏览器

这也是一个独立的 Windows 程序，用于显示库的帮助文件。

它由 Vader 编写，可在此处下载。

下载包中包含一份关于如何使用该程序的 PDF 文档。

![B4A Object Browser](images/img-025-087.png)

### 2.10 B4X 在线手册

B4X 文档手册（B4X Documentation Booklets）现已提供在线版本！

#### 2.10.1 从 IDE 打开

在 IDE 的 `Help`（帮助）菜单中选择 `Online Help`（在线帮助），可以直接打开 B4X 文档主页。

![IDE 在线帮助](images/img-026-088.png)

下面的链接可以让你在浏览器中直接打开所选手册。
这些页面唯一的缺点是外部链接无法工作，这是 PDF 转换工具的限制。

#### 2.10.2 从互联网浏览器打开

通过这个链接，你可以在论坛中打开 B4X 文档手册页面。
向下滚动一点即可看到：

![论坛中的手册页面](images/img-027-092.png)

蓝色的手册名称是链接，可以在浏览器中直接打开所选手册。
这些页面唯一的缺点是外部链接无法工作，这是 PDF 转换工具的限制。

### 2.11 常用链接

#### 2.11.1 B4A

Android Developers（安卓开发者）：设计 (Design) / 开发 (Develop) / 分发 (Distribute)

Android Developers 网站可用于搜索任何请求。

![Android Developers 搜索](images/img-027-094.png)

在右上角可以找到搜索框。

在搜索框中输入 `View`：

![搜索 View](images/img-028-095.png)

点击 `View | Android Developers` 链接。

![View 文档](images/img-029-096.png)

即可获得有关 View 的全部信息。

#### 2.11.2 B4i

iOS developers：

<https://developer.apple.com/ios/human-interface-guidelines/overview/themes/>

这是 Apple 网站，包含有关 iOS 的全部信息。

![iOS Human Interface Guidelines](images/img-030-097.png)

#### 2.11.3 B4J

Oracle JavaFX API 概览：

<http://docs.oracle.com/javase/8/javafx/api/toc.htm>

![JavaFX API](images/img-031-099.png)

#### 2.11.4 B4R

Arduino 主页：

<https://www.arduino.cc/en/Guide/HomePage>

![Arduino HomePage](images/img-031-100.png)

### 2.12 图书

**B4A book**

作者：Philip Brown（笔名 Wyken Seagrave）。

![B4A book](images/img-032-101.png)

<http://pennypress.co.uk/b4a-book/>

**MagBook Build your own Android App**

作者：Nigel Whitfield。

（见原文链接与封面。）

<http://www.magbooks.com/product/build-your-own-android-app/>

**Elektor Android App development for electronics designers**

![Elektor book](images/img-027-089.png)

<https://www.elektormagazine.com/news/book-review-android-apps-development-with-basic-for-android-b4a>
