---
title: "B4X 语言"
description: "B4X 语言（B4X 手册简体中文版）"
source_title: "B4X Language"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XLanguage.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "pilot"
---

# B4X 语言

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00 · B4R 4.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Language](https://www.b4x.com/guides/B4XLanguage.html)

本中文版由现有《B4X语言 V2.5 简体》译稿整理为 Markdown，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X是一套适用于不同平台的编程语言。

B4X套件支持比任何其他工具更多的平台

ANDROID | IOS | WINDOWS | MAC | LINUX | ARDUINO | RASPBERRY PI | ESP8266 |

和更多...

**B4A** ![B4X 平台](images/fig-001.png) **Android** B4A 是一款 **100%** **免费**的安卓应用程序开发工具，它包括快速开发任何类型的安卓应用程序所需的所有功能。

**B4i** ![B4X 平台](images/fig-002.png) **iOS** B4i 是原生 iOS 应用程序的开发工具。

B4i 遵循与 B4A 相同的概念，允许您重用大部分代码并为安卓和 iOS 构建应用程序。

**B4J** ![B4X 平台](images/fig-003.png) **Java / Windows / Mac / Linux / Raspberry PI** B4J 是一款 **100%** **免费**的桌面，服务器和物联网解决方案开发工具。

使用 B4J，您可以轻松创建桌面应用程序 (UI)，控制台程序（非 UI）和服务器解决方案。

- 编译后的应用程序可以在 Windows，Mac，Linux 和 ARM 板（如树莓派）。

**B4R** ![B4X 平台](images/fig-004.png) **Arduino / ESP8266** B4R 是 **100%** **免费**的原生 Arduino 和 ESP8266 程序开发工具。 B4R 遵循其他 B4X 工具的相同概念，提供简单而强大的开发工具。

B4R，B4A，B4J 和 B4i 共同构成物联网 (IoT) 的最佳开发解决方案。

**B4XPages** B4XPage 是 B4A，B4i 和 B4J 的内部库，允许轻松开发跨平台程序。

B4XPages 在 B4XPages 跨平台项目手册中有详细的解释。

即使您只想在一个平台上进行开发，使用 B4XPage 库也很有趣，它使程序流程更简单，尤其是对于 B4A。

## 2 变量与对象

**变量**是赋予某些已知或未知数量或信息的符号名称，目的是允许名称独立于它所代表的信息使用。 计算机源代码中的变量名通常与数据存储位置相关联，因此也与它的内容相关联，这些变量名可能会在程序执行过程中发生变化（来源 Wikipedia）。

有两种类型的变量：原始类型和非原始类型。

原语包括数字类型：Byte，Short，Int，Long，Float 和 Double。

原语还包括：布尔值和字符。

### 2.1 变量类型

**B4A****，****B4i****，****B4J**

类型列表及其范围：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >B4X</th><th >类型</th><th >最小值</th><th >最大值</th></tr>
</thead>
<tbody>
<tr><td >Boolean</td><td >布尔值</td><td >False</td><td >True</td></tr>
<tr><td rowspan="2">Byte</td><td rowspan="2">整数  8 bits</td><td >- 2 7</td><td >2 7 - 1</td></tr>
<tr><td >-128</td><td >127</td></tr>
<tr><td rowspan="2">Short</td><td rowspan="2">整数16 bits</td><td >- 2 15</td><td >2 15 -1</td></tr>
<tr><td >- 32768</td><td >32767</td></tr>
<tr><td rowspan="2">Int</td><td rowspan="2">整数32 bits</td><td >- 2 31</td><td >2 31 -1</td></tr>
<tr><td >-2147483648</td><td >2147483647</td></tr>
<tr><td rowspan="2">Long</td><td rowspan="2">长整数 64 bits</td><td >- 2 63</td><td >2 63 -1</td></tr>
<tr><td >-9223372036854775808</td><td >9223372036854775807</td></tr>
<tr><td rowspan="2">Float</td><td rowspan="2">浮点数 32 bits</td><td >- 2 -149</td><td >(2 -2 -23) * 2 127</td></tr>
<tr><td >1.4E-45</td><td >3.4028235E38</td></tr>
<tr><td rowspan="2">Double</td><td rowspan="2">双精度数<br>64 bits</td><td >- 2 -1074</td><td >(2 -2 -52) * 2 1023</td></tr>
<tr><td >2.2250738585072014E-308</td><td >1.7976931348623157E308</td></tr>
<tr><td >Char</td><td >字符</td><td ></td><td ></td></tr>
<tr><td >String</td><td >字符数组</td><td ></td><td ></td></tr>
</tbody>
</table>
</div>

**B4R**

类型列表及其范围：

数字类型：

<div class="table-wrap">
<table class="doc-table">
<tbody>
<tr><td >Byte</td><td >0 - 255</td><td ></td></tr>
<tr><td >Int (2 bytes)</td><td >-32,768 – 32,768</td><td >类似于其他 B4X 工具中的 Short 类型。</td></tr>
<tr><td >UInt (2 bytes)</td><td >0 – 65,535</td><td >B4R 专用。</td></tr>
<tr><td >Long (4 bytes)</td><td >-2,147,483,648 - 2,147,483,647</td><td >类似于其他 B4X 工具中的 Int 类型。</td></tr>
<tr><td >ULong (4 bytes)</td><td >0 - 4,294,967,295</td><td >B4R 专用。</td></tr>
<tr><td >Double (4 bytes)</td><td >4字节浮点</td><td >类似于其他 B4X 工具中的 Float 类型。</td></tr>
<tr><td class="cell-wide" colspan="3">Float 与 Double 相同。Short 与 Int 相同。</td></tr>
</tbody>
</table>
</div>

以上在所有板上都是正确的，包括 Arduino Duo。

其他类型:

**Boolean** True或False。 实际上，它被保存为一个值为 1 或 0 的字节。

**String**字符串由以空字节结尾的字节数组组成（值为 0 的字节).

**Object**对象可以保存其他类型的值。

原始类型总是按值传递给其他子程序或分配给其他变量。例如:

```b4x
Sub S1
 Private A As Int
```

A = 12 变量 A = 12

S2(A) 它按值传递给例程 S2

```b4x
 Log(A) ' 打印 12 变量 A 仍然等于 12，即使 B 在例程 S2 中改变了。
End Sub

Sub S2(B As Int)  ' 变量 B = 12
```

B = 45 其值更改为 B = 45

```b4x
End Sub
```

所有其他类型，包括原始类型数组和字符串，都归类为非原始类型。

当您将非原始类型传递给子程序或将其分配给不同的变量时，将传递引用的副本。

这意味着数据本身不会重复。

它与通过引用传递略有不同，因为您无法更改原始变量的引用。

所有类型都可以视为对象。

Lists和Maps之类的Collections与Objects一起使用，因此可以存储任何值。

下面是一个常见错误的示例，其中开发人员试图将多个数组添加到列表中:

```b4x
Private arr(3) As Int
Private List1 As List
List1.Initialize
For I = 1 To 5
 arr(0) = I * 2
 arr(1) = I * 2
 arr(2) = I * 2
 List1.Add(arr)  '将整个数组添加为单个项目
Next
arr = List1.Get(0)  '获取列表中的第一项
Log(arr(0)) '这里会打印什么？？？
```

您可能预计它打印 2。但是，它会打印 10。

我们创建了一个数组并将该数组的 5 个引用添加到列表中。

单个数组中的值是上次迭代中设置的值。

为了解决这个问题，我们需要在每次迭代时创建一个新数组。

这是通过每次迭代调用 Private 来完成的:

```b4x
Private arr(3) As Int '在这种情况下，这个称呼是多余的。
Private List1 As List
List1.Initialize
For i = 1 To 5
  Private arr(3) As Int
 arr(0) = i * 2
 arr(1) = i * 2
 arr(2) = i * 2
 List1.Add(arr) '将整个数组添加为单个物品
Next
arr = List1.Get(0) '从列表中获取第一个物品
Log(arr(0)) '将打印 2
```

### 2.2 变量名称

除了保留字外，您可以为变量指定任何名称。

变量名必须以字母开头，并且必须由以下字符 A-Z，a-z，0-9 和下划线“\_”组成，不能有空格，不能有括号等。

变量名不区分大小写，这意味着 Index 和 index 指的是同一个变量。

但是给它们起有意义的名字是一种很好的做法。

例子:

Interest = Capital \* Rate / 100 是有意义

n1 = n2 \* n3 / 100 没有意义

对于视图(B4A, B4i), 节点(B4J), 在名称中添加一个定义其类型的三个字符的前缀很有用。

例子:

lblCapital lbl \> Label Capital \>目的

edtInterest edt \> EditText Interest \>目的

btnNext btn \> Button Next \>目的

### 2.3 声明变量

#### 2.3.1 简单变量

变量声明为Private或者Public关键词后跟变量名和 As 关键词然后是变量类型。详情请看范围章节.

存在着Dim 关键词, 这是为了兼容性而维护的。

例子:

```b4x
Private Capital As Double
```

将三个变量声明为 Double,

```b4x
Private Interest As Double
```

双精度数。

```b4x
Private Rate As Double

Private i As Int
```

声明三个变量为Int, 整数。

```b4x
Private j As Int
Private k As Int

Private lblCapital As Label
Private lblInterest As Label
```

将三个变量声明为标签视图。

```b4x
Private lblRate As Label

Private btnNext As Button
```

将两个变量声明为按钮视图。

```b4x
Private btnPrev As Button
```

也可以用简短的方式声明相同的变量。

```b4x
Private Capital, Interest, Rate As Double
Private i, j, k As Int
Private lblCapital, lblInterest, lblRate As Label
 Private btnNext, btnPrev As Button
```

变量名用逗号分隔，后跟类型声明。

以下变量声明有效:

```b4x
Private i = 0, j = 2, k = 5 As Int

Private txt = "test" As String, value = 1.05 As Double, flag = False As Boolean
```

如果我们想在代码中使用它们，就必须声明视图名称。

例如，如果我们要在代码中更改 Label 视图中的文本，例如

```b4x
lblCapital.Text = "1200",
```

我们需要通过它的名字lblCapital来引用这个Label view, 这是通过Private声明完成的。

如果我们从未在代码中的任何地方引用此 Label 视图，则不需要声明。

对该视图使用事件例程也不需要声明。

要将值分配给变量，请写入其名称后跟等号再后跟值，例如:

```b4x
Capital = 1200
LastName = "SMITH"
```

请注意，对于 Capital，我们只写了 1200，因为 Capital 是一个数字。

但是对于LastName，我们写了"SMITH"，因为LastName是一个字符串。

字符串必须始终写在双引号之间。

#### 2.3.2 数组变量

数组是可以通过索引选择的数据或对象的集合。 数组可以有多个维度。

声明包含Private或Public关键字，后跟变量名LastName，方括号(50)之间的项目数，关键字As 和变量类型String。

有关详细信息，请参阅范围章节。 存在Dim关键字，这是为了兼容性而维护的。

**注意：****B4R** **只支持一维数组！**

例子:

```b4x
Public LastName(50) As String  ' 一维字符串数组，物品总数 50。
Public Matrix(3, 3) As Double  ' 二维数组Doubles，物品总数 9。
Public Data(3, 5, 10) As Int  ' 三维整数数组，物品总数 150。
```

数组中每个维度的第一个索引是 0。

```b4x
LastName(0), Matrix(0,0), Data(0,0,0)
```

最后一个索引等于每个维度中的项目数减 1。

```b4x
LastName(49), Matrix(2,2), Data(2,4,9)

Public LastName(10) As String
Public FirstName(10) As String
Public Address(10) As String
Public City(10) As String
```

或者

```b4x
Public LastName(10), FirstName(10), Address(10), City(10) As String
```

此示例显示如何访问三维数组中的所有项目。

```b4x
Public Data(3, 5, 10) As Int

For i = 0 To 2
 For j = 0 To 4
  For k = 0 To 9
   Data(i, j, k) = ...
  Next
 Next
Next
```

声明数组的一种更通用的方法是使用变量。

```b4x
Public NbPers = 10 As Int
Public LastName(NbPers) As String
Public FirstName(NbPers) As String
Public Address(NbPers) As String
Public City(NbPers) As String
```

我们将变量声明为Public NbPers = 10 As Int并将其值设置为 10。

然后我们用这个变量来声明数组，而不是像以前那样用数字 10 来声明。

最大的优点是如果在某个时候我们需要更改项目的数量，我们只更改『一个』值。

对于 Data 数组，我们可以使用以下代码。

```b4x
Public NbX = 2 As Int
Public NbY = 5 As Int
Public NbZ = 10 As Int
Public Data(NbX, NbY, NbZ) As Int
```

和访问例程。

```b4x
For i = 0 To NbX - 1
 For j = 0 To NbY - 1
  For k = 0 To NbZ - 1
   Data(i, j, k) = ...
  Next
 Next
Next
```

使用 Array 关键字填充数组：

```b4x
Public Name() As String
Name = Array As String("Miller", "Smith", "Johnson", "Jordan")
```

#### 2.3.3 常量变量 Const 关键字

*Const*变量是不能在代码中的任何地方更改的常量变量。

为此，我们在Private或Public之后使用Const关键字，如下所示，

```b4x
Private Const Size As Int = 10
Public Const ItemNumber As Int = 100
```

#### 2.3.4 视图/节点（对象）数组

视图/节点或对象也可以在一个『数组』中。 以下代码显示了一个示例：

在 B4A 和 B4i 中用户界面对象称为*视图 (views)* 而在 B4J 中称为*节点* *(nodes)*。

在下面的示例中，『按钮』(Button) 通过代码添加到父视图 / 节点。

**B4A**

```b4x
Sub Globals
 Private Buttons(6) As Button
End Sub

Sub Activity_Create(FirstTime As Boolean)
 Private i As Int

 For i = 0 To 5
  Buttons(i).Initialize("Buttons")
  Activity.AddView(Buttons(i), 10dip, 10dip + i * 60dip, 150dip, 50dip)
  Buttons(i).Tag = i + 1
  Buttons(i).Text = "Test " & (i + 1)
 Next
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4i**

```b4x
Sub Process_Globals

 Private Buttons(6) As Button
End Sub

Private Sub Application_Start (Nav As NavigationController)

 Private i As Int
 For i = 0 To 5
  Buttons(i).Initialize("Buttons")
  Page1.RootPanel.AddView(Buttons(i), 10dip, 10dip + i * 60dip, 150dip, 50dip)
  Buttons(i).Tag = i + 1
  Buttons(i).Text = "Test " & (i + 1)
 Next
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4J**

```b4x
Sub Process_Globals

 Private Buttons(6) As Button
End Sub

Sub AppStart (Form1 As Form, Args() As String)

 Private i As Int
 For i = 0 To 5
  Buttons(i).Initialize("Buttons")
  MainForm.RootPane.AddNode(Buttons(i), 10, 10 + i * 60, 150, 50)
  Buttons(i).Tag = i + 1
  Buttons(i).Text = "Test " & (i + 1)
 Next
End Sub

Sub Buttons_MouseClicked (EventData As MouseEvent)
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

『按钮』也可以添加到布局文件中，在这种情况下，它们既不能被初始化，也不能被添加到父视图 / 节点，并且文本和标签属性也应该在设计器中设置。

在这种情况下，代码将如下所示:

**B4A**

```b4x
Sub Globals
 Private b1, b2, b3, b4, b5, b6, b7 As Button
 Private Buttons() As Button
End Sub

Sub Activity_Create(FirstTime As Boolean)

 Buttons = Array As Button(b1, b2, b3, b4, b5, b6, b7)
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4i**

```b4x
Sub Process_Globals

 Private b1, b2, b3, b4, b5, b6, b7 As Button
 Private Buttons(6) As Button
End Sub

Private Sub Application_Start (Nav As NavigationController)

 Buttons = Array As Button(b1, b2, b3, b4, b5, b6, b7)
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4J**

```b4x
Sub Process_Globals

 Private b1, b2, b3, b4, b5, b6, b7 As Button
 Private Buttons(6) As Button
End Sub

Sub AppStart (Form1 As Form, Args() As String)

 Buttons = Array As Button(b1, b2, b3, b4, b5, b6, b7)
End Sub

Sub Buttons_MouseClicked (EventData As MouseEvent)
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

#### 2.3.5 类型变量 仅限 B4A, B4i 和 B4J

**类型不能是私有的。** **一旦声明它在任何地方都可用（类似于** **Class** **模块）。**

声明它们的最佳位置是在 Main 模块的 Process\_Globals 例程中。

让我们用一个人的数据重用这个例子。

我们可以使用 Type 关键字定义一个个人类型变量，而不是单独声明每个参数:

```b4x
Public NbUsers = 10 As Int
Type Person(LastName As String, FirstName As String. Address As String, City As String)
Public User(NbUsers) As Person
Public CurrentUser As Person
```

新的个人类型是Person，然后我们声明此个人类型的单个变量或数组。

要访问特定项目，请使用以下代码。

```b4x
CurrentUser.FirstName
CurrentUser.LastName

User(1).LastName
User(1).FirstName
```

变量名称，后跟一个点和所需的参数。

如果变量是一个数组，则名称后跟括号之间的所需索引。

可以将一个类型化变量分配给另一个相同类型的变量，如下所示。

```b4x
CurrentUser = User(1)
```

### 2.4 转换

B4X 根据需要自动转换类型。 它还自动将数字转换为字符串，反之亦然。

在许多情况下，您需要将 Object 显式转换为特定类型。

这可以通过将 Object 分配给所需类型的变量来完成。

例如，Sender 关键字引用一个对象，它是引发事件的对象。

以下代码更改按下按钮的颜色。

请注意，有多个按钮共享相同的事件子程序。

```b4x
Sub Globals
 Private Btn1, Btn2, Btn3 As Button
End Sub

Sub Activity_Create(FirstTime As Boolean)
 Btn1.Initialize("Btn")
 Btn2.Initialize("Btn")
 Btn3.Initialize("Btn")
 Activity.AddView(Btn1, 10dip, 10dip, 200dip, 50dip)
 Activity.AddView(Btn2, 10dip, 70dip, 200dip, 50dip)
 Activity.AddView(Btn3, 10dip, 130dip, 200dip, 50dip)
End Sub

Sub Btn_Click
 Private  btn As Button
 btn = Sender ' 将对象转换成按钮
 btn.Color = Colors.RGB(Rnd(0, 255), Rnd(0, 255), Rnd(0, 255))
End Sub
```

以上的代码也可以写得更优雅:

```b4x
Sub Globals

End Sub

Sub Activity_Create(FirstTime As Boolean)
 Private i As Int
 For i = 0 To 9 ' 创建 10 个按钮
  Private Btn As Button
  Btn.Initialize("Btn")
  Activity.AddView(Btn, 10dip, 10dip + 60dip * i, 200dip, 50dip)
 Next
End Sub

Sub Btn_Click
 Private btn As Button
 btn = Sender ' 将对象投射到按钮
 btn.Color = Colors.RGB(Rnd(0, 255), Rnd(0, 255), Rnd(0, 255))
End Sub
```

### 2.5 作为方法

您可以使用“As”方法轻松地将一个对象转换为另一个对象。

当您想要将特定于平台的对象转换为跨平台对象时，这可能很有用，反之亦然。

例如，B4XView 确实存在 Rotation 属性，但对于“标准”标签就不存在。

```b4x
Label1.As(B4XView).Rotation = 90
```

以上的行是短途，以下的三行做同样的事情，但很长：

```b4x
Private xLabel1 As B4XView
xLabel1 = Label1
xLabel1.Rotation = 90
```

您还可以返回以设置特定于平台的属性：

```b4x
xLabel1.As(Label).Padding(Array As Int(10dip, 0, 10dip, 0))
```

### 2.6 范围

#### 2.6.1 过程变量

只要过程存在，这些变量就会存在。

您应该在 Sub Process\_Globals 中声明这些变量。

这个 sub 在进程启动时被调用一次（这对所有模块都是如此，而不仅仅是主模块）。

这些变量是唯一的“公开”变量。 这意味着它们也可以从其他模块访问。

但是，在 B4A 中，并非所有类型的对象都可以声明为流程变量。

例如，视图 / 节点不能声明为流程变量。

原因是我们不想持有对应该与活动一起销毁的对象的引用。

换句话说，一旦 Activity 被销毁，该 Activity 中包含的所有视图也将被销毁。

如果我们持有对视图的引用，垃圾收集器将无法释放资源，并且我们将发生内存泄漏。 编译器强制执行此要求。

要访问其他模块中的进程全局变量，而不是声明它们的模块，它们的名称必须具有它们被声明为前缀的模块名称。

例子：

在名为 *MyModule* 的模块中定义的变量

```b4x
Sub Process_Globals
 Public MyVar As String
End Sub
```

访问 *MyModule* 模块中的变量：

```b4x
MyVar = "Text"
```

访问任何其他模块中的变量：

```b4x
MyModule.MyVar = "Text"
```

变量可以声明为：

```b4x
Dim MyVar As String
```

在这种情况下，变量是公开的，与 Public 相同。

像这样声明变量是一种很好的做法：

```b4x
Public MyVar As String
```

这个变量是公开的。

可以像这样在 Sub Process\_Globals 中声明私有变量：

```b4x
Private MyVar As String
```

该变量对于声明它的 activity 或模块是私有的。

对于 activity，最好在 Sub Globals 中声明它们。

对于在 Sub Class\_Globals 中的 Class 模块中声明的变量，与上述相同的规则是有效的。

```b4x
Public MyVarPublic As String  ' 公共
Private MyVarPublic As String  ' 私有
Dim MyVar As String   ' 像公共一样公开 public like Public
```

不推荐在 Sub Class\_Globals 中使用 Dim！

#### 2.6.2 活动变量 仅限 B4A

这些变量包含在活动中。

您应该在 Sub Globals 中声明这些变量。

这些变量是“私有的”，只能从当前活动模块访问。

所有对象类型都可以声明为活动变量。

每次创建活动时，都会调用 Sub Globals（在 Activity\_Create 之前）。

只要活动存在，这些变量就存在。

#### 2.6.3 局部变量

在子程序中声明的变量是该子程序的局部变量。

它们是“私有的”，只能从声明它们的子例程中访问。

所有对象类型都可以声明为局部变量。

在子程序的每次调用中，局部变量都被初始化为其默认值或您在代码中定义的任何其他值，并在退出子程序时被“销毁”。

### 2.7 提示

可以将视图 / 节点分配给变量，以便您可以轻松更改视图的通用属性。

例如，以下代码禁用作为面板 / 窗格的直接子级的所有视图：

```b4x
For i = 0 To MyPanel.NumberOfViews - 1
 Private v As View
 v = MyPanel.GetView(i)
 v.Enabled = False
Next
```

如果我们只想禁用按钮：

```b4x
For i = 0 To MyPanel.NumberOfViews - 1
 Private v As View
 v = MyPanel.GetView(i)
 If v Is Button Then ' 检查它是否是一个按钮
  v.Enabled = False
 End If
Next
```

注意：MyPanel 是 B4A 和 B4i 中的一个面板 *(Panel)*，但它是 B4J 中的一个窗格 *(Pane)*。

## 3 程序流程 / 流程生命周期

每个平台都有自己的程序流程。

为了制作跨平台项目，现在使用 B4XPages 更容易。

[B4XPages 跨平台项目手册](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)中详细解释了 B4XPages。

### 3.1 B4XPages 程序流程

对于具有 B4XPages 库的跨平台项目，所有三个平台的程序流程都是相同的。 所有平台特定的代码都隐藏在 B4XPages 库中，对程序员是透明的。

B4XPages 跨平台项目手册中的 B4XPagesThreePages 项目显示了在页面之间导航时的程序流程。

例子：

项目启动，执行如下例程：

- MainPage Create 主页创建
- MainPage Foreground 主页前景
- MainPage Appear 主页出现
- MainPage Resize 主页调整大小

打开一个页面，示例中为 Page2：

- Page2 Create Page2 创建
- Page2 Foreground Page2 前景
- Page2 Appear Page2 出现

关闭页面，示例中为 Page2：

- Page2 Disappear Page2 消失

### 3.2 程序流程 B4A

让我们从简单的开始：

每个 B4A 程序都在自己的进程中运行。

一个进程有一个主线程，它也被称为 UI 线程，只要进程存在，它就会存在。 一个进程也可以有更多的线程，这对后台任务很有用。

一个进程在用户启动您的应用程序时启动，假设它尚未在后台运行。

过程结束的决定性较小。 它会在用户或系统关闭所有活动后的某个时间发生。

例如，如果您有一个活动并且用户按下后退键，则活动将关闭。 稍后当手机内存不足（最终会发生）时，该过程将退出。

如果用户再次启动您的程序并且该进程没有被杀死，那么相同的进程将被重用。

B4A 应用由一项或多项活动组成。

**活动有点类似于 Windows 窗体。**

一个主要区别是，当一个活动不在前台时，它可以被杀死以保留内存。 通常你会希望在活动丢失之前保存它的状态。 在与进程关联的持久存储或内存中。

稍后将在需要时重新创建此活动。

当设备发生重大配置更改时，会发生另一个微妙的问题。 最常见的是方向改变（用户旋转设备）。 当发生这样的变化时，当前的活动将被销毁，然后重新创建。 现在可以根据新配置创建活动（例如，我们现在知道新的屏幕尺寸）。

#### 3.2.1 程序启动

当我们启动一个新程序时，我们得到以下模板：

![程序启动](images/fig-005.png)

在左上角，我们看到两个模块选项卡 ![程序启动](images/fig-006.png) :

Main Activity

Starter Service

Starter Service 用于声明所有 ProcessGlobal 变量，并且可以从项目中的任何模块访问这些变量。

Main Activity 是起始 Activity，它不能被移除。

变量可以是全局的或局部的。 局部变量是在 Process\_Globals 或 Globals 之外的 sub 中声明的变量。

局部变量是包含子或模块的局部变量。 一旦 sub 结束，这些变量就不再存在。

可以从包含模块中的所有子访问全局变量。

有两种类型的全局变量。

流程变量（可从所有模块访问）和活动变量（可从单个模块访问）。

#### 3.2.2 过程全局变量

只要过程存在，这些变量就会存在。

您应该在 Starter Service 的 Sub Process\_Globals 中将这些变量声明为 Public似

```b4x
Sub Process_Globals
 '这些全局变量将在应用程序启动时声明一次。
 '可以从所有模块访问这些变量。
 Public MyVariable = "Test" As String
```

该子程序在进程启动时被调用一次。

这些变量是唯一的“公共”变量。这意味着它们也可以从其他模块访问。

每个 Activity 模块中还有一个 Process\_Globals 例程。

如果您需要仅在 Activity 中有效的变量，它们仅在程序启动时初始化一次，您应该将它们放在 Activity 的 Process\_Globals 例程中（这适用于所有活动，而不仅仅是第一个活动）。

但是，并非所有类型的对象都可以声明为过程变量。

例如，所有视图都不能声明为过程变量。

原因是我们不想持有对应该与活动一起销毁的对象的引用。

换句话说，当 Activity 被销毁时，该 Activity 中包含的所有视图也会被销毁。如果我们不这样做，并且在 Activity 被销毁后保留对视图的引用，那么垃圾收集器将无法释放资源，并且会发生内存泄漏。

编译器强制执行此要求。

#### 3.2.3 活动变量

这些变量归活动所有。

您应该在 Sub Globals 中声明这些变量。

这些变量是“私有的”，只能从当前活动模块访问。

所有对象类型都可以声明为活动变量。

每次创建活动时，都会调用 Sub Globals（在 Activity\_Create 之前）。

只要活动存在，这些变量就存在。

#### 3.2.4 启动服务

任何非小型 Android 应用程序的开发人员都需要应对的挑战之一是多个可能的入口点。

在几乎所有情况下的开发过程中，应用程序都将从 Main 活动开始。

许多程序以类似于以下的代码开头：

```b4x
Sub Activity_Create (FirstTime As Boolean)
 If FirstTime Then
  SQL.Initialize(...)
  SomeBitmap = LoadBitmap(...)
  '加载应用程序范围资源的附加代码
 End If
End Sub
```

在开发过程中，一切似乎都运行良好。然而，该应用程序“奇怪地”不时在最终用户设备上崩溃。

这些崩溃的原因是操作系统可以从不同的活动或服务启动进程。例如，如果您使用 StartServiceAt 并且操作系统在后台终止该进程。

现在 SQL 对象和其他资源将不会被初始化。

从 B4A v5.20 开始，有一个名为 Starter 服务的新功能，它提供了一个单一且一致的入口点。如果存在 Starter 服务，则该进程将始终从该服务启动。

将创建并启动 Starter 服务，然后才会启动应该启动的活动或服务。

这意味着 Starter 服务是初始化所有应用程序范围资源的最佳位置。

其他模块可以安全地访问这些资源。

Starter 服务应该是所有公共流程全局变量的默认位置。 SQL 对象，从文件中读取的数据和多个活动使用的位图都应该在 Starter 服务的 Service\_Create 子程序中进行初始化。 注意

- Starter 服务由其名称标识。 您可以将名为 Starter 的新服务添加到现有项目中，它将成为程序入口点。
- 这是通过选择项目 \> 添加新模块 \> 服务模块来完成的。
- 这是一项可选功能。 您可以删除 Starter 服务。
- 如果您不希望服务继续运行，您可以在Service\_Start 中调用StopService(Me)。 但是，这意味着该服务将无法处理事件（例如，您将无法使用异步 SQL 方法）。
- 启动服务应该从编译的库中排除。 默认情况下，它的 #ExcludeFromLibrary 属性在服务属性区域中设置为 True。

#### 3.2.5 程序流程

程序流程如下：

- **Main Process\_Globals** 主要模块的 Process\_Globals 例程 在这里，我们为 Main 模块声明所有私有变量和对象。
- **Starter Se****r****vice Process\_Globals** 如果服务存在，它就会运行。
- 在这里，我们声明所有公共进程全局变量和对象，如 SQL，位图等。
- **其他** **Activity Main Process\_Globals** 其他模块的Process\_Globals例程
- 在这里，我们为给定模块声明所有私有变量和对象。
- **Starter Service Service\_Create** 如果服务存在，它就会运行。
- 在这里，我们初始化所有公共进程全局变量和对象，如 SQL，位图等。
- **Starter Se****r****vice Service\_Start** 如果服务存在，它就会运行。
- 我们可以将这个例程留空。
- Globals 在这里，我们为给定的 Activity 声明所有私有变量。

```b4x
Sub Activity_Create
```

这里我们加载布局并初始化代码添加的活动对象

- Activity\_Resume 每次活动更改其状态时都会运行此例程。
- Activity\_Pause 此例程在 Activity 暂停时运行，例如方向更改，启动另一个 Activity 等。

#### 3.2.6 Sub Process\_Globals / Sub Globals

在任何 Activity 中，都应该使用 Process\_Globals 和 Globals 来声明变量。

您还可以设置“简单”变量（数字，字符串和布尔值）的值。

你不应该在那里放任何其他代码。

您应该将代码放在 Activity\_Create 中。

#### 3.2.7 Sub Activity\_Create (FirstTime As Boolean)

创建活动时调用此子程序。

活动已创建

• 当用户首次启动应用程序时

• 设备配置已更改（用户旋转设备）并且活动被破坏

• 当活动在后台并且操作系统决定销毁它以释放内存时。

这个子程序的主要目的是加载或创建布局（以及其他用途）。

FirstTime 参数告诉我们这是否是第一次创建此活动。第一次涉及到当前的进程。

您可以使用 FirstTime 运行与流程变量相关的各种初始化。

例如，如果您有一个包含需要读取的值列表的文件，则可以在 FirstTime 为 True 时读取它，并通过在 Sub Process\_Globals 中声明该列表将列表存储为流程变量

现在我们知道，只要进程存在，这个列表就可用，即使重新创建活动，也不需要重新加载它。

总而言之，你可以测试FirstTime是否为True，然后初始化Activity的Sub Process\_Globals中声明的流程变量。

#### 3.2.8 变量声明总结

我们应该声明哪个变量在哪里以及在哪里初始化我们的变量：

- 您想从多个模块访问的变量和无用户界面对象。
- 像 SQL，地图，列表，位图等。
- 这些必须在 Starter Process\_Globals 中声明为 Public，例如： Sub **Process\_Globals** Public SQL1 As SQL Public Origin = 0 As Int Public MyBitmap As Bitmap End Sub 并在 Starter Service\_Create 中初始化，如： Sub **Service\_Create** SQL1.Initialize(...) MyBitmap.Initialize(...) End Sub
- 一个活动中的所有子程序都可以访问的变量，应该只初始化一次。
- 这些必须在 Activity Process\_Globals 中声明为 Private，例如： Sub **Process\_Globals** Private MyList As List Private MyMap As Map End Sub
- 并在 Activity\_Create 中初始化，如： Sub **Activity\_Create** MyList.Initialize MyMap.Initialize End Sub
- Class 或 Code module 中的变量
- 这些大多被声明为 Private，如果您希望它们可以从 Class 或 Code 模块外部访问，您可以将它们声明为 Public。
- [B4X Booklet CustomViews Booklet](https://www.b4x.com/guides/B4xCustomViews/?page=1) 中详细解释了类模块。
- 用户界面对象
- 这些必须在 Activity 模块中声明，它们在 Globals 中使用，例如： Sub **Globals** Private btnGoToAct2, btnChangeValues As Button Private lblCapital, lblInterest, lblRate As Label End Sub

像 Int，Double String 和 Boolean 这样的简单变量可以直接在声明行中初始化，即使在 Process\_Globals 例程中也是如此。

例子：

```b4x
Public Origin = 0 as Int
```

**不应在 Process\_Globals 例程中编写任何代码！**

#### 3.2.9 Sub Activity\_Resume Sub Activity\_Pause (UserClosed As Boolean)

Activity\_Resume 在 Activity\_Create 完成后或恢复暂停的活动后立即调用（活动移到后台，现在它返回到前台）。

请注意，当您打开不同的活动（通过调用 StartActivity）时，当前活动首先暂停，然后如果需要，将创建另一个活动并（始终）恢复。

每次活动从前台移动到后台时，都会调用 Activity\_Pause。

当 Activity 处于前台并且发生配置更改（这导致 Activity 暂停然后销毁）时，也会调用 Activity\_Pause。

Activity\_Pause 是保存重要信息的最后一个位置。

通常有两种机制可以让您保存活动状态。

仅与当前应用程序实例相关的信息可以存储在一个或多个流程变量中。

其他信息应存储在持久存储（文件或数据库）中。

例如，如果用户更改了某些设置，此时您应该将更改保存到持久存储中。否则更改可能会丢失。

每次活动从前台移动到后台时都会调用 Activity\_Pause。这可能是因为：

1. 开始了不同的活动。

2. 按下主页按钮。

3. 引发了配置更改事件（例如方向更改）。

4. 后退按钮被按下。

在场景 1 和 2 中，活动将被暂停并暂时保存在内存中，因为它预计稍后会被重用。

在场景 3 中，活动将被暂停，销毁，然后再次创建（并恢复）。

在场景 4 中，活动将被暂停并销毁。**按下返回按钮类似于关闭活动。**在这种情况下，您**不**需要保存任何特定于实例的信息（例如 pacman 在 PacMan 游戏中的位置）。

UserClosed 参数在这种情况下为真，在所有其他情况下为假。请注意，当您调用 Activity.Finish 时也是如此。该方法暂停并销毁当前活动，类似于后退按钮。

您可以使用 UserClosed 参数来决定要保存哪些数据以及是否将任何相关的流程变量重置为其初始状态（如果位置是流程变量，则将 pacman 位置移动到中心）。

#### 3.2.10 Activity.Finish / ExitApplication

关于如何以及何时使用 Activity.Finish 和 ExitApplication 的一些解释。

可以在这里找到一篇关于 Android 功能的有趣文章：

[Android 方式的多任务处理](http://android-developers.blogspot.com/2010/04/multitasking-android-way.html)。

**大多数应用程序不应该使用 ExitApplication 而是更喜欢 Activity.Finish 让操作系统决定何时终止进程。**

**仅当您确实需要完全终止该进程时才应使用它。**

我们什么时候应该使用 Activity.Finish 什么时候不应该？

让我们考虑以下没有任何 Activity.Finish 的示例：

- **Main****活动**

```b4x
StartActivity(SecondActivity)
```

- **SecondActivity 活动**

```b4x
StartActivity(ThirdActivity)
```

- **ThirdActivity 活动**
  - 单击返回按钮
  - 操作系统返回上一个活动，SecondActivity
- **SecondActivity 活动**
  - 单击返回按钮
  - 操作系统返回之前的活动，Main
- **Main****活动**
  - 单击返回按钮
  - 操作系统退出程序

现在让我们考虑以下在每个 StartActivity 之前使用 Activity.Finish 的示例：

- **Main活动**

```b4x
Activity.Finish
StartActivity(SecondActivity)
```

- **SecondActivity 活动**

```b4x
Activity.Finish
StartActivity(ThirdActivity)
```

- **ThirdActivity 活动**
  - 单击返回按钮
  - 操作系统退出程序

仅当我们不想使用 Back 按钮返回此活动时，我们才应该在开始另一个活动之前使用 Activity.Finish。

### 3.3 程序流程 B4i

B4i 中的程序流程比 B4A 程序流程简单得多。

当我们运行一个新项目时，我们会得到以下模板：

```b4x
Sub Process_Globals
 'These global variables will be declared once when the application starts.
 'Public variables can be accessed from all modules.
 Public App As Application
 Public NavControl As NavigationController
 Private Page1 As Page

End Sub

Private Sub Application_Start (Nav As NavigationController)
 'SetDebugAutoFlushLogs(True) 'Uncomment if program crashes before all logs are printed.
 NavControl = Nav
 Page1.Initialize("Page1")
 Page1.Title = "Page 1"
 Page1.RootPanel.Color = Colors.White
 NavControl.ShowPage(Page1)
End Sub

Private Sub Page1_Resize(Width As Int, Height As Int)

End Sub

Private Sub Application_Background

End Sub
```

当您启动程序时，例程将按上述顺序执行。

请注意，Page1 的尺寸在 Application\_Start 中是未知的，它们仅在 Page1\_Resize 例程的 Width 和 Height 参数中已知。

如果您想调整视图，您必须在此处进行。

### 3.4 程序流程 B4J

B4J 中的程序流程比 B4A 程序流程简单得多，类似于 B4i。

当我们运行一个新项目时，我们会得到以下模板：

```b4x
Sub Process_Globals
 Private fx As JFX
 Private MainForm As Form
End Sub

Sub AppStart (Form1 As Form, Args() As String)
 MainForm = Form1
 'MainForm.RootPane.LoadLayout("Layout1") '加载布局文件.
 MainForm.Show
End Sub

'返回 true 以允许默认异常处理程序处理未捕获的异常.
Sub Application_Error (Error As Exception, StackTrace As String) As Boolean
 Return True
End Sub
```

当您启动程序时，例程将按上述顺序执行。

如果要在用户调整表单大小时调整节点，则必须为此表单添加 Resize 例程，例如：

```b4x
Private Sub MainForm_Resize (Width As Double, Height As Double)
 '你的代码
End Sub
```

如果您在设计器中使用锚点，则在大多数情况下不需要调整大小事件。

### 3.5 程序流程 B4R

B4R 中的程序流程是直截了当的。

当我们运行一个新项目时，我们会发现这个代码模板：

```b4x
Sub Process_Globals
 '这些全局变量将在应用程序启动时声明一次。
 '可以从所有模块访问公共变量。
 Public Serial1 As Serial
End Sub

Private Sub AppStart
 Serial1.Initialize(115200)
 Log("AppStart")
End Sub
```

运行程序时，会执行 Process\_Globals，然后执行 AppStart。

Serial1.Initialize(115200) 初始化比特率。

```b4x
Log("AppStart")  ' 在日志中写入“AppStart”。
```

### 3.6 程序流程比较 B4A / B4i / B4J

#### 3.6.1 程序启动 B4A / B4i / B4J

**B4A** **B4i** **B4J**

Main Process\_Globals Main Process\_Globals Main Process\_Globals

Starter Process\_Globals

其他 modules Process\_Globals 其他modules Process\_Globals 其他modules Process\_Globals

Starter Service\_Create Main Application\_Start Main AppStart

Starter Service\_Start Main Page1\_Resize Main MainForm\_Resize

Main Globals

Main Activity\_Create

```b4x
FirstTime = True
```

Main Activity\_Resume

#### 3.6.2 旋转装置 B4A / B4i

**B4A** **B4i**

Main Activity\_Pause

Main Globals Main Page1\_Resize

Main Activity\_Create

```b4x
FirstTime = False
```

Main Activity\_Resume

## 4 B4X 语言

### 4.1 表达式

编程语言中的[表达式](http://en.wikipedia.org/wiki/Expression_(programming))是根据特定编程语言的特定优先级和关联规则解释的显式值，常量，变量，运算符和函数的组合，它计算然后产生（返回）另一个值。 这个过程，就像数学表达式一样，被称为求值。 该值可以是各种类型，例如数字，字符串和逻辑（来源 Wikipedia）。

例如，2 + 3 是算术和编程表达式，其计算结果为 5。变量是表达式，因为它是指向内存中值的指针，因此 y + 6 是表达式。 关系表达式的一个示例是 4 = 4，其计算结果为 True（来源 Wikipedia）。

#### 4.1.1 数学表达式

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >运算符</th><th >例子</th><th >优先级</th><th >运算</th></tr>
</thead>
<tbody>
<tr><td >+</td><td >x + y</td><td >3</td><td >添加</td></tr>
<tr><td >-</td><td >x - y</td><td >3</td><td >减法</td></tr>
<tr><td >*</td><td >x * y</td><td >2</td><td >乘法</td></tr>
<tr><td >/</td><td >x / y</td><td >2</td><td >分配</td></tr>
<tr><td >Mod</td><td >x Mod y</td><td >2</td><td >模数</td></tr>
<tr><td >Power</td><td >Power(x,y) xy</td><td >1</td><td >次方</td></tr>
</tbody>
</table>
</div>

优先级：在表达式中，级别 1 的操作在级别 2 的操作之前进行评估，而级别 2 的操作在级别 3 的操作之前进行评估。

例子：

```b4x
4 + 5 * 3 + 2 = 21  >   4 + 15 + 2

(4 + 5) * (3 + 2) = 45  >   9 * 5

(4 + 5)2 * (3 + 2) = 405 >   92 * 5 >   81 * 5
Power(4 + 5, 2) * (3 + 2)
```

11 Mod 4 = 3 \> Mod 是 11 / 4 的余数

233 Power(23, 3) \> 23 的 3 次方

```b4x
-22  = -4
(-2)2  = 4
```

#### 4.1.2 关系表达式

在关系表达式的计算机科学中，运算符测试两个实体之间的某种关系。 这些包括数值相等（例如，5 = 5）和不等式

（例如，4 \>= 3）。

在 B4X 中，这些运算符返回 **True** 或 **False**，这取决于两个操作数之间的条件关系是否成立。

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >运算符</th><th >例子</th><th >用于测试</th></tr>
</thead>
<tbody>
<tr><td >=</td><td >x = y</td><td >两个值的等价</td></tr>
<tr><td >&lt;&gt;</td><td >x &lt;&gt; y</td><td >两个值的否定等价</td></tr>
<tr><td >&gt;</td><td >x &gt; y</td><td >如果左边表达式的值大于右边的值</td></tr>
<tr><td >&lt;</td><td >x &lt; y</td><td >如果左侧表达式的值小于右侧表达式的值</td></tr>
<tr><td >&gt;=</td><td >x &gt;= y</td><td >如果左表达式的值大于或等于右表达式的值</td></tr>
<tr><td >&lt;=</td><td >x &lt;= y</td><td >如果左侧表达式的值小于或等于右侧表达式的值</td></tr>
</tbody>
</table>
</div>

#### 4.1.3 布尔表达式

在计算机科学中，Boolean expression 布尔表达式是在计算时产生Boolean布尔值的表达式，即 **True** 或 **False** 之一。 布尔表达式可以由布尔常量 **True** 或 **False****，**布尔类型变量，布尔值运算符和布尔值函数（来源 Wikipedia）的组合组成。

布尔运算符用于条件语句，例如 IF-Then 和 Select-Case。

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >运算符</th><th >评论</th></tr>
</thead>
<tbody>
<tr><td >Or 或</td><td >布尔 或   Z = X Or Y    Z = True 如果 X 或 Y 等于 True或 布两者都是 True</td></tr>
<tr><td >And 与</td><td >布尔 与   Z = X And Y   Z = True 如果 X 和 Y 都等于 True</td></tr>
<tr><td >Not( ) 非</td><td >布尔 非   X = True      Y = Not(X)   &gt;  Y = False</td></tr>
</tbody>
</table>
</div>

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th ></th><th >Or 或</th><th >And 与</th></tr>
<tr><th >X</th><th >Y</th><th >Z</th><th >Z</th></tr>
</thead>
<tbody>
<tr><td >False</td><td >False</td><td >False</td><td >False</td></tr>
<tr><td >True</td><td >False</td><td >True</td><td >False</td></tr>
<tr><td >False</td><td >True</td><td >True</td><td >False</td></tr>
<tr><td >True</td><td >True</td><td >True</td><td >True</td></tr>
</tbody>
</table>
</div>

### 4.2 标准关键字

并非所有关键字都在 B4R 中可用。

**Abs (Number As Double) As Double**

返回绝对值。

**ACos (Value As Double) As Double**

计算三角反余弦函数。 返回用弧度测量的角度。

**ACosD (Value As Double) As Double**

计算三角反余弦函数。 返回用度数测量的角度。

**Array**

创建指定类型的一维数组。

语法是：Array \[As type\]（值列表）。

如果省略类型，则将创建一个对象数组。

例子：

```b4x
Dim Days() As String  Days = Array As String("Sunday", "Monday", ...)
```

**Asc (Char As Char) As Int**

返回给定字符或字符串中第一个字符的 unicode 代码点。

**ASin (Value As Double) As Double**

计算三角反正弦函数。 返回用弧度测量的角度。

**ASinD (Value As Double) As Double**

计算三角反正弦函数。 返回用度数测量的角度。

**ATan (Value As Double) As Double**

计算三角反正切函数。 返回用弧度测量的角度。

**ATan2 (Y As Double, X As Double) As Double**

计算三角反正切函数。 返回用弧度测量的角度。

**ATan2D (Y As Double, X As Double) As Double**

计算三角反正切函数。 返回用度数测量的角度。

**ATanD (Value As Double) As Double**

计算三角反正切函数。 返回用度数测量的角度。

**BytesToString (Data() As Byte, StartOffset As Int, Length As Int, CharSet As String) As String**

将给定的字节数组解码为字符串。

数据 - 字节数组。

StartOffset - 要读取的第一个字节。

长度 - 要读取的字节数。

CharSet - 字符集的名称。

例子：

```b4x
Dim s As String  s = BytesToString(Buffer, 0, Buffer.Length, "UTF-8")
```

**CallSub (Component As Object, Sub As String) As Object**

调用给定的子程序。 CallSub 可用于调用属于不同模块的子程序。

但是，只有在其他模块没有暂停时才会调用子程序。 在这种情况下，将返回一个空字符串。

您可以使用 IsPaused 来测试模块是否已暂停。

这意味着一个活动不能调用不同活动的子程序。 因为其他活动肯定会暂停。

CallSub 允许活动调用子程序或服务调用活动子程序。

请注意，不能调用代码模块的子程序。

CallSub 也可以用于调用当前模块中的子程序。 在这种情况下，将 Me 作为组件传递。

例子：

```b4x
CallSub(Main, "RefreshData")
```

**CallSub2 (Component As Object, Sub As String, Argument As Object) As Object**

类似于 CallSub。 使用单个参数调用 sub。

**CallSub3 (Component As Object, Sub As String, Argument1 As Object, Argument2 As Object) As Object**

**CallSubDelayed (Component As Object, Sub As String)**

CallSubDelayed 是 StartActivity，StartService 和 CallSub 的组合。

与仅适用于当前正在运行的组件的 CallSub 不同，CallSubDelayed 将在需要时首先启动目标组件。

CallSubDelayed 也可以用于调用当前模块中的子程序。 不是直接调用这些子程序，而是将一条消息发送到消息队列。

处理消息时将调用子程序。 这在您想要在当前子程序“之后”执行某些操作（通常与 UI 事件相关）的情况下很有用。

请注意，如果您在整个应用程序处于后台（没有可见活动）时调用 Activity，则一旦目标活动恢复，子程序将被执行。

**CallSubDelayed2 (Component As Object, Sub As String, Argument As Object)**

类似于 CallSubDelayed。 使用单个参数调用子程序。

**CallSubDelayed3 (Component As Object, Sub As String, Argument1 As Object, Argument2 As Object)**

类似于 CallSubDelayed。 使用两个参数调用子程序。

**Catch**

在 Try 块中抛出的任何异常都将在 Catch 块中被捕获。

调用 LastException 以获取捕获的异常。

语法: Try ... Catch ... End Try

**cE As Double**

e（自然对数底）常数。

**Ceil (Number As Double) As Double**

返回大于或等于指定数字且等于整数的最小双精度数。

**CharsToString (Chars() As Char, StartOffset As Int, Length As Int) As String**

通过从数组中复制字符来创建一个新字符串。

复制从 StartOffset 开始，复制的字符数等于 Length。

**Chr (UnicodeValue As Int) As Char**

返回由给定 unicode 值表示的字符。

**Continue**

停止执行当前迭代并继续下一个迭代。

**Cos (Radians As Double) As Double**

计算三角余弦函数。 以弧度测量的角度。

**CosD (Degrees As Double) As Double**

计算三角余弦函数。 以度为单位测量的角度。

**cPI As Double**

PI 常数。

**CreateMap**

使用给定的键/值对创建一个 地图Map。

语法是： CreateMap (key1: value1, key2: value2, ...)

例子：

```b4x
Dim m As Map = CreateMap("January": 1, "February": 2)
```

**CRLF As String**

换行符。 Chr(10) 的值。

**Dim**

声明一个变量。

语法：

声明一个变量：

Dim变量名 \[As类型\] \[= 表达式\]

默认类型是字符串。

声明多个变量。 所有变量都将是指定的类型。

```b4x
Dim [Const]  ' 变量1 [= 表达式], 变量2 [= 表达式], ..., [As类型]
```

请注意，速记语法仅适用于 Dim 关键字。

例子：Dim a = 1, b = 2, c = 3 As Int

声明一个数组：

```b4x
Dim  ' 变量(排名1, 排名2, ...) [As类型]
```

例子：Dim Days(7) As String 对于零长度数组，可以省略实际排名。

**Exit**

退出最内层循环。

请注意，在 Select 块内退出将退出 Select 块。

**False As Boolean**

**Floor (Number As Double) As Double**

返回小于或等于指定数字且等于整数的最大双精度数。

**For**

语法：

```b4x
For
```

变量 = 值1 To 值2 \[步长间隔\]   ... Next 如果迭代器变量之前未声明，它将是 Int 类型。  或者：  For Each 值 As 类型 In 汇集   ... Next 例子: For i = 1 To 10    Log(i) '将打印 1 到 10（含）。  Next  For Each n As Int In Numbers '数组   Sum = Sum + n  Next

请注意，循环限制只会在第一次迭代之前计算一次。

**GetType (object As Object) As String**

返回表示对象的 java 类型的字符串。

**If**

单线：

```b4x
If
```

条件 Then 真实-声明 \[Else 虚假-声明\]

多行： If 条件 Then 声明 Else If 条件 Then 声明 ... Else 声明 End If

**IIf**

内联如果Inline If - 如果 条件 为 真实，则返回 真值，否则返回 假值。 仅评估相关表达式。

```b4x
IIf (Condition As Boolean, TrueValue As Object, FalseValue As Object)
```

**Is**

测试对象是否属于给定类型。

请注意，当数字转换为对象时，它可能会将其类型更改为不同类型的数字

（例如，Byte 可能会转换为 Int）。

例子：

```b4x
For Each v As View in Page1.RootPanel.GetAllViewsRecursive
 If v Is Button Then
  Dim b As Button = v
  b.Color = Colors.Blue
 End If
Next
```

**IsNumber (Text As String) As Boolean**

测试指定的字符串是否可以安全地解析为数字。

**LoadBitmap (Dir As String, FileName As String) As Bitmap**

加载位图。

请注意，Android 文件系统区分大小写。

如果图像尺寸很大，您应该考虑使用 LoadBitmapSample。

实际文件大小无关紧要，因为图像通常是压缩存储的。

例子：

```b4x
Activity.SetBackgroundImage(LoadBitmap(File.DirAssets, "SomeFile.jpg"))
```

**LoadBitmapResize (Dir As String, FileName As String, Width As Int, Height As Int, KeepAspectRatio As Boolean) As Bitmap**

加载位图并设置其大小。

位图比例将与设备比例相同。

与需要将容器 Gravity 设置为 FILL 的 LoadBitmapSample 不同，当 Gravity 设置为 CENTER 时，LoadBitmapResize 提供更好的结果。

例子：

```b4x
Dim bd As BitmapDrawable = Activity.SetBackgroundImage(LoadBitmapResize(File.DirAssets, "SomeFile.jpg", 100%x, 100%y, True))  ' bd.Gravity = Gravity.CENTER 或者：  Activity.SetBackgroundImage(LoadBitmapResize(File.DirAssets, "SomeFile.jpg", 100%x, 100%y, True)).Gravity = Gravity.CENTER
```

**LoadBitmapSample (Dir As String, FileName As String, MaxWidth As Int, MaxHeight As Int) As Bitmap**

加载位图。

如果 MaxWidth 或 MaxHeight 小于位图尺寸，解码器将对位图进行二次采样。

这可以在加载大图像时节省大量内存。

例子：

```b4x
Panel1.SetBackgroundImage(LoadBitmapSample(File.DirAssets, "SomeFile.jpg", Panel1.Width, Panel1.Height))
```

**Log (Message As String)**

记录一条消息。 可以在 Logs 选项卡中查看日志。

**Logarithm (Number As Double, Base As Double) As Double**

**LogColor (Message As String, Color As Int)**

记录一条消息。 该消息将以指定的颜色显示在 IDE 中。

**Max (Number1 As Double, Number2 As Double) As Double**

返回两个数字之间较大的数字。

**Me As Object**

对于类：返回对当前实例的引用。

对于活动和服务：返回对可与 CallSub，CallSubDelayed 和 SubExists 关键字一起使用的对象的引用。

不能在代码模块中使用。

**Min (Number1 As Double, Number2 As Double) As Double**

返回两个数字之间较小的数字。

**Not (Value As Boolean) As Boolean**

反转给定布尔值的值。

**Null As Object**

**NumberFormat (Number As Double, MinimumIntegers As Int, MaximumFractions As Int) As String**

将指定的数字转换为字符串。

该字符串将至少包含最小整数Minimum Integers和最多最大分数数字Maximum Fractions。

例子： Log(NumberFormat(12345.6789, 0, 2)) '"12,345.68" Log(NumberFormat(1, 3 ,0)) '"001"

**NumberFormat2 (Number As Double, MinimumIntegers As Int, MaximumFractions As Int, MinimumFractions As Int, GroupingUsed As Boolean) As String**

将指定的数字转换为字符串。

该字符串将至少包含最小整数Minimum Integers，最多最大分数数字Maximum Fractions和至少最小分数数字Minimum Fractions。

GroupingUsed - 确定是否对每三个整数进行分组。

例子：

```b4x
Log(NumberFormat2(12345.67, 0, 3, 3, false)) '"12345.670"
```

**Power (Base As Double, Exponent As Double) As Double**

返回基值Base的指数幂Exponent。

**QUOTE As String**

引号字符“。 Chr(34) 的值。

**Regex As Regex**

Regular expressions related methods.

**Return**

从当前子返回并可选择返回给定值。

语法：Return \[值\]

**Rnd (Min As Int, Max As Int) As Int**

返回 Min（包括）和 Max（不包括）之间的随机整数。

**RndSeed (Seed As Long)**

设置随机种子值。

此方法可用于调试，因为它允许您每次都获得相同的结果。

Round (Number As Double) As Long 返回与给定数字最接近的长数字。

**Round2 (Number As Double, DecimalPlaces As Int) As Double**

舍入给定的数字并保留指定的小数位数。

**Select**

将单个值与多个值进行比较。

例子：

```b4x
Dim value As Int  value = 7  Select value    Case 1      Log("One")    Case 2, 4, 6, 8      Log("Even")    Case 3, 5, 7, 9      Log("Odd larger than one")    Case Else      Log("Larger than 9")  End Select
```

**Sender As Object**

返回引发事件的对象。

仅在事件子内部有效。

例子：

```b4x
Sub Button_Click    Dim b As Button    b = Sender    b.Text = "I've been clicked"  End Sub
```

**Sin (Radians As Double) As Double**

计算三角正弦函数。 以弧度测量的角度。

**SinD (Degrees As Double) As Double**

计算三角正弦函数。 以度为单位测量的角度。

**Sleep (Value As Double) As Double**

暂停当前子程序执行并在指定时间后恢复它。

**SmartStringFormatter (Format As String, Value As Object) As String**

智能字符串文字使用的内部关键字。

**Sqrt (Value As Double) As Double**

返回正平方根。

**Sub**

用参数和返回类型声明一个子程序 sub。

语法：子程序名称 \[（参数列表）\] \[作为返回类型\]

参数包括名称和类型。

不应包括数组维度的长度。

例子： Sub **MySub** (FirstName As String, LastName As String, Age As Int, OtherValues() As Double) As Boolean ... End Sub 在此示例中，OtherValues 是一维数组。

返回类型声明与其他声明不同，因为数组括号跟随类型而不是

名称（在这种情况下不存在）。

**SubExists (Object As Object, Sub As String) As Boolean**

测试对象是否包含指定的方法。

如果对象未初始化或不是用户类的实例，则返回 false。

**TAB As String**

制表符。

**Tan (Radians As Double) As Double**

计算三角正切函数。 以弧度测量的角度。

**TanD (Degrees As Double) As Double**

计算三角正切函数。 以度为单位测量的角度。

**True As Boolean**

**Try**

在 Try 块中抛出的任何异常都将在 Catch 块中被捕获。 调用 LastException 以获取捕获的异常。 语法: Try ... Catch ... End Try

**Type**

声明一个结构。

只能在 Sub Globals 或 Sub Process\_Globals 中使用。

句法：

键入类型名称（字段1，字段2，...）

字段包括名称和类型。

例子：

```b4x
Type MyType (Name As String, Items(10) As Int)  Dim a, b As MyType  a.Initialize  a.Items(2) = 123
```

**Until**

循环直到条件为真。

句法： Do Until 条件 ... Loop

**While**

条件为真时循环。

语法： Do While 条件 ... Loop

### 4.3 条件语句

B4X 中提供了不同的条件语句。

#### 4.3.1 If - Then - Else

**If-Then-****Else** 结构允许操作条件测试并根据测试结果执行不同的代码段。

一般情况：

```b4x
If test1 Then
 ' 代码1
Else If test2 Then
 ' 代码2
Else
 ' 代码3
End If
```

**If-Then-Else** 结构的工作原理如下：

1. 到达带有 **If** 关键字的行时，执行**test1**。
1. 如果测试结果为 **True**，则执行 **代码1**，直到带有 **Else** **If** 关键字的那一行。并跳转到**End** **If** 关键字之后的行并继续。
1. 如果结果为 **False**，则执行**test2**。
1. 如果测试结果为**True**，则执行 **代码2**，直到包含 **Else** 关键字的那一行。并跳转到 **End** **If** 关键字之后的行并继续。
1. 如果结果为 **False**，则执行 **代码3** 并在 **End** **If** 关键字后面的行继续。

测试可以是任何类型的条件测试，有两种可能性 **True** 或 **False**。

一些例子：

```b4x
If b = 0 Then
```

a = 0 最简单的 **If-Then** 结构。

```b4x
End If

If b = 0 Then a = 0  ' 相同，但在一行中。

If b = 0 Then
```

a = 0 最简单的 **If-Then-Else** 结构。

```b4x
Else
 a = 1
End If

If b = 0 Then a = 0 Else a = 1  ' 相同，但在一行中。
```

就个人而言，我更喜欢多行的结构，更好的可读性。

几十年前 HP Basic 的一个旧习惯，这个 Basic 每行只接受一条指令。

注意： 以下两个区别：

B4X VB

```b4x
Else If   ElseIf
```

在 B4X 中，**Else** 和**If** 之间有一个空白字符。

一些用户尝试使用这种表示法：

```b4x
If b = 0 Then a = 0 : c = 1
```

B4X 和 VB 之间有很大的不同会导致错误：

上述语句等价于：

B4X VB

```b4x
If b = 0 Then If b = 0 Then
 a = 0  a = 0
End If  c = 1
c = 1 End If
```

以上一行中的冒号字符 ‘：’在B4X 中被视为CarriageReturn CR 字符。

此结构会引发错误。 Sub Plus1 : x = x + 1 : End Sub

您不能在同一行有一个 Sub 声明和 End Sub。

##### 4.3.1.1 布尔求值顺序

在这个例子中：

```b4x
If InitVar2(Var1) and Var1 > Var2 then ....
```

如果 InitVar2(Var1) 返回 false 是停止评估还是没有规则？

它从左到右运行，并在确定结果后立即停止（短路评估）。

这个非常重要。

它允许编写代码，例如：

```b4x
If i < List.Size And List.Get(i) = "abc" Then
```

#### 4.3.2 IIf 内联如果

**IIf** - 内联如果 Inline If，也称为三元如果 *ternary if*，因为它是具有三个参数的运算符。

```b4x
Label1.Text = IIf(EditText1.Text <> "", EditText1.Text, "Please enter value")
```

IIf 基本上相当于这个子：

```b4x
Sub PseudoIIf (Condition As Boolean, TrueValue As Object, FalseValue As Object) As Object
 If Condition = True Then Return TrueValue Else Return FalseValue
End Sub
```

与这个 sub 不同，IIf 关键字将只计算相关表达式。 这意味着此代码将正常工作：

```b4x
Return IIf(List1.Size > 0, List1.Get(0), "List is empty")
```

（还有一个与返回类型有关的细微差别。如果使用新的 As 方法显式设置它，编译器将避免将值转换为 Object 并返回到目标类型。这仅在非常紧凑和长循环中有意义）。

#### 4.3.3 Select - Case

**Select - Case** 结构允许将 **TestExpression** 与其他**表达式**进行比较，并根据 **TestExpression** 和**表达式**之间的匹配执行不同的代码段。

一般情况:

```b4x
Select TestExpression
```

TestExpression 是要测试的表达式。

```b4x
Case ExpressionList1  ExpressionList1
```

是要与 TestExpression 进行比较

```b4x
   ' code1    的表达式列表
Case ExpressionList2  ExpressionList2
```

是要与 TestExpression 进行比较

```b4x
        ' code2    的另一个表达式列表
     Case Else
        ' code3
 End Select

Select - Case
```

结构的工作原理如下：

1. 评估 **TestExpression**。

2. 如果 **ExpressionList1** 中的一个元素与 **TestExpression** 匹配，则执行 **code1** 并在 **End** **Select** 关键字之后的行继续。

3. 如果 **ExpressionList2** 中的一个元素与 **TestExpression** 匹配，则执行 **code2** 并继续 **End** **Select** 关键字之后的行。

4. 对于没有匹配的表达式，**TestExpression** 执行 **code3**

并在 **End** **Select** 关键字之后的行继续。

**TestExpression** 可以是任何表达式或值。

**ExpressionList1** 是任何表达式或值的列表。

例子：

```b4x
Select Value
```

Case 1, 2, 3, 4 Value 变量是一个数值。

```b4x
Select a + b
```

TestExpression 是 a + b 的总和

```b4x
     Case 12, 24

 Select Txt.CharAt(Index)  ' TestExpression 是给定索引处的字符。
     Case "A", "B", "C"

Sub Activity_Touch (Action As Int, X As Float, Y As Float)
    Select Action
      Case Activity.ACTION_DOWN

      Case Activity.ACTION_MOVE

      Case Activity.ACTION_UP

    End Select
End Sub
```

注意。 以下两者之间的差异:

B4X VB

```b4x
Select Value     Select Case Value
    Case 1, 2, 3, 4, 8, 9, 10      Case 1 To 4, 8 To 9
```

在 VB 中，关键字 Case 被添加在 Select 关键字之后。

VB 接受 Case 1 To 4，这在 B4X 中没有实现。

### 4.4 循环结构

B4X 中提供了不同的循环结构。

#### 4.4.1 For - Next

在 **For-Next** 循环中，代码块将被执行一定次数。

例子：

```b4x
For i = n1 To n2 Step n3 i  ' 增量变量
```

n1 初始值

```b4x
' 代码块 n2 终值
```

n3 步

```b4x
Next
```

**For–Next** 循环的工作原理如下：

1. 一开始，增量变量 **i** 等于初始值 **n1**。

```b4x
i = n1
```

1. 执行 **For** 和 **Next** 关键字之间的具体代码。
1. 到达 **Next** 时，增量变量 **i** 增加步长值 **n3**。

```b4x
i = i + n3。
```

1. 程序跳转回 **For**，比较增量变量 **i** 是否小于或等于最终值 **n2**。
- 测试 i \<= n2
1. 如果**是**，程序继续执行第 2 步，即 **For** 关键字之后的行。
1. 如果**否**，程序在 **Next** 关键字后面的行继续。

如果步长值等于“+1”，则不需要步长关键字。

```b4x
For i = 0 To 10  For i = 0 To 10 Step 1
```

是相同

```b4x
Next  Next
```

步长变量可以是负数。

```b4x
For i = n3 To 0 Step -1

Next
```

可以使用 Exit 关键字退出 For - Next 循环。

For i = 0 To 10 10 在本例中，如果变量 a 等于 0

```b4x
 ' code
 If A = 0 Then Exit  ' 然后退出循环。
 ' code
Next
```

**注意:** 以下两者之间的差异

B4X VB

```b4x
Next    Next i
Exit    Exit For
```

在 VB 中：

在 **Next** 关键字之后添加增量变量。

在 **Exit** 关键字之后指定循环类型。

#### 4.4.2 For - Each

它是 For - Next 循环的变体。

例子：

```b4x
For Each n As Type In Array
```

n 变量任何类型或对象

```b4x
Type
```

变量 n 的类型

```b4x
  ' 具体代码  Array 值或对象数组

 Next

For - Each
```

循环的工作原理如下：

1. 一开始，**n** 获取Array中第一个元素的值。

```b4x
n = Array(0)
```

1. 执行 **For** 和 **Next** 关键字之间的具体代码。
1. 当到达 **Next** 时，程序检查 **n** 是否是数组中的最后一个元素。
1. 如果**否**，变量 **n** 获取数组中的下一个值并继续执行步骤 2，即 **For** 关键字之后的行。

```b4x
n = Array(next)
```

1. 如果**是**，程序在 **Next** 关键字后面的行继续。

```b4x
For - Each
```

例子:

```b4x
Private Numbers() As Int
Private Sum As Int

Numbers = Array As Int(1, 3, 5 , 2, 9)

Sum = 0
For Each n As Int In Numbers
 Sum = Sum + n
Next
```

相同的示例，但带有 For - Next 循环:

```b4x
Private Numbers() As Int
Private Sum As Int
Private i As Int

Numbers = Array As Int(1, 3, 5 , 2, 9)

Sum = 0
For i = 0 To Numbers.Length - 1
 Sum = Sum + Numbers(i)
Next
```

此示例显示了 For - Each 循环的强大功能：

```b4x
 For Each lbl As Label In Activity
  lbl.TextSize = 20
 Next

For - Next
```

循环的相同示例：

```b4x
For i = 0 To Activity.NumberOfViews - 1
 Private v As View
 v = Activity.GetView(i)
 If v Is Label Then
  Private lbl As Label
  lbl = v
  lbl.TextSize = 20
 End If
Next
```

#### 4.4.3 Do - Loop

存在几种配置:

```b4x
Do While test test
```

是任何表达式

```b4x
 ' 代码 在 test 为 True 时执行代码
Loop

Do Until test test
```

是任何表达式

```b4x
 ' 代码 执行代码直到 test 为 True
Loop
```

**Do While-Loop** 循环的工作原理如下：

1. 一开始，对 **test** 进行评估。
1. 如果为 **True**，则执行代码
1. 如果 **False** 在 **Loop** 关键字之后的行继续。

**Do Until-Loop** 循环的工作原理如下：

1. 一开始，对 **test** 进行评估。
1. 如果为 **False**，则执行**代码**
1. 如果 **True** 在 **Loop** 关键字之后的行继续。

可以使用 Exit 关键字退出 Do-Loop 结构。

```b4x
Do While test
 ' 代码
 If a = 0 Then Exit  ' 如果 a = 0 则退出循环
 ' 代码
Loop
```

例子：

```b4x
Do Until Loop:
 Private i, n As Int

 i = 0
 Do Until i = 10
  ' 代码
  i = i + 1
 Loop

Do While Loop:
 Private i, n As Int

 i = 0
 Do While i < 10
  ' 代码
  i = i + 1
 Loop
```

读取一个文本文件并填写一个列表：

```b4x
Private lstText As List
Private line As String
Private tr As TextReader

tr.Initialize(File.OpenInput(File.DirInternal, "test.txt"))
lstText.Initialize
line = tr.ReadLine
Do While line <> Null
 lstText.Add(line)
 line = tr.ReadLine
Loop

tr.Close
```

**注意:** 以下两者之间的差异

B4X VB

```b4x
Exit    Exit Loop
```

在 VB 中，循环类型在 **Exit** 关键字之后指定。

VB 还接受以下循环，这些循环在 B4X 中不受支持。

```b4x
Do    Do
  ' 代码     ' 代码
Loop While test  Loop Until test
```

### 4.5 内联转换 As

**As** - 内联转换。 允许从一种类型到另一种类型的内联转换。 一些例子：

```b4x
 Dim Buttons As List = Array(Button1, Button2, Button3, Button4, Button5)
 Dim s As String = Buttons.Get(2).As(B4XView).Text
 Buttons.Get(2).As(B4XView).Text = "abc"
 Dim j As String = $"{
data: {
key1: value1,
complex_key2: {key: value2}
},
items: [0, 1, 2]
}"$

 Dim parser As JSONParser
 parser.Initialize(j)
 Dim m As Map = parser.NextObject
 Dim value1 As String = m.Get("data").As(Map).Get("key1")
 Dim value2 As String = m.Get("data").As(Map).Get("complex_key2").As(Map).Get("key")
```

而且，对于 B4J：

```b4x
Button1.As(JavaObject).RunMethod("setMouseTransparent", Array(True))
```

它也可以与数字一起使用，这在使用 JavaObject 调用外部 API 时特别有用，因为类型需要准确（对于 B4J）：

```b4x
 Log(Me.As(JavaObject).RunMethod("sum", Array((10).As(Float), (20).As(Double))))
 '相当于：
 Dim jme As JavaObject = Me
 Dim f As Float = 10
 Dim d As Double = 20
 Log(jme.RunMethod("sum", Array(f, d)))

#if Java
public double sum(float n1, double n2) {
return n1 + n2;
}
#End If
```

### 4.6 子程序

子程序是一段代码。 它可以是任意长度，并且具有独特的名称和定义的范围（以前面讨论的变量范围的方式）。 在 B4X 代码中，子程序称为“Sub”，相当于其他编程语言中的过程，函数，方法和子程序。 Sub 中的代码行从头到尾执行，如程序流程章节所述。

不建议使用包含大量代码的 Subs，它们的可读性会降低。

#### 4.6.1 声明

子程序通过以下方式声明：

```b4x
Sub CalcInterest (Capital As Double, Rate As Double) As Double
 Return Capital * Rate / 100
End Sub
```

它以关键字 **Sub** 开头，然后是子程序的名称，然后是参数列表，然后是返回类型，并以关键字 **End Sub** 结束。

子程序总是在模块的顶层声明，你不能将两个子程序嵌套在另一个里面。

#### 4.6.2 调用子程序

当你想执行子程序中的代码行时，你只需写下子程序的名称。

例如：

```b4x
Interest = CalcInterest(1234, 5.2)
```

Interest 子程序返回的值。

CalcInterest 子程序名称。

1235 传输到子程序的Capital值。

5.25 传输到子程序的Rate值。

#### 4.6.3 从另一个模块调用子程序

在代码模块中声明的子程序例程可以从任何其他模块访问，但例程的名称必须以声明它的模块的名称为前缀。

示例：如果 CalcInterest 例程在模块 MyModule 中声明，则调用例程必须是：

```b4x
Interest = MyModule.CalcInterest(1234, 5.2)
```

而不是：

```b4x
Interest = CalcInterest(1234, 5.2)
```

#### 4.6.4 命名

基本上，您可以为子程序命名任何对变量合法的名称。 建议使用有意义的名称命名子程序，例如示例中的 **CalcInterest**，这样您可以通过阅读代码来了解它的作用。

您可以添加无限数量的子程序到程序中，但不允许在同一个模块中有两个同名的子程序。

#### 4.6.5 参数

参数 Parameters 可以传输到子程序。 该列表遵循子程序名称。 参数列表放在括号中。

参数类型应直接在列表中声明。

```b4x
Sub CalcInterest (Capital As Double, Rate As Double) As Double
 Return Capital * Rate / 100
End Sub
```

在 B4X 中，参数是按值传输 by value 的，而不是按引用传输 by reference 的。

#### 4.6.6 返回值

子程序可以返回一个值，这可以是任何对象。

返回值是使用 Return 关键字完成的。

返回值的类型添加在参数列表之后。

```b4x
Sub CalcInterest(Capital As Double, Rate As Double) As Double
 Return Capital * Rate / 100
End Sub
```

您可以返回任何对象。

```b4x
Sub InitList As List
 Private MyList As List
 MyList.Initialize

 For i = 0 To 10
  MyList.Add("Test" & i)
 Next
 Return MyList
End Sub
```

如果要返回一个数组，则需要在对象类型的末尾添加一个括号。

```b4x
Sub StringArray As String ()
 Public strArr(2) As String
 strArr(0) = "Hello"
 strArr(1) = "world!"
 Return strArr
End Sub
```

如果要返回多维数组，则需要为每个补充维度添加逗号。

一个逗号表示二维数组。

```b4x
Sub StringMatrix As String (,)
 Public strMatrix(2,2) As String
 strMatrix(1,1) = "Hello world!"
 Return strMatrix
End Sub
```

### 4.7 可恢复子程序

可恢复子程序 (Resumable Subs) 是 B4A v7.00 / B4i v4.00 / B4J v5.50 中添加的一项新功能。它大大简化了异步任务的处理。

（此功能是无堆栈[协程](https://en.wikipedia.org/wiki/Coroutine)的变体。）

您可以在[论坛](https://www.b4x.com/android/forum/threads/b4x-resumable-subs-sleep-wait-for.78601/)中找到更多示例。

可恢复子程序的特殊功能是它们可以暂停，而无需暂停执行线程，稍后再恢复。

程序不会等待可恢复子程序继续。其他事件将照常引发。

任何具有一个或多个 Sleep 或 Wait For 调用的子程序都是可恢复子程序。

IDE 在子程序声明旁边显示此指示符：

```b4x
Private Sub CountDown(Start As Int)
 For i = Start To 0 Step -1
  Label1.Text = i
  Sleep(1000)
 Next
End Sub
```

#### 4.7.1 Sleep

暂停当前子执行并在指定时间后恢复。

```b4x
Sleep (Milliseconds As Int) Milliseconds,  time delay in milliseconds.
```

例子：

```b4x
Sleep(1000)
```

使用 Sleep 很简单：

```b4x
Log(1) Sleep(1000) Log(2)
```

潜艇将暂停 1000 毫秒，然后恢复。 您可以调用 Sleep(0) 来实现最短的暂停。这可用于刷新 UI。它是 DoEvents 的一个很好的替代方案（B4J 和 B4i 中不存在 DoEvents，在 B4A 中应避免使用）。

```b4x
Sub VeryBusySub
 For i = 1 To 10000000
  '做点什么
  If i Mod 1000 = 0 Then Sleep(0) '允许 UI 每 1000 次迭代刷新一次。
 Next
 Log("finished!")
End Sub
```

#### 4.7.2 Wait For

B4X 编程语言是事件驱动的。异步任务在后台运行，并在任务完成时引发事件。

使用新的 Wait For 关键字，您可以在当前子程序中处理事件。

例如，此代码将等待 GoogleMap Ready 事件（B4J 示例）：

```b4x
Sub AppStart (Form1 As Form, Args() As String)
 MainForm = Form1
 MainForm.RootPane.LoadLayout("1") 'Load the layout file.

 gmap.Initialize("gmap")
 Pane1.AddNode(gmap.AsPane, 0, 0, Pane1.Width, Pane1.Height)
 MainForm.Show
 Wait For gmap_Ready '<----------------
 gmap.AddMarker(10, 10, "Marker")
End Sub
```

使用 FTP 的稍微复杂一点的示例：

列出远程文件夹中的所有文件，然后下载所有文件：

```b4x
Sub DownloadFolder (ServerFolder As String)   FTP.List(ServerFolder)   Wait For FTP_ListCompleted (ServerPath As String, Success As Boolean, Folders() As      FTPEntry, Files() As FTPEntry) '<----   If Success Then     For Each f As FTPEntry In Files       FTP.DownloadFile(ServerPath & f.Name, False, File.DirApp, f.Name)       Wait For FTP_DownloadCompleted (ServerPath2 As String, Success As Boolean) '<----       Log($"File ${ServerPath2} downloaded. Success = ${Success}"$)      Next   End If   Log("Finish") End Sub
```

当调用 Wait For 关键字时，子程序会暂停，内部事件调度程序会在事件发生时将其恢复。如果事件从未发生，则子程序将永远不会恢复。程序仍将完全响应。

如果稍后使用同一事件调用 Wait For，则新的子程序实例将取代前一个。

假设我们要创建一个下载图像并将其设置为 ImageView 的子程序：

```b4x
'坏例子。不要使用。
Sub DownloadImage(Link As String, iv As ImageView)
 Dim job As HttpJob
 job.Initialize("", Me) 'note that the name parameter is no longer needed.
 job.Download(Link)
 Wait For JobDone(job As HttpJob)
 If job.Success Then
  iv.SetImage (job.GetBitmap) 'replace with iv.Bitmap = job.GetBitmap in B4A / B4i
 End If
 job.Release
End Sub
```

如果我们调用它一次，它就会正常工作（更准确地说，如果我们在前一次调用完成之前不再调用它）。

如果我们像这样调用它：

```b4x
DownloadImage("https://www.b4x.com/images3/android.png", ImageView1)
DownloadImage("https://www.b4x.com/images3/apple.png", ImageView2)
```

然后只会显示第二幅图像，因为第二次调用 Wait For JobDone 将覆盖前一个图像。

这将我们带到了 Wait For 的第二种变体。

为了解决这个问题，Wait For 可以根据事件发送者区分事件。

这是通过一个可选参数完成的： *Wait For* (\<sender\>) \<event signature\> 例子：

```b4x
'很好的例子。使用。
Sub DownloadImage(Link As String, iv As ImageView)
   Dim job As HttpJob
   job.Initialize("", Me) 'note that the name parameter is no longer needed.
   job.Download(Link)
   Wait For (job) JobDone(job As HttpJob)
   If job.Success Then
     iv.SetImage (job.GetBitmap) 'replace with iv.Bitmap = job.GetBitmap in B4A / B4i
   End If
   job.Release
End Sub
```

通过上述代码，每个可恢复的子实例将等待不同的事件，并且不会受到其他调用的影响。

不同之处在于 Wait For 行：

坏的： Wait For JobDone(job As HttpJob)

好的： Wait For (job) JobDone(job As HttpJob)

#### 4.7.3 代码流

```b4x
Sub S1
 Log("S1: A")
 S2
 Log("S1: B")
End Sub

Sub S2
 Log("S2: A")
 Sleep(0)
 Log("S2: B")
End Sub
```

输出为： S1: A S2: A S1: B S2: B

每当调用 Sleep 或 Wait For 时，当前子程序都会暂停。这相当于调用 Return。

#### 4.7.4 等待可恢复子程序任务完成

当一个子程序调用第二个可恢复子程序时，第一个子程序中的代码将在第一个 Sleep 或 Wait For 调用（在第二个子程序中）之后继续执行。 如果您想等待第二个子程序完成，那么您可以从第二个子程序引发一个事件并在第一个子程序中等待它：

```b4x
Sub FirstSub
 Log("FirstSub started")
 SecondSub
 Wait For SecondSub_Complete
 Log("FirstSub completed")
End Sub

Sub SecondSub
 Log("SecondSub started")
 Sleep(1000)
 Log("SecondSub completed")
 CallSubDelayed(Me, "SecondSub_Complete")
End Sub
```

日志： FirstSub started SecondSub started SecondSub completed FirstSub completed 注意：

- 使用 CallSubDelayed 比使用 CallSub 更安全。如果第二个子程序从未暂停（例如，如果仅根据某些条件调用 Sleep），CallSub 将失败。

- 这里有一个假设，即 FirstSub 在完成之前不会再次被调用。

#### 4.7.5 可恢复子程序返回值

可恢复子程序可以返回一个 *ResumableSub* 值。

例子：

```b4x
Sub Button1_Click
 Sum(1, 2)
 Log("after sum") End Sub

Sub Sum(a As Int, b As Int)
 Sleep(100) '这将导致代码流返回到父级
 Log(a + b) End Sub
```

输出:

```b4x
after sum
3
```

这就是为什么不能简单地返回一个值的原因。

**解决方案。**

可恢复的子程序可以返回一个名为 ResumableSub 的新类型。其他子程序可以使用此值等待子程序完成并获取所需的返回值。

```b4x
Sub Button1_Click    Wait For(Sum(1, 2)) Complete (Result As Int)    Log("result: " & Result)    Log("after sum") End Sub  Sub Sum(a As Int, b As Int) As ResumableSub    Sleep(100)    Log(a + b)    Return a + b End Sub
```

输出：

```b4x
3 result: 3 after sum
```

上述 Button1\_Click 代码等效于：

```b4x
Sub Button1_Click    Dim rs As ResumableSub = Sum(1, 2)    Wait For(rs) Complete (Result As Int)    Log("result: " & Result)    Log("after sum") End Sub
```

所需步骤如下：

1. 将 As ResumableSub 添加到可恢复子签名中。
1. 使用您想要返回的值调用 Return。
1. 在调用子程序中，使用 Wait For (\<sub here\>) Complete (Result As \<matching type\>) 调用可恢复子程序

注意事项和提示：

- 如果您不需要返回值但仍想等待可恢复子程序完成，则从可恢复子程序返回 Null，并将调用子程序中的类型设置为 Object。
- 多个子程序可以安全地调用可恢复子程序。完成事件将到达正确的父级。
- 您可以在其他模块中等待可恢复子程序（在 B4A 中，它仅与类相关）。
- 可以更改结果参数名称。

#### 4.7.6 B4A 仅限 KeyPress 和 Wait For MsgBox2Async

在 B4A 中，通常会检查“返回”键，以防止用户无意中退出程序。

您可以使用此代码：

```b4x
Sub Activity_KeyPress (KeyCode As Int) As Boolean '返回 True 以使用事件
 Select KeyCode
  Case KeyCodes.KEYCODE_BACK
   OpenMsgBox
   Return True
  Case Else
   Return False
 End Select
End Sub

Sub OpenMsgBox
 Private Answ As Int

 Msgbox2Async("Do you want to exit?", "E x i t", "Yes", "", "No", Null, False)
 Wait For Msgbox_Result (Answ As Int)
 If Answ = DialogResponse.POSITIVE Then
  Activity.Finish
 End If
End Sub
```

#### 4.7.7 DoEvents 已弃用 !

从 B4A v7.0 开始，DoEvents 调用将出现以下警告：

**DoEvents 已弃用。它可能导致稳定性问题。改用 Sleep(0)（如果确实需要）。**

DoEvents 的目的是允许在主线程繁忙时更新 UI。DoEvents 与模式对话框实现共享相同的实现，是一种低级实现。它访问进程消息队列并运行一些等待消息。

随着 Android 的发展，消息队列的处理变得更加复杂和脆弱。

弃用 DoEvents 的原因是：

1. 它是不稳定问题的主要来源。它可能导致难以调试的崩溃或 ANR（应用程序无响应）对话框。请注意，这也适用于模式对话框（例如 Msgbox 和 InputList）。
1. 有更好的方法可以让主线程保持空闲。例如，使用[异步 SQL 方法](https://www.b4x.com/android/forum/threads/b4x-sql-with-wait-for.79532/)而不是同步方法。
1. 它没有执行许多开发人员期望它执行的操作。由于它仅处理与 UI 相关的消息，因此大多数事件无法通过 DoEvents 调用引发。
1. 现在可以调用 Sleep 暂停当前子进程，并在处理完等待消息后恢复它。[Sleep 实现](https://www.b4x.com/android/forum/threads/b4x-resumable-subs-sleep-wait-for.78601/)与 DoEvents 完全不同。它不保留线程。而是在保留子进程状态的同时释放线程。
- 与仅处理与 UI 相关的消息的 DoEvents 不同，使用 Sleep 将处理所有消息并引发其他事件。（请注意，使用 Wait For 等待事件比在循环中调用 Sleep 更好。）
- 话虽如此，DoEvents 仍然存在，现有应用程序将完全像以前一样工作。

#### 4.7.8 对话框

模态对话框 = 保持主线程直到对话框关闭的对话框。

如上所述，模态对话框与 DoEvents 共享相同的实现。因此建议改用新的异步对话框。

使用 [Wait For](https://www.b4x.com/android/forum/threads/b4x-resumable-subs-sleep-wait-for.78601/) 实际上是一个简单的更改：

而不是：

```b4x
Dim res As Int = Msgbox2("Delete?", "Title", "Yes", "Cancel", "No", Null)
If res = DialogResponse.POSITIVE Then
 '...
End If
```

您应该使用：

```b4x
Msgbox2Async("Delete?", "Title", "Yes", "Cancel", "No", Null, False)
Wait For Msgbox_Result (Result As Int)
If Result = DialogResponse.POSITIVE Then
 '...
End If
```

*Wait For* 不会占用主线程。相反，它会保存当前子状态并释放它。当用户单击其中一个对话框按钮时，代码将恢复。

其他类似的新方法有：MsgboxAsync，InputListAsync 和 InputMapAsync。 除了 MsgboxAsync 之外，新方法还添加了一个新的 *可取消* 参数。如果该参数为真，则可以通过单击返回键或在对话框外部关闭对话框。这是旧方法的默认行为。

由于其他代码可以在异步对话框可见时运行，因此可能会同时出现多个对话框。

如果这种情况与您的应用相关，那么您应该在 Wait For 调用中设置发送方过滤器参数：

```b4x
Dim sf As Object = Msgbox2Async("Delete?", "Title", "Yes", "Cancel", "No", Null, False)
Wait For (sf) Msgbox_Result (Result As Int)
If Result = DialogResponse.POSITIVE Then
 '...
End If
```

这允许显示多条消息并且结果事件将被正确处理。

#### 4.7.9 带有Wait For的 SQL

新的可恢复子功能使得处理大型数据集变得更简单，同时对程序响应能力的影响最小。 插入数据的新标准方式是：

```b4x
For i = 1 To 1000
 SQL1.AddNonQueryToBatch("INSERT INTO table1 VALUES (?)", Array(Rnd(0, 100000)))
Next
Dim SenderFilter As Object = SQL1.ExecNonQueryBatch("SQL")
Wait For (SenderFilter) SQL_NonQueryComplete (Success As Boolean)
Log("NonQuery: " & Success)
```

步骤如下：

- 为每个应发出的命令调用 AddNonQueryToBatch。

- 使用 ExecNonQueryBatch 执行命令。这是一种异步方法。命令将在后台执行，完成后将引发 NonQueryComplete 事件。

- 此调用返回一个可用作发送方筛选器参数的对象。这很重要，因为可能有多个后台批处理执行正在运行。使用筛选器参数，在所有情况下，正确的 Wait For 调用都会捕获事件。

- 请注意，SQL1.ExecNonQueryBatch 在内部开始和结束事务。

##### 4.7.9.1 查询

在大多数情况下，查询速度会很快，因此应与 SQL1.ExecQuery2 同步发出。但是，如果查询速度很慢，则应切换到 SQL1.ExecQueryAsync：

```b4x
Dim SenderFilter As Object = SQL1.ExecQueryAsync("SQL", "SELECT * FROM table1", Null)
Wait For (SenderFilter) SQL_QueryComplete (Success As Boolean, rs As ResultSet)
If Success Then
 Do While rs.NextRow
  Log(rs.GetInt2(0))
 Loop
 rs.Close
Else
 Log(LastException)
End If
```

与前一种情况一样，ExecQueryAsync 方法返回一个用作发送方过滤器参数的对象。

提示：

1. B4A 中的 ResultSet 类型扩展了 Cursor 类型。如果愿意，您可以将其更改为 Cursor。使用 ResultSet 的优点是它与 B4J 和 B4i 兼容。
1. 如果查询返回的行数很大，则 Do While 循环在调试模式下会很慢。您可以将其放在不同的子项目中并清理项目（Ctrl + P），以使其更快：

```b4x
 Wait For (SenderFilter) SQL_QueryComplete (Success As Boolean, rs As ResultSet)
 If Success Then
  WorkWithResultSet(rs)
 Else
  Log(LastException)
 End If
End Sub

Private Sub WorkWithResultSet(rs As ResultSet)
 Do While rs.NextRow
  Log(rs.GetInt2(0))
 Loop
 rs.Close
End Sub
```

这与可恢复子系统中当前已禁用的调试器优化有关。

在发布模式下，两种解决方案的性能将相同。

##### 4.7.9.2 B4J

- 需要 jSQL v1.50+ ([https://www.b4x.com/android/forum/threads/updates-to-internal-libaries.48274/#post-503552](https://www.b4x.com/android/forum/threads/updates-to-internal-libaries.48274/)).
- 建议将日志模式设置为WAL：[https://www.b4x.com/android/forum/t...ent-access-to-sqlite-databases.39904/#content](https://www.b4x.com/android/forum/t...ent-access-to-sqlite-databases.39904/)

#### 4.7.10 注意事项和提示

- 在大多数情况下，可恢复子程序在发布模式下的性能开销应该微不足道。在调试模式下，开销可能会更大。（如果这成为一个问题，则将代码中运行缓慢的部分移至从可恢复子程序调用的其他子程序。）
- 等待事件处理程序先于常规事件处理程序。
- 可恢复子程序不会创建额外的线程。代码由主线程或服务器解决方案中的处理程序线程执行。

### 4.8 事件

在面向对象编程中，我们有可以对不同用户操作（称为事件）做出反应的对象。

对象可以引发的事件的数量和类型取决于对象的类型。

#### 4.8.1 B4A

在安卓中，用户界面对象被称为“视图”。

不同视图的事件摘要：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th class="cell-wide" colspan="18">Events事件</th></tr>
<tr><th >Views 视图</th><th >Click</th><th >LongClick</th><th >Touch</th><th >Down</th><th >Up</th><th >KeyPress</th><th >KeyUp</th><th >ItemClick</th><th >ItemLongClick</th><th >CheckedChange</th><th >EnterPressed</th><th >FocusChanged</th><th >TextChanged</th><th >ScrollChanged</th><th >ValueChanged</th><th >TabChanged</th><th >OverrideUrl</th><th >PageFinished</th></tr>
</thead>
<tbody>
<tr><td >Activity</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >CheckBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >EditText</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >HorizontalScrollView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Label</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ListView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Panel</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >RadioButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ScrollView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >SeekBar</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td></tr>
<tr><td >Spinner</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TabHost</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ToggleButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >WebView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
</tbody>
</table>
</div>

最常见的事件是：

**Click** 当用户点击视图时引发事件。

例子： Sub **Button1\_Click** ' 您的代码 End Sub

**LongClick** 当用户点击视图并按住一段时间时引发事件。 例子： Sub **Button1\_LongClick** ' 您的代码 End Sub

**Touch** (Action As Int, X As Float, Y As Float) 当用户触摸屏幕时引发事件。 处理三种不同的操作： - Activity.ACTION\_DOWN, 用户触摸屏幕。 - Activity.ACTION\_MOVE, 用户移动手指而不离开屏幕。 - Activity.ACTION\_UP, 用户离开屏幕。 给出了手指位置的 X 和 Y 坐标。

例子：

```b4x
Sub Activity_Touch (Action As Int, X As Float, Y As Float)   Select Action   Case Activity.ACTION_DOWN     ' 您的 DOWN 操作代码   Case Activity.ACTION_MOVE     ' 您的 MOVE 行动代码   Case Activity.ACTION_UP     ' 您的 UP 行动代码   End Select End Sub
```

**CheckChanged** (Checked As Boolean) 当用户点击 CheckBox 或 RadioButton 时引发的事件 如果视图被选中，则 Checked 等于 True，如果未选中，则 Checked 等于 False。 例子： Sub **CheckBox1\_CheckedChange**(Checked As Boolean) If Checked = True Then ' 您的代码（如果已检查） Else ' 您的代码（如果未检查） End If End Sub

**KeyPress** (KeyCode As Int) As Boolean 当用户按下物理或虚拟按键时引发事件。

KeyCode 是所按下按键的代码，您可以使用 KeyCodes 关键字获取它们。 ![B4A](images/fig-007.png) 事件可以返回：

- True，事件已被“消耗”，操作系统认为事件已执行，不会采取进一步行动。

- False，事件未被消耗，并传输到系统进行进一步操作。

例子：

```b4x
Sub Activity_KeyPress(KeyCode As Int) As Boolean   Private Answ As Int   Private Txt As String      If KeyCode = KeyCodes.KEYCODE_BACK Then ' 检查 KeyCode 是否为 Back Key     Txt = "Do you really want to quit the program ?"     Answ = Msgbox2(Txt,"A T T E N T I O N","Yes","","No",Null)' 消息框     If Answ = DialogResponse.POSITIVE Then  ' 如果返回值为 Yes，则       Return False    ' 返回 = False 事件 不会被消耗     Else     '    我们离开程序       Return True    ' 返回 = True 事件 将被消耗以避免     End If     '               退出程序   End If End Sub
```

#### 4.8.2 B4i

在 iOS 中，用户界面对象被称为“视图”。

不同视图的事件摘要：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th class="cell-wide" colspan="15">Events 事件</th></tr>
<tr><th >Views 视图</th><th >Click</th><th >LongClick</th><th >BeginEdit</th><th >EndEdit</th><th >EnterPressed</th><th >TextChanged</th><th >Touch</th><th >Resize</th><th >ScrollChanged</th><th >ValueChanged</th><th >ItemSelected</th><th >IndexChanged</th><th >OverrideUrl</th><th >PageFinished</th></tr>
</thead>
<tbody>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TextField</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TextView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Label</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Panel</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ScrollView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Slider</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Picker</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td></tr>
<tr><td >Stepper</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Switch</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >SegmentedControl</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >Slider</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Stepper</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >WebView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
</tbody>
</table>
</div>

最常见的事件是：

**Click** 当用户点击视图时引发事件。 例子： Private Sub **Button1\_Click** ' 您的代码 End Sub

**LongClick** 当用户点击视图并按住一段时间时引发事件。 例子： Private Sub **Button1\_LongClick** ' 您的代码 End Sub

**Touch** (Action As Int, X As Float, Y As Float) 当用户触摸屏幕上的面板时引发事件。 处理三种不同的操作： - Panel.ACTION\_DOWN, 用户触摸屏幕。 - Panel.ACTION\_MOVE, 用户移动手指而不离开屏幕。 - Panel.ACTION\_UP, 用户离开屏幕。 手指位置的 X 和 Y 坐标以点为单位给出，而不是以像素为单位。 例子： Private Sub **Panel\_Touch** (Action As Int, X As Float, Y As Float) Select Action Case Panel.ACTION\_DOWN ' 您的 DOWN操作代码 Case Panel.ACTION\_MOVE ' 您的 MOVE 行动代码 Case Panel.ACTION\_UP ' 您的 UP 行动代码 End Select End Sub

#### 4.8.3 B4J

用户界面对象在 Java 中被称为“节点”(Nodes)。

不同节点的事件摘要：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th class="cell-wide" colspan="19">Events</th></tr>
<tr><th >Nodes</th><th >Action</th><th >FocusChanged</th><th >MouseClicked</th><th >MouseDragged</th><th >MouseMoved</th><th >MouseEntered</th><th >MouseExited</th><th >MousePressed</th><th >MouseReleased</th><th >Resize</th><th >CheckedChange</th><th >SelectedIndexChangedd</th><th >ValueChange</th><th >SelectedChange</th><th >H / VScrollChanged</th><th >TabChanged</th><th >TextChanged</th><th >PageFinished</th><th >Touch</th></tr>
</thead>
<tbody>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Canvas</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >CheckBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ChoiceBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ComboBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Label</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ListView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Pane</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >RadioButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ScrollPane</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Slider</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Spinner</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TabPane</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td></tr>
<tr><td >TextArea</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >TextField</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ToggleButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >WebView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
</tbody>
</table>
</div>

最常见的事件是：

**Action** 当用户点击节点（按钮或文本字段）时引发事件。 例子： Private Sub **Button1\_Action** ' 您的代码 End Sub

**FocusChanged** (HasFocus As Boolean) 当节点获得或失去焦点时引发事件。 例子： Private Sub **TextField****1\_FocusChanged** (HasFocus As Boolean) ' 您的代码 End Sub

**MouseClicked** (EventData As MouseEvent) 当用户点击节点时引发事件。 例子： Private Sub **Pane1\_MouseClicked** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseDragged** (EventData As MouseEvent) 当用户拖动节点（按下按钮移动）时引发事件。

类似于 B4A Touch 事件中的 ACTION\_MOVE。 例子： Private Sub **Pane1\_MouseDragged** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseEntered** (EventData As MouseEvent) 当用户进入节点时引发的事件。 例子： Private Sub **Pane1\_MouseEntered** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseExited** (EventData As MouseEvent) 当用户退出节点时引发的事件。 例子： Private Sub **Pane1\_MouseExited** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseMoved** (EventData As MouseEvent) 当用户移动到节点上（没有按下按钮）时引发事件。 例子： Private Sub **Pane1\_MouseMoved** (EventData As MouseEvent) ' 您的代码 End Sub

**MousePressed** (EventData As MouseEvent) 当用户按下节点时引发事件。

类似于 B4A Touch 事件中的 ACTION\_DOWN。 例子： Private Sub **Pane1\_MousePressed** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseReleased** (EventData As MouseEvent) 当用户释放节点时引发事件。

类似于 B4A Touch 事件中的 ACTION\_UP。 例子： Private Sub **Pane1\_MouseReleased** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseEvent** MouseEvent 对象中包含的数据：

**ClickCount** 返回与此事件相关的点击次数。

**Consume** 消耗当前事件并阻止其被节点父级处理。

**MiddleButtonDown** 如果中间按钮当前处于按下状态，则返回 true。

**MiddleButtonPressed** 如果中间按钮负责引发当前点击事件，则返回 true。

**PrimaryButtonDown** 如果主按钮当前处于按下状态，则返回 true。

**PrimaryButtonPressed** 如果主按钮负责引发当前点击事件，则返回 true。

**SecondaryButtonDown** 如果辅助按钮当前处于按下状态，则返回 true。

**SecondaryButtonPressed** 如果辅助按钮负责引发当前点击事件，则返回 true。

**X** 返回与节点边界相关的 X 坐标。

**Y** 返回与节点边界相关的 Y 坐标。 例子： Private Sub **pnlMain\_MouseMoved** (EventData As MouseEvent) Private x, y As Int If EventData.MiddleButtonPressed = True Then x = EventData.X y = EventData.Y ' 其他代码 End If End Sub

**Touch** (Action As Int, X As Float, Y As Float) 当用户“触摸”屏幕时引发事件。

此事件类似于 B4A 和 B4i 中的触摸事件。 处理三种不同的操作： - Pane1.TOUCH\_ACTION\_DOWN, 用户触摸屏幕。 - Pane1.TOUCH\_ACTION\_MOVE, 用户移动手指而不离开屏幕。 - Pane1.TOUCH\_ACTION\_UP, 用户离开屏幕。 给出了鼠标光标位置的 X 和 Y 坐标。 例子： Sub **Pane1****\_Touch** (Action As Int, X As Float, Y As Float) Select Action Case Pane1.TOUCH\_ACTION\_DOWN ' 您的 DOWN行动代码 Case Pane1.TOUCH\_ACTION\_MOVE ' 您的 MOVE 行动代码 Case Pane1.TOUCH\_ACTION\_UP ' 您的 UP 行动代码 End Select End Sub 或 Sub **Pane1\_Touch** (Action As Int, X As Float, Y As Float) Select Action Case 0 'DOWN ' 您的 DOWN行动代码 Case 2 'MOVE ' 您的 MOVE 行动代码 Case 1 'UP ' 您的 UP 行动代码 End Select End Sub

#### 4.8.4 B4R

在 B4R 中，只有 Pin 和 Timer 对象会引发事件：

- Pin **StateChanged** (State As Boolean) 当引脚改变其状态时引发事件。 例子： Sub Pin1\_StateChanged(State As Boolean) ' 您的代码 End Sub
- Timer **Tick** 每隔给定间隔引发事件 例子： Private Timer1 As Timer Timer1.Initialize("Timer1\_Tick",1000) Sub **Timer1\_Tick** ' 您的代码 End Sub 请注意，B4R 中的初始化方法与其他 B4X 产品不同。
- 您必须声明完整的子名称，如 "Timer1\_Tick"，而不是像其他产品中那样声明 "Timer1"。

#### 4.8.5 用户界面摘要

“标准”用户界面对象。

这显示了三个操作系统之间的差异。

一些不作为标准对象存在的视图/节点可以作为 CustomViews 存在于其他操作系统中。您应该查看论坛。

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >View / node</th><th >B4A</th><th >B4i</th><th >B4J</th></tr>
</thead>
<tbody>
<tr><td >Activity</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >CheckBox</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >EditText</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >HorizontalScrollView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Label</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ListView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Panel</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >RadioButton</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ScrollView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >SeekBar</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >Spinner</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TabHost</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ToggleButton</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >WebView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TextField</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TextView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >ScrollView 与 B4A 2D 不同</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Slider</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Picker</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Stepper</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Switch</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >SegmentedControl</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Canvas  独立节点</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ChoiceBox</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ComboBox</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Pane  类似于 B4A 和 B4i 中的面板</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ScrollPane  similar to ScrollView</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TabPane</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TextArea</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
</tbody>
</table>
</div>

对于跨平台项目，您可以查看 [B4X 跨平台项目](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)手册和更具体的[第 4 章。兼容性 B4A B4i B4J XUI](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)。

### 4.9 库

库为 B4X 添加了更多对象和功能。

其中一些库随 B4X 产品一起提供，是标准开发系统的一部分。

其他库通常由用户开发，可以下载（仅限注册用户）以向 B4X 开发环境添加补充功能。

当您需要一个库时，您必须：

- 如果您已经有该库，请在 Libs 选项卡中检查它。

- 对于其他库，请检查它是否是最新版本。

您可以在文档页面 [B4A](https://www.b4x.com/android/documentation.html)，[B4i](https://www.b4x.com/b4i/documentation.html)，[B4J](https://www.b4x.com/b4j/documentation.html)，[B4R](https://www.b4x.com/b4r/documentation.html) 中查看版本

或在论坛中的 [Libraries Google 表格](https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m_ywBoJvZ47gSTVAuN_X04SI0_XBw/edit)中查看。

要查找库文件，请在您的互联网浏览器中使用类似 [http://www.b4x.com/search?query=betterdialogs+library](http://www.b4x.com/search?query=betterdialogs+library)

的查询。

- 如果**是**，则检查列表中的库以将其选中。 ![库](images/fig-008.png)

- 如果**不是**，请下载库，解压并将

\<库名称\>.jar 和 \<库名称\>.xml 文件复制到给定产品的附加库文件夹。

如果是 B4XLibrary，请将 \<库名称\>.b4xlib 文件复制到附加库\\B4X 文件夹。

- 右键单击 Lib 区域，然后单击 ![库](images/fig-009.png) 并选中列表中的库以将其选中。 ![库](images/fig-010.png)

#### 4.9.1 标准库

标准 B4X 库保存在 B4X 程序文件夹中的 Libraries 文件夹中。

通常位于：

C:\\Program Files\\Anywhere Software\\B4A\\Libraries

C:\\Program Files\\Anywhere Software\\B4i\\Libraries

C:\\Program Files\\Anywhere Software\\B4J\\Libraries

C:\\Program Files\\Anywhere Software\\B4R\\Libraries

#### 4.9.2 附加库文件夹

附加库由两个文件组成：*xxx*.jar 和 *xxx*.xml 文件。

B4X 库只有一个文件 *xxx.b4xlib*。

对于附加库，需要设置一个特殊文件夹以将它们保存在其他地方。

此文件夹必须具有以下结构：

![附加库文件夹](images/fig-011.png) B4A 附加库文件夹。

B4i 附加库文件夹。

B4J 附加库文件夹。

B4R 附加库文件夹。

[B4X 库](https://www.b4x.com/guides/B4XLanguage.html)文件夹。

代码片段文件夹。B4X 文件夹中的子文件夹。

B4X 库 XML 文件的文件夹。

每个产品一个子文件夹：B4A，B4i，B4J，B4R 以及用于 B4X 库的另一个 B4X。

当您安装 B4X 产品的新版本时，所有标准库都会自动更新，但附加库不会包含在内。特殊文件夹的优点是您无需关心它们，因为安装新版本的 B4X 时此文件夹不会受到影响。

附加库不会随新版本的 B4X 系统更新。

当 IDE 启动时，它首先在 B4X 的 Libraries 文件夹中查找可用的库，然后在附加库文件夹中查找。![附加库文件夹](images/fig-012.png)

要设置特殊的附加库文件夹，请单击 IDE 菜单上的“工具/配置路径”。

在我的系统中，我添加了一个 B4XlibXMLFiles 文件夹用于存放 XML 帮助文件。

标准库和附加库都有一个 XML 文件。B4X 库没有。

但是，如果您使用 [B4X 帮助查看器](https://www.b4x.com/android/forum/threads/b4x-help-viewer.46969/)，您会对这些帮助文件感兴趣（如果它们可用）。B4X 帮助查看器在 [B4X 帮助工具手册](https://www.b4x.com/guides/B4XHelpTools/?page=18)中有说明。

您可以使用此工具为 b4xlib 库创建 xml 文件：[b4xlib – XML 生成](https://www.b4x.com/android/forum/threads/tool-b4xlib-xml-generation.101450/)。

##### 4.9.2.1 路径配置 B4A

![路径配置 B4A](images/fig-013.png)

输入文件夹名称并点击 ![路径配置 B4A](images/fig-014.png) .

##### 4.9.2.2 路径配置 B4i

![路径配置 B4i](images/fig-015.png)

##### 4.9.2.3 路径配置 B4J

![路径配置 B4J](images/fig-016.png)

##### 4.9.2.4 路径配置 B4R

![路径配置 B4R](images/fig-017.png)

#### 4.9.3 B4X 库 \*.b4xlib

B4X 库是 B4A 8.80，B4i 5.50 和 B4J 7.00 中引入的跨平台库。

这些库包含跨平台类，无需编译为库。

B4XLibraries 在 [B4X 自定义视图手册](https://www.b4x.com/guides/B4XCustomViews.html)中进行了说明。

B4X 库是一个简单的 zip 文件，具有以下结构：

- 代码模块。支持所有类型，包括活动和服务。
- 文件，包括布局文件。
- 可选清单文件，具有以下字段：
  - 版本
  - 作者
  - DependsOn（所需库的列表），支持的平台。字段可以在平台之间共享，也可以是特定于平台的。
- 代码片段文件夹，其中包含特定于库的代码片段。

文件和代码模块也可以是特定于平台的。

创建 B4X 库非常简单。您只需创建一个包含这些资源的 zip 文件。Zip 文件扩展名应为 b4xlib。就这样。

请注意，可以从 B4X 库中提取源代码。

B4X 库与“库”选项卡中的所有其他库一样出现。

示例：AnotherDatePicker.b4xlib

zip 文件结构：

![B4X 库 *.b4xlib](images/fig-018.png)

*Files*包含所有需要的文件，即示例中的三个布局文件。

![B4X 库 *.b4xlib](images/fig-019.png)

*AnotherDatePicker.bas* 是跨平台自定义视图文件。

*Manifest.txt* 包含：

Version=2.00 版本号。

B4J.DependsOn=jXUI, jDateUtils 用于 B4J 的库。

B4A.DependsOn=XUI, DateUtils 用于 B4A 的库。

B4i.DependsOn=iXUI, iDateUtils 用于 B4i 的库。

将 xxx.b4xlib 文件复制到AdditionalLibaries\\B4X 文件夹。

如果有 xxx.xml 文件，则不能将其保存在那里，而应保存在另一个文件夹中。

B4XLibraries 在 [B4X 自定义视图手册](https://www.b4x.com/guides/B4XCustomViews/?page=1)中有说明。

#### 4.9.4 加载和更新库

在 B4X 网站上可以找到官方和附加库的列表以及相关帮助文档的链接：

B4A Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

B4i Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

B4J Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

B4R Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

Or in the [B4X Libraries Google sheet](https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m_ywBoJvZ47gSTVAuN_X04SI0_XBw/edit).

要查找库文件，请在您的互联网浏览器中使用类似 [http://www.b4x.com/search?query=betterdialogs+library](http://www.b4x.com/search?query=betterdialogs+library)

的查询。

要加载或更新库，请按照以下步骤操作：

将库 zip 文件下载到某处。

把它解压。

将 xxx.jar 和 xxx.xml 文件复制到

B4X 库文件夹（用于标准 B4X 库）

附加库文件夹 附加库文件夹（用于附加库）。

右键单击 [库管理器选项卡](https://www.b4x.com/guides/B4XIDE/?page=110)，然后单击 ![加载和更新库](images/fig-009.png) 并选择库。 ![加载和更新库](images/fig-010.png)

#### 4.9.5 错误消息“您是否缺少库引用？”

如果您收到类似这样的消息，则意味着您忘记检查 Lib Tab 列表中的指定库！

![错误消息“您是否缺少库引用？”](images/fig-020.png)

#### 4.9.6 在哪里可以找到库？

要查找库，您可以：

• 在论坛中搜索其名称。

• 或查看在线库索引。

##### 4.9.6.1 在线库索引

您可以通过以下链接查看在线库索引：[https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m\_ywBoJvZ47gSTVAuN\_X04SI0\_XBw/edit#gid=0](https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m_ywBoJvZ47gSTVAuN_X04SI0_XBw/edit)

截屏：

![在线库索引](images/fig-021.png)

![在线库索引](images/fig-022.png)

您将找到：

• 库名称。

• 简短描述。

• 文件名（不带扩展名）和相关平台。

• 上次更新：最新版本和更新日期。

• 作者

• IDE 评论此评论将显示在库管理器中的 IDE 中。

• 论坛链接：此链接将引导您进入找到库的论坛主题。

### 4.10 字符串操作

#### 4.10.1 B4A, B4i, B4J 字符串

B4A，B4i 和 B4J 允许像其他 Basic 语言一样进行字符串操作，但有一些区别。

这些操作可以直接在字符串上完成。

示例：

```b4x
txt = "123,234,45,23"
txt = txt.Replace(",", ";")
```

结果：123;234;45;23

不同的功能包括：

**CharAt(Index)** 返回给定索引处的字符。

**CompareTo(Other)** 按字典顺序将该字符串与其他字符串进行比较。

**Contains(SearchFor)** 测试字符串是否包含给定的 SearchFor 字符串。

**EndsWith(Suffix)** 如果字符串以给定的后缀子字符串结尾，则返回 True。

**EqualsIgnoreCase(Other)** 如果两个字符串相等（忽略大小写），则返回 True。

**GetBytes(Charset)** 将 Charset 字符串编码为新的字节数组。

**IndexOf(SearchFor)** 返回字符串中 SearchFor 第一次出现的索引。索引从 0 开始。如果未找到任何结果，则返回 -1。

**IndexOf2(SearchFor, Index)** 返回字符串中 SearchFor 第一次出现的索引。从给定的索引开始搜索。

索引从 0 开始。如果未找到任何结果，则返回 -1。

**LastIndexOf(SearchFor)** 返回字符串中 SearchFor 第一次出现的索引。搜索从字符串的末尾开始，然后前进到开头。 索引从 0 开始。如果未找到任何结果，则返回 -1。

**LastIndexOf2(SearchFor)** 返回字符串中 SearchFor 第一次出现的索引。搜索从给定的索引开始并前进到开头。

索引从 0 开始。如果未找到任何结果，则返回 -1。

**Le****n****g****th** 返回字符串的长度，字符数。

**Replace(Target, Replacement)** 返回用 Replacement 替换所有出现的 Target 后产生的新字符串。

**StartsWith(Prefix)** 如果此字符串以给定的前缀开头，则返回 True。**Substring(BeginIndex)** 返回一个新字符串，它是原始字符串的子字符串。 新的字符串将包含 BeginIndex 处的字符并延伸到字符串的末尾。

**Substring2(BeginIndex,** **EndIndex)** 返回一个新字符串，它是原始字符串的子字符串。新字符串将包含 BeginIndex 处的字符并延伸到 EndIndex 处的字符，但不包括最后一个字符。 请注意，EndIndex 是结束索引，而不是其他语言中的长度。

**ToLowerCase** 返回将该字符串小写化后的新字符串。

**ToUpperCase** 返回将该字符串大写后的新字符串。

**Trim** 返回原始字符串的副本，不包含任何前导或尾随空格。

**注意：**字符串函数区分大小写。

如果您想使用不区分大小写的函数，则应使用 ToLowerCase 或 ToUpperCase。

例子：

```b4x
NewString = OriginalString.ToLowerCase.StartsWith("pre")
```

#### 4.10.2 字符串连接

连接字符串的连接字符是：&

例子：

- 字符串 Private MyString As String MyString = "aaa" & "bbb" & "ccc" 结果： aaabbbccc
- 字符串和数字 MyString = "$: " & 1.25 结果： $: 1.25
- 字符串和变量，它可以是另一个字符串或数字。 Private Val As Double Val = 1.25 MyString = "$: " & Val 结果： $: 1.25

不要与 VB 语法混淆：

```b4x
MyString = "aaa" + "bbb" + "ccc"
```

这不管用！

#### 4.10.3 B4A, B4i, B4J 字符串生成器

StringBuilder 是一个可变字符串，与不可变的常规字符串不同。

当您需要连接多个字符串时，StringBuilder 特别有用。

下面的代码演示了StringBuilder的性能提升：

```b4x
Dim start As Long  start = DateTime.Now  '常规字符串  Dim s As String  For i = 1 To 5000    s = s & i  Next  Log(DateTime.Now - start)  '字符串生成器  start = DateTime.Now  Dim sb As StringBuilder  sb.Initialize  For i = 1 To 5000    sb.Append(i)  Next  Log(DateTime.Now - start)
```

在真实设备上测试，第一个“for 循环”大约需要 20 秒，第二个需要不到十分之一秒。

原因是代码：s = s & i 每次迭代都会创建一个新字符串（字符串是不可变的）。

方法 StringBuilder.ToString 将对象转换为字符串。

##### 4.10.3.1 StringBuilder 方法

```b4x
Append (Text As String) As StringBuilder
```

在末尾附加指定文本。

返回相同的对象，因此您可以链接方法。

示例：  sb.Append("First line").Append(CRLF).Append("Second line")

**Initialize**

初始化对象。 例子： Dim sb As StringBuilder sb.Initialize sb.Append("The value is: ").Append(其他变量).Append(CRLF)

```b4x
Insert (Offset As Int, Text As String) As StringBuilder
```

在指定偏移量处插入指定文本。

**IsInitialized** As Boolean

是否已初始化为布尔值

**Length** As Int \[只读\]

返回字符数。

```b4x
Remove (StartOffset As Int, EndOffset As Int) As StringBuilder
```

删除指定的字符。

StartOffset - 要删除的第一个字符。

EndOffset - 结束索引。此字符不会被删除。

**ToString** As String

将对象转换为字符串。

#### 4.10.4 智能字符串文字

“智能字符串”文字是标准字符串文字的更强大版本。

它具有三个主要优点：

1. **支持多行字符串**：无需使用换行连接符，直接在 $"..."$ 中编写多行。

2. **无需转义引号**：内部的双引号和单引号不需要转义，使含引号文本更易编写。

3. **支持字符串插值**：可以在字符串中直接嵌入 B4X 代码表达式，编译时会被替换为实际数值。

智能字符串文字以 $" 开头，以 "$" 结尾。

**示例 - 基本用法**：

```b4x
Dim greeting As String = $"Hello, world!"
Log($"The answer is: ${42}"$)
```

**示例 - 含引号文本**：

```b4x
Log($"他说：“不需要转义” $"$)
```

##### 4.10.4.1 字符串插值

智能字符串可以保存零个或多个带有代码的占位符。占位符可以轻松格式化。

占位符以 $\[可选格式化程序\]{ 开头，以 } 结尾：

```b4x
Log($"5 * 3 = ${5 * 3}"$) '5 * 3 = 15
```

您可以在占位符内放置任何您喜欢的代码。

```b4x
Dim x = 1, y = 2, z = 4 As Int Log($"x = ${x}, y = ${y}, z = ${Sin(z)}"$) 'x = 1, y = 2, z = -0.7568024953079282
```

这是一个编译时功能。例如，您无法从文件加载字符串。

##### 4.10.4.2 数字格式化程序

数字格式化程序允许您设置整数的最小数量和小数的最大数量。它类似于 NumberFormat 关键字。

数字格式化程序结构：MinIntegers.MaxFractions。MaxFractions 组件是可选的。

示例：

```b4x
Dim h = 2, m = 15, s = 7 As Int Log($"剩余时间 $2{h}:$2{m}:$2{s}"$) '剩余时间 02:15:07 Log($"10 / 7 = $0.3{10 / 7}"$) '10 / 7 = 1.429 Log($"$1.2{"该值不是数字!"}"$) 'NaN
```

##### 4.10.4.3 其他格式化程序

请注意，格式化程序不区分大小写。

**Date** - 相当于 DateTime.Date:

```b4x
Log($"当前日期为 $date{DateTime.Now}"$) '当前日期为 02/02/2015
```

**Time** - 相当于 DateTime.Time:

```b4x
Log($"当前时间为 $time{DateTime.Now}"$) '当前时间为 11:17:45
```

**DateTime** - 相当于 DateTime.Date & " " & DateTime.Time:

```b4x
Log($"当前时间为 $DateTime{DateTime.Now}"$) '当前时间为 02/02/2015 11:18:36
```

**XML** - 转义五个 XML 实体 (", ', \<, \>, &):

```b4x
Dim UserString As String = $"它会破坏您的解析器 ><'"&?"$ Log($"  ' 用户输入是： $xml{UserString}"$) '用户输入是：它会破坏您的解析器 &gt;&lt;&#39;&quot;&amp;?
```

这对于 html 内容也很有用。

#### 4.10.5 B4A, B4i 字符序列 CS生成器

CharSequence 是 Android SDK 中的原生接口。它是字符串类型的底层表示，提供比 String 更多的底层操作功能。

**String 是 CharSequence 的一种实现**：在 B4A/B4i/B4J 中，普通的 String 变量可以 wherever CharSequence 期望的地方使用。

CharSequence 还有其他实现，它们提供了更多功能，允许我们格式化字符串、添加图像，甚至使文本的某些部分可点击。

从 B4A v6.80 开始，许多方法都接受 CharSequence 而不是 String。现有代码将正常工作，因为您可以传递常规字符串。但是，您现在还可以传递更有趣的 CharSequence。

**库开发人员请注意**：如果您的库调用与 CharSequence 一起使用的 API，那么您应该将方法签名更改为使用 CharSequence 而不是 String。这将允许开发人员格式化文本并使用高级样式。

本节介绍 CSBuilder 对象，它是创建带有样式的 CharSequence 的主要方式。

CSBuilder 与 StringBuilder 类似。它不是构建字符串，而是构建包含样式信息的 CharSequence。这使其非常适合创建带有颜色、粗体、下划线和其他格式的动态文本。

使用它非常简单，因为几乎所有方法都会返回对象本身。这使我们能够链接方法调用，创建简洁、可读的代码。

##### 4.10.5.1 文本

文本始终使用 Append 方法附加。您可以链接多个 Append 调用来构建复杂的文本字符串。

```b4x
Private cs As CSBuilder
cs = cs.Initialize.Color(Colors.Red).Append("Hello World!").PopAll
Label1.Text = cs
```

![文本](images/fig-023.png) 默认背景颜色可能因 Android 版本的不同而不同。

CSBuilder 的几乎所有方法都会返回对象本身。这使我们能够链接方法调用。

文本始终使用 Append 方法附加。

可以设置各种属性。设置属性标记样式跨度的开始。

##### 4.10.5.2 颜色

可以使用 SetColor 方法设置文本颜色。颜色可以是预定义的 Colors 常量，也可以是自定义 RGB 值。

```b4x
' 设置红色文本
cs = cs.Initialize.Color(Colors.Red)

' 或者使用自定义颜色
cs = cs.Initialize.Color(Colors.RGB(255, 128, 0))
```

```b4x
' 链接颜色和文本
cs = cs.Color(Colors.Blue).Append("Blue text").Pop
```

```b4x
' 完整示例：红色粗体文本
Private cs As CSBuilder
cs = cs.Initialize.Color(Colors.Red).Append("错误!").PopAll
Label1.Text = cs
```

##### 4.10.5.3 粗体和样式

CSBuilder 提供了多种样式选项。最常用的包括：

- **Bold** - 粗体
- **Italic** - 斜体
- **Underline** - 下划线
- **Strikethrough** - 删除线

```b4x
' 粗体文本
cs = cs.Bold.Append("重要提示").Pop

' 斜体和下划线
cs = cs.Italic.Underline.Append("警告").Pop
```

```b4x
' 完整样式链接示例
Private cs As CSBuilder
cs = cs.Initialize.Bold.Color(Colors.Green).Append("成功!").Italic.Underline.PopAll
Log(cs)
```

##### 4.10.5.4 Pop 和 PopAll 方法

这些方法用于结束当前的样式跨度，以便应用新的样式。

- **Pop** - 结束最后添加的跨度（尚未结束）
- **PopAll** - 结束所有打开的跨度。始终在末尾调用 PopAll 以确保所有跨度都已关闭，这很方便

```b4x
' 明确弹出属性的示例：
Label1.Text = cs.Initialize.Color(Colors.Red).Append("Hello ").Pop.Append("World!").PopAll
```

```b4x
' 两次弹出：第一次移除绿色，第二次移除粗体样式
cs.Append("World!").PopAll
' 也可以设置为活动标题
Activity.Title = cs
' 和 Toast 消息以及其他地方...
ToastMessageShow(cs, True)
```

##### 4.10.5.5 高级用法示例

```b4x
' 创建彩色加粗的链接文本
Private cs As CSBuilder
cs = cs.Initialize.Color(Colors.Blue).Bold.Append("点击这里").Pop
' 可以将其设置为超链接监听器
Button1.SetText(cs)
' 或使用在需要 CharSequence 的地方

' 创建包含多种样式的列表项目
Private cs As CSBuilder
cs = cs.Initialize.Append("￥").Bold.Color(Colors.Red).Append(" 100.00").Pop
.Append("
").Append("状态: ").Italic.Color(Colors.Gray).Append("完成").PopAll
Label1.Text = cs

' 创建带有删除线的文本
Private cs As CSBuilder
cs = cs.Initialize.Strikethrough.Append("原价: ¥200").Pop
.Append(" ").Append("现价: ¥100").Bold.Color(Colors.Red).PopAll
Log(cs)
```

##### 4.10.5.6 CSBuilder 与 String 的转换

```b4x
' CSBuilder 转换为 String
Dim s As String = cs.PopAll

' String 转换为 CSBuilder (需要重新构建样式)
Private newCs As CSBuilder
newCs = newCs.Initialize.Append("新文本")
```

##### 4.10.5.7 常见使用场景

1. **错误和警告消息**：使用红色粗体突出显示重要信息
2. **成功确认**：使用绿色表示操作完成
3. **超链接文本**：创建可点击的文本区域
4. **日志输出**：以不同颜色区分信息类型
5. **UI 标签**：在标签中混合应用不同的样式
6. **Toast 消息**：带有彩色文本的 Toast 消息
7. **活动标题**：带有样式的动态标题

CSBuilder 是 B4A/B4i 开发中处理带样式动态文本的强大工具。掌握其用法可以显著提升应用的用户界面质量和信息展示效果.

---
title: "B4X 语言"
description: "B4X 语言（B4X 手册简体中文版）"
source_title: "B4X Language"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4XLanguage.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "pilot"
---

# B4X 语言

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4A 12.80 · B4i 8.50 · B4J 10.00 · B4R 4.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4X Language](https://www.b4x.com/guides/B4XLanguage.html)

本中文版由现有《B4X语言 V2.5 简体》译稿整理为 Markdown，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

## 1 B4X 平台

B4X是一套适用于不同平台的编程语言。

B4X套件支持比任何其他工具更多的平台

ANDROID | IOS | WINDOWS | MAC | LINUX | ARDUINO | RASPBERRY PI | ESP8266 |

和更多...

**B4A** ![B4X 平台](images/fig-001.png) **Android** B4A 是一款 **100%** **免费**的安卓应用程序开发工具，它包括快速开发任何类型的安卓应用程序所需的所有功能。

**B4i** ![B4X 平台](images/fig-002.png) **iOS** B4i 是原生 iOS 应用程序的开发工具。

B4i 遵循与 B4A 相同的概念，允许您重用大部分代码并为安卓和 iOS 构建应用程序。

**B4J** ![B4X 平台](images/fig-003.png) **Java / Windows / Mac / Linux / Raspberry PI** B4J 是一款 **100%** **免费**的桌面，服务器和物联网解决方案开发工具。

使用 B4J，您可以轻松创建桌面应用程序 (UI)，控制台程序（非 UI）和服务器解决方案。

- 编译后的应用程序可以在 Windows，Mac，Linux 和 ARM 板（如树莓派）。

**B4R** ![B4X 平台](images/fig-004.png) **Arduino / ESP8266** B4R 是 **100%** **免费**的原生 Arduino 和 ESP8266 程序开发工具。 B4R 遵循其他 B4X 工具的相同概念，提供简单而强大的开发工具。

B4R，B4A，B4J 和 B4i 共同构成物联网 (IoT) 的最佳开发解决方案。

**B4XPages** B4XPage 是 B4A，B4i 和 B4J 的内部库，允许轻松开发跨平台程序。

B4XPages 在 B4XPages 跨平台项目手册中有详细的解释。

即使您只想在一个平台上进行开发，使用 B4XPage 库也很有趣，它使程序流程更简单，尤其是对于 B4A。

## 2 变量与对象

**变量**是赋予某些已知或未知数量或信息的符号名称，目的是允许名称独立于它所代表的信息使用。 计算机源代码中的变量名通常与数据存储位置相关联，因此也与它的内容相关联，这些变量名可能会在程序执行过程中发生变化（来源 Wikipedia）。

有两种类型的变量：原始类型和非原始类型。

原语包括数字类型：Byte，Short，Int，Long，Float 和 Double。

原语还包括：布尔值和字符。

### 2.1 变量类型

**B4A****，****B4i****，****B4J**

类型列表及其范围：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >B4X</th><th >类型</th><th >最小值</th><th >最大值</th></tr>
</thead>
<tbody>
<tr><td >Boolean</td><td >布尔值</td><td >False</td><td >True</td></tr>
<tr><td rowspan="2">Byte</td><td rowspan="2">整数  8 bits</td><td >- 2 7</td><td >2 7 - 1</td></tr>
<tr><td >-128</td><td >127</td></tr>
<tr><td rowspan="2">Short</td><td rowspan="2">整数16 bits</td><td >- 2 15</td><td >2 15 -1</td></tr>
<tr><td >- 32768</td><td >32767</td></tr>
<tr><td rowspan="2">Int</td><td rowspan="2">整数32 bits</td><td >- 2 31</td><td >2 31 -1</td></tr>
<tr><td >-2147483648</td><td >2147483647</td></tr>
<tr><td rowspan="2">Long</td><td rowspan="2">长整数 64 bits</td><td >- 2 63</td><td >2 63 -1</td></tr>
<tr><td >-9223372036854775808</td><td >9223372036854775807</td></tr>
<tr><td rowspan="2">Float</td><td rowspan="2">浮点数 32 bits</td><td >- 2 -149</td><td >(2 -2 -23) * 2 127</td></tr>
<tr><td >1.4E-45</td><td >3.4028235E38</td></tr>
<tr><td rowspan="2">Double</td><td rowspan="2">双精度数<br>64 bits</td><td >- 2 -1074</td><td >(2 -2 -52) * 2 1023</td></tr>
<tr><td >2.2250738585072014E-308</td><td >1.7976931348623157E308</td></tr>
<tr><td >Char</td><td >字符</td><td ></td><td ></td></tr>
<tr><td >String</td><td >字符数组</td><td ></td><td ></td></tr>
</tbody>
</table>
</div>

**B4R**

类型列表及其范围：

数字类型：

<div class="table-wrap">
<table class="doc-table">
<tbody>
<tr><td >Byte</td><td >0 - 255</td><td ></td></tr>
<tr><td >Int (2 bytes)</td><td >-32,768 – 32,768</td><td >类似于其他 B4X 工具中的 Short 类型。</td></tr>
<tr><td >UInt (2 bytes)</td><td >0 – 65,535</td><td >B4R 专用。</td></tr>
<tr><td >Long (4 bytes)</td><td >-2,147,483,648 - 2,147,483,647</td><td >类似于其他 B4X 工具中的 Int 类型。</td></tr>
<tr><td >ULong (4 bytes)</td><td >0 - 4,294,967,295</td><td >B4R 专用。</td></tr>
<tr><td >Double (4 bytes)</td><td >4字节浮点</td><td >类似于其他 B4X 工具中的 Float 类型。</td></tr>
<tr><td class="cell-wide" colspan="3">Float 与 Double 相同。Short 与 Int 相同。</td></tr>
</tbody>
</table>
</div>

以上在所有板上都是正确的，包括 Arduino Duo。

其他类型:

**Boolean** True或False。 实际上，它被保存为一个值为 1 或 0 的字节。

**String**字符串由以空字节结尾的字节数组组成（值为 0 的字节).

**Object**对象可以保存其他类型的值。

原始类型总是按值传递给其他子程序或分配给其他变量。例如:

```b4x
Sub S1
 Private A As Int
```

A = 12 变量 A = 12

S2(A) 它按值传递给例程 S2

```b4x
 Log(A) ' 打印 12 变量 A 仍然等于 12，即使 B 在例程 S2 中改变了。
End Sub

Sub S2(B As Int)  ' 变量 B = 12
```

B = 45 其值更改为 B = 45

```b4x
End Sub
```

所有其他类型，包括原始类型数组和字符串，都归类为非原始类型。

当您将非原始类型传递给子程序或将其分配给不同的变量时，将传递引用的副本。

这意味着数据本身不会重复。

它与通过引用传递略有不同，因为您无法更改原始变量的引用。

所有类型都可以视为对象。

Lists和Maps之类的Collections与Objects一起使用，因此可以存储任何值。

下面是一个常见错误的示例，其中开发人员试图将多个数组添加到列表中:

```b4x
Private arr(3) As Int
Private List1 As List
List1.Initialize
For I = 1 To 5
 arr(0) = I * 2
 arr(1) = I * 2
 arr(2) = I * 2
 List1.Add(arr)  '将整个数组添加为单个项目
Next
arr = List1.Get(0)  '获取列表中的第一项
Log(arr(0)) '这里会打印什么？？？
```

您可能预计它打印 2。但是，它会打印 10。

我们创建了一个数组并将该数组的 5 个引用添加到列表中。

单个数组中的值是上次迭代中设置的值。

为了解决这个问题，我们需要在每次迭代时创建一个新数组。

这是通过每次迭代调用 Private 来完成的:

```b4x
Private arr(3) As Int '在这种情况下，这个称呼是多余的。
Private List1 As List
List1.Initialize
For i = 1 To 5
  Private arr(3) As Int
 arr(0) = i * 2
 arr(1) = i * 2
 arr(2) = i * 2
 List1.Add(arr) '将整个数组添加为单个物品
Next
arr = List1.Get(0) '从列表中获取第一个物品
Log(arr(0)) '将打印 2
```

### 2.2 变量名称

除了保留字外，您可以为变量指定任何名称。

变量名必须以字母开头，并且必须由以下字符 A-Z，a-z，0-9 和下划线“\_”组成，不能有空格，不能有括号等。

变量名不区分大小写，这意味着 Index 和 index 指的是同一个变量。

但是给它们起有意义的名字是一种很好的做法。

例子:

Interest = Capital \* Rate / 100 是有意义

n1 = n2 \* n3 / 100 没有意义

对于视图(B4A, B4i), 节点(B4J), 在名称中添加一个定义其类型的三个字符的前缀很有用。

例子:

lblCapital lbl \> Label Capital \>目的

edtInterest edt \> EditText Interest \>目的

btnNext btn \> Button Next \>目的

### 2.3 声明变量

#### 2.3.1 简单变量

变量声明为Private或者Public关键词后跟变量名和 As 关键词然后是变量类型。详情请看范围章节.

存在着Dim 关键词, 这是为了兼容性而维护的。

例子:

```b4x
Private Capital As Double
```

将三个变量声明为 Double,

```b4x
Private Interest As Double
```

双精度数。

```b4x
Private Rate As Double

Private i As Int
```

声明三个变量为Int, 整数。

```b4x
Private j As Int
Private k As Int

Private lblCapital As Label
Private lblInterest As Label
```

将三个变量声明为标签视图。

```b4x
Private lblRate As Label

Private btnNext As Button
```

将两个变量声明为按钮视图。

```b4x
Private btnPrev As Button
```

也可以用简短的方式声明相同的变量。

```b4x
Private Capital, Interest, Rate As Double
Private i, j, k As Int
Private lblCapital, lblInterest, lblRate As Label
 Private btnNext, btnPrev As Button
```

变量名用逗号分隔，后跟类型声明。

以下变量声明有效:

```b4x
Private i = 0, j = 2, k = 5 As Int

Private txt = "test" As String, value = 1.05 As Double, flag = False As Boolean
```

如果我们想在代码中使用它们，就必须声明视图名称。

例如，如果我们要在代码中更改 Label 视图中的文本，例如

```b4x
lblCapital.Text = "1200",
```

我们需要通过它的名字lblCapital来引用这个Label view, 这是通过Private声明完成的。

如果我们从未在代码中的任何地方引用此 Label 视图，则不需要声明。

对该视图使用事件例程也不需要声明。

要将值分配给变量，请写入其名称后跟等号再后跟值，例如:

```b4x
Capital = 1200
LastName = "SMITH"
```

请注意，对于 Capital，我们只写了 1200，因为 Capital 是一个数字。

但是对于LastName，我们写了"SMITH"，因为LastName是一个字符串。

字符串必须始终写在双引号之间。

#### 2.3.2 数组变量

数组是可以通过索引选择的数据或对象的集合。 数组可以有多个维度。

声明包含Private或Public关键字，后跟变量名LastName，方括号(50)之间的项目数，关键字As 和变量类型String。

有关详细信息，请参阅范围章节。 存在Dim关键字，这是为了兼容性而维护的。

**注意：****B4R** **只支持一维数组！**

例子:

```b4x
Public LastName(50) As String  ' 一维字符串数组，物品总数 50。
Public Matrix(3, 3) As Double  ' 二维数组Doubles，物品总数 9。
Public Data(3, 5, 10) As Int  ' 三维整数数组，物品总数 150。
```

数组中每个维度的第一个索引是 0。

```b4x
LastName(0), Matrix(0,0), Data(0,0,0)
```

最后一个索引等于每个维度中的项目数减 1。

```b4x
LastName(49), Matrix(2,2), Data(2,4,9)

Public LastName(10) As String
Public FirstName(10) As String
Public Address(10) As String
Public City(10) As String
```

或者

```b4x
Public LastName(10), FirstName(10), Address(10), City(10) As String
```

此示例显示如何访问三维数组中的所有项目。

```b4x
Public Data(3, 5, 10) As Int

For i = 0 To 2
 For j = 0 To 4
  For k = 0 To 9
   Data(i, j, k) = ...
  Next
 Next
Next
```

声明数组的一种更通用的方法是使用变量。

```b4x
Public NbPers = 10 As Int
Public LastName(NbPers) As String
Public FirstName(NbPers) As String
Public Address(NbPers) As String
Public City(NbPers) As String
```

我们将变量声明为Public NbPers = 10 As Int并将其值设置为 10。

然后我们用这个变量来声明数组，而不是像以前那样用数字 10 来声明。

最大的优点是如果在某个时候我们需要更改项目的数量，我们只更改『一个』值。

对于 Data 数组，我们可以使用以下代码。

```b4x
Public NbX = 2 As Int
Public NbY = 5 As Int
Public NbZ = 10 As Int
Public Data(NbX, NbY, NbZ) As Int
```

和访问例程。

```b4x
For i = 0 To NbX - 1
 For j = 0 To NbY - 1
  For k = 0 To NbZ - 1
   Data(i, j, k) = ...
  Next
 Next
Next
```

使用 Array 关键字填充数组：

```b4x
Public Name() As String
Name = Array As String("Miller", "Smith", "Johnson", "Jordan")
```

#### 2.3.3 常量变量 Const 关键字

*Const*变量是不能在代码中的任何地方更改的常量变量。

为此，我们在Private或Public之后使用Const关键字，如下所示，

```b4x
Private Const Size As Int = 10
Public Const ItemNumber As Int = 100
```

#### 2.3.4 视图/节点（对象）数组

视图/节点或对象也可以在一个『数组』中。 以下代码显示了一个示例：

在 B4A 和 B4i 中用户界面对象称为*视图 (views)* 而在 B4J 中称为*节点* *(nodes)*。

在下面的示例中，『按钮』(Button) 通过代码添加到父视图 / 节点。

**B4A**

```b4x
Sub Globals
 Private Buttons(6) As Button
End Sub

Sub Activity_Create(FirstTime As Boolean)
 Private i As Int

 For i = 0 To 5
  Buttons(i).Initialize("Buttons")
  Activity.AddView(Buttons(i), 10dip, 10dip + i * 60dip, 150dip, 50dip)
  Buttons(i).Tag = i + 1
  Buttons(i).Text = "Test " & (i + 1)
 Next
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4i**

```b4x
Sub Process_Globals

 Private Buttons(6) As Button
End Sub

Private Sub Application_Start (Nav As NavigationController)

 Private i As Int
 For i = 0 To 5
  Buttons(i).Initialize("Buttons")
  Page1.RootPanel.AddView(Buttons(i), 10dip, 10dip + i * 60dip, 150dip, 50dip)
  Buttons(i).Tag = i + 1
  Buttons(i).Text = "Test " & (i + 1)
 Next
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4J**

```b4x
Sub Process_Globals

 Private Buttons(6) As Button
End Sub

Sub AppStart (Form1 As Form, Args() As String)

 Private i As Int
 For i = 0 To 5
  Buttons(i).Initialize("Buttons")
  MainForm.RootPane.AddNode(Buttons(i), 10, 10 + i * 60, 150, 50)
  Buttons(i).Tag = i + 1
  Buttons(i).Text = "Test " & (i + 1)
 Next
End Sub

Sub Buttons_MouseClicked (EventData As MouseEvent)
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

『按钮』也可以添加到布局文件中，在这种情况下，它们既不能被初始化，也不能被添加到父视图 / 节点，并且文本和标签属性也应该在设计器中设置。

在这种情况下，代码将如下所示:

**B4A**

```b4x
Sub Globals
 Private b1, b2, b3, b4, b5, b6, b7 As Button
 Private Buttons() As Button
End Sub

Sub Activity_Create(FirstTime As Boolean)

 Buttons = Array As Button(b1, b2, b3, b4, b5, b6, b7)
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4i**

```b4x
Sub Process_Globals

 Private b1, b2, b3, b4, b5, b6, b7 As Button
 Private Buttons(6) As Button
End Sub

Private Sub Application_Start (Nav As NavigationController)

 Buttons = Array As Button(b1, b2, b3, b4, b5, b6, b7)
End Sub

Sub Buttons_Click
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

**B4J**

```b4x
Sub Process_Globals

 Private b1, b2, b3, b4, b5, b6, b7 As Button
 Private Buttons(6) As Button
End Sub

Sub AppStart (Form1 As Form, Args() As String)

 Buttons = Array As Button(b1, b2, b3, b4, b5, b6, b7)
End Sub

Sub Buttons_MouseClicked (EventData As MouseEvent)
 Private btn As Button
 btn = Sender
 Log("Button " & btn.Tag & " clicked")
End Sub
```

#### 2.3.5 类型变量 仅限 B4A, B4i 和 B4J

**类型不能是私有的。** **一旦声明它在任何地方都可用（类似于** **Class** **模块）。**

声明它们的最佳位置是在 Main 模块的 Process\_Globals 例程中。

让我们用一个人的数据重用这个例子。

我们可以使用 Type 关键字定义一个个人类型变量，而不是单独声明每个参数:

```b4x
Public NbUsers = 10 As Int
Type Person(LastName As String, FirstName As String. Address As String, City As String)
Public User(NbUsers) As Person
Public CurrentUser As Person
```

新的个人类型是Person，然后我们声明此个人类型的单个变量或数组。

要访问特定项目，请使用以下代码。

```b4x
CurrentUser.FirstName
CurrentUser.LastName

User(1).LastName
User(1).FirstName
```

变量名称，后跟一个点和所需的参数。

如果变量是一个数组，则名称后跟括号之间的所需索引。

可以将一个类型化变量分配给另一个相同类型的变量，如下所示。

```b4x
CurrentUser = User(1)
```

### 2.4 转换

B4X 根据需要自动转换类型。 它还自动将数字转换为字符串，反之亦然。

在许多情况下，您需要将 Object 显式转换为特定类型。

这可以通过将 Object 分配给所需类型的变量来完成。

例如，Sender 关键字引用一个对象，它是引发事件的对象。

以下代码更改按下按钮的颜色。

请注意，有多个按钮共享相同的事件子程序。

```b4x
Sub Globals
 Private Btn1, Btn2, Btn3 As Button
End Sub

Sub Activity_Create(FirstTime As Boolean)
 Btn1.Initialize("Btn")
 Btn2.Initialize("Btn")
 Btn3.Initialize("Btn")
 Activity.AddView(Btn1, 10dip, 10dip, 200dip, 50dip)
 Activity.AddView(Btn2, 10dip, 70dip, 200dip, 50dip)
 Activity.AddView(Btn3, 10dip, 130dip, 200dip, 50dip)
End Sub

Sub Btn_Click
 Private  btn As Button
 btn = Sender ' 将对象转换成按钮
 btn.Color = Colors.RGB(Rnd(0, 255), Rnd(0, 255), Rnd(0, 255))
End Sub
```

以上的代码也可以写得更优雅:

```b4x
Sub Globals

End Sub

Sub Activity_Create(FirstTime As Boolean)
 Private i As Int
 For i = 0 To 9 ' 创建 10 个按钮
  Private Btn As Button
  Btn.Initialize("Btn")
  Activity.AddView(Btn, 10dip, 10dip + 60dip * i, 200dip, 50dip)
 Next
End Sub

Sub Btn_Click
 Private btn As Button
 btn = Sender ' 将对象投射到按钮
 btn.Color = Colors.RGB(Rnd(0, 255), Rnd(0, 255), Rnd(0, 255))
End Sub
```

### 2.5 作为方法

您可以使用“As”方法轻松地将一个对象转换为另一个对象。

当您想要将特定于平台的对象转换为跨平台对象时，这可能很有用，反之亦然。

例如，B4XView 确实存在 Rotation 属性，但对于“标准”标签就不存在。

```b4x
Label1.As(B4XView).Rotation = 90
```

以上的行是短途，以下的三行做同样的事情，但很长：

```b4x
Private xLabel1 As B4XView
xLabel1 = Label1
xLabel1.Rotation = 90
```

您还可以返回以设置特定于平台的属性：

```b4x
xLabel1.As(Label).Padding(Array As Int(10dip, 0, 10dip, 0))
```

### 2.6 范围

#### 2.6.1 过程变量

只要过程存在，这些变量就会存在。

您应该在 Sub Process\_Globals 中声明这些变量。

这个 sub 在进程启动时被调用一次（这对所有模块都是如此，而不仅仅是主模块）。

这些变量是唯一的“公开”变量。 这意味着它们也可以从其他模块访问。

但是，在 B4A 中，并非所有类型的对象都可以声明为流程变量。

例如，视图 / 节点不能声明为流程变量。

原因是我们不想持有对应该与活动一起销毁的对象的引用。

换句话说，一旦 Activity 被销毁，该 Activity 中包含的所有视图也将被销毁。

如果我们持有对视图的引用，垃圾收集器将无法释放资源，并且我们将发生内存泄漏。 编译器强制执行此要求。

要访问其他模块中的进程全局变量，而不是声明它们的模块，它们的名称必须具有它们被声明为前缀的模块名称。

例子：

在名为 *MyModule* 的模块中定义的变量

```b4x
Sub Process_Globals
 Public MyVar As String
End Sub
```

访问 *MyModule* 模块中的变量：

```b4x
MyVar = "Text"
```

访问任何其他模块中的变量：

```b4x
MyModule.MyVar = "Text"
```

变量可以声明为：

```b4x
Dim MyVar As String
```

在这种情况下，变量是公开的，与 Public 相同。

像这样声明变量是一种很好的做法：

```b4x
Public MyVar As String
```

这个变量是公开的。

可以像这样在 Sub Process\_Globals 中声明私有变量：

```b4x
Private MyVar As String
```

该变量对于声明它的 activity 或模块是私有的。

对于 activity，最好在 Sub Globals 中声明它们。

对于在 Sub Class\_Globals 中的 Class 模块中声明的变量，与上述相同的规则是有效的。

```b4x
Public MyVarPublic As String  ' 公共
Private MyVarPublic As String  ' 私有
Dim MyVar As String   ' 像公共一样公开 public like Public
```

不推荐在 Sub Class\_Globals 中使用 Dim！

#### 2.6.2 活动变量 仅限 B4A

这些变量包含在活动中。

您应该在 Sub Globals 中声明这些变量。

这些变量是“私有的”，只能从当前活动模块访问。

所有对象类型都可以声明为活动变量。

每次创建活动时，都会调用 Sub Globals（在 Activity\_Create 之前）。

只要活动存在，这些变量就存在。

#### 2.6.3 局部变量

在子程序中声明的变量是该子程序的局部变量。

它们是“私有的”，只能从声明它们的子例程中访问。

所有对象类型都可以声明为局部变量。

在子程序的每次调用中，局部变量都被初始化为其默认值或您在代码中定义的任何其他值，并在退出子程序时被“销毁”。

### 2.7 提示

可以将视图 / 节点分配给变量，以便您可以轻松更改视图的通用属性。

例如，以下代码禁用作为面板 / 窗格的直接子级的所有视图：

```b4x
For i = 0 To MyPanel.NumberOfViews - 1
 Private v As View
 v = MyPanel.GetView(i)
 v.Enabled = False
Next
```

如果我们只想禁用按钮：

```b4x
For i = 0 To MyPanel.NumberOfViews - 1
 Private v As View
 v = MyPanel.GetView(i)
 If v Is Button Then ' 检查它是否是一个按钮
  v.Enabled = False
 End If
Next
```

注意：MyPanel 是 B4A 和 B4i 中的一个面板 *(Panel)*，但它是 B4J 中的一个窗格 *(Pane)*。

## 3 程序流程 / 流程生命周期

每个平台都有自己的程序流程。

为了制作跨平台项目，现在使用 B4XPages 更容易。

[B4XPages 跨平台项目手册](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)中详细解释了 B4XPages。

### 3.1 B4XPages 程序流程

对于具有 B4XPages 库的跨平台项目，所有三个平台的程序流程都是相同的。 所有平台特定的代码都隐藏在 B4XPages 库中，对程序员是透明的。

B4XPages 跨平台项目手册中的 B4XPagesThreePages 项目显示了在页面之间导航时的程序流程。

例子：

项目启动，执行如下例程：

- MainPage Create 主页创建
- MainPage Foreground 主页前景
- MainPage Appear 主页出现
- MainPage Resize 主页调整大小

打开一个页面，示例中为 Page2：

- Page2 Create Page2 创建
- Page2 Foreground Page2 前景
- Page2 Appear Page2 出现

关闭页面，示例中为 Page2：

- Page2 Disappear Page2 消失

### 3.2 程序流程 B4A

让我们从简单的开始：

每个 B4A 程序都在自己的进程中运行。

一个进程有一个主线程，它也被称为 UI 线程，只要进程存在，它就会存在。 一个进程也可以有更多的线程，这对后台任务很有用。

一个进程在用户启动您的应用程序时启动，假设它尚未在后台运行。

过程结束的决定性较小。 它会在用户或系统关闭所有活动后的某个时间发生。

例如，如果您有一个活动并且用户按下后退键，则活动将关闭。 稍后当手机内存不足（最终会发生）时，该过程将退出。

如果用户再次启动您的程序并且该进程没有被杀死，那么相同的进程将被重用。

B4A 应用由一项或多项活动组成。

**活动有点类似于 Windows 窗体。**

一个主要区别是，当一个活动不在前台时，它可以被杀死以保留内存。 通常你会希望在活动丢失之前保存它的状态。 在与进程关联的持久存储或内存中。

稍后将在需要时重新创建此活动。

当设备发生重大配置更改时，会发生另一个微妙的问题。 最常见的是方向改变（用户旋转设备）。 当发生这样的变化时，当前的活动将被销毁，然后重新创建。 现在可以根据新配置创建活动（例如，我们现在知道新的屏幕尺寸）。

#### 3.2.1 程序启动

当我们启动一个新程序时，我们得到以下模板：

![程序启动](images/fig-005.png)

在左上角，我们看到两个模块选项卡 ![程序启动](images/fig-006.png) :

Main Activity

Starter Service

Starter Service 用于声明所有 ProcessGlobal 变量，并且可以从项目中的任何模块访问这些变量。

Main Activity 是起始 Activity，它不能被移除。

变量可以是全局的或局部的。 局部变量是在 Process\_Globals 或 Globals 之外的 sub 中声明的变量。

局部变量是包含子或模块的局部变量。 一旦 sub 结束，这些变量就不再存在。

可以从包含模块中的所有子访问全局变量。

有两种类型的全局变量。

流程变量（可从所有模块访问）和活动变量（可从单个模块访问）。

#### 3.2.2 过程全局变量

只要过程存在，这些变量就会存在。

您应该在 Starter Service 的 Sub Process\_Globals 中将这些变量声明为 Public似

```b4x
Sub Process_Globals
 '这些全局变量将在应用程序启动时声明一次。
 '可以从所有模块访问这些变量。
 Public MyVariable = "Test" As String
```

该子程序在进程启动时被调用一次。

这些变量是唯一的“公共”变量。这意味着它们也可以从其他模块访问。

每个 Activity 模块中还有一个 Process\_Globals 例程。

如果您需要仅在 Activity 中有效的变量，它们仅在程序启动时初始化一次，您应该将它们放在 Activity 的 Process\_Globals 例程中（这适用于所有活动，而不仅仅是第一个活动）。

但是，并非所有类型的对象都可以声明为过程变量。

例如，所有视图都不能声明为过程变量。

原因是我们不想持有对应该与活动一起销毁的对象的引用。

换句话说，当 Activity 被销毁时，该 Activity 中包含的所有视图也会被销毁。如果我们不这样做，并且在 Activity 被销毁后保留对视图的引用，那么垃圾收集器将无法释放资源，并且会发生内存泄漏。

编译器强制执行此要求。

#### 3.2.3 活动变量

这些变量归活动所有。

您应该在 Sub Globals 中声明这些变量。

这些变量是“私有的”，只能从当前活动模块访问。

所有对象类型都可以声明为活动变量。

每次创建活动时，都会调用 Sub Globals（在 Activity\_Create 之前）。

只要活动存在，这些变量就存在。

#### 3.2.4 启动服务

任何非小型 Android 应用程序的开发人员都需要应对的挑战之一是多个可能的入口点。

在几乎所有情况下的开发过程中，应用程序都将从 Main 活动开始。

许多程序以类似于以下的代码开头：

```b4x
Sub Activity_Create (FirstTime As Boolean)
 If FirstTime Then
  SQL.Initialize(...)
  SomeBitmap = LoadBitmap(...)
  '加载应用程序范围资源的附加代码
 End If
End Sub
```

在开发过程中，一切似乎都运行良好。然而，该应用程序“奇怪地”不时在最终用户设备上崩溃。

这些崩溃的原因是操作系统可以从不同的活动或服务启动进程。例如，如果您使用 StartServiceAt 并且操作系统在后台终止该进程。

现在 SQL 对象和其他资源将不会被初始化。

从 B4A v5.20 开始，有一个名为 Starter 服务的新功能，它提供了一个单一且一致的入口点。如果存在 Starter 服务，则该进程将始终从该服务启动。

将创建并启动 Starter 服务，然后才会启动应该启动的活动或服务。

这意味着 Starter 服务是初始化所有应用程序范围资源的最佳位置。

其他模块可以安全地访问这些资源。

Starter 服务应该是所有公共流程全局变量的默认位置。 SQL 对象，从文件中读取的数据和多个活动使用的位图都应该在 Starter 服务的 Service\_Create 子程序中进行初始化。 注意

- Starter 服务由其名称标识。 您可以将名为 Starter 的新服务添加到现有项目中，它将成为程序入口点。
- 这是通过选择项目 \> 添加新模块 \> 服务模块来完成的。
- 这是一项可选功能。 您可以删除 Starter 服务。
- 如果您不希望服务继续运行，您可以在Service\_Start 中调用StopService(Me)。 但是，这意味着该服务将无法处理事件（例如，您将无法使用异步 SQL 方法）。
- 启动服务应该从编译的库中排除。 默认情况下，它的 #ExcludeFromLibrary 属性在服务属性区域中设置为 True。

#### 3.2.5 程序流程

程序流程如下：

- **Main Process\_Globals** 主要模块的 Process\_Globals 例程 在这里，我们为 Main 模块声明所有私有变量和对象。
- **Starter Se****r****vice Process\_Globals** 如果服务存在，它就会运行。
- 在这里，我们声明所有公共进程全局变量和对象，如 SQL，位图等。
- **其他** **Activity Main Process\_Globals** 其他模块的Process\_Globals例程
- 在这里，我们为给定模块声明所有私有变量和对象。
- **Starter Service Service\_Create** 如果服务存在，它就会运行。
- 在这里，我们初始化所有公共进程全局变量和对象，如 SQL，位图等。
- **Starter Se****r****vice Service\_Start** 如果服务存在，它就会运行。
- 我们可以将这个例程留空。
- Globals 在这里，我们为给定的 Activity 声明所有私有变量。

```b4x
Sub Activity_Create
```

这里我们加载布局并初始化代码添加的活动对象

- Activity\_Resume 每次活动更改其状态时都会运行此例程。
- Activity\_Pause 此例程在 Activity 暂停时运行，例如方向更改，启动另一个 Activity 等。

#### 3.2.6 Sub Process\_Globals / Sub Globals

在任何 Activity 中，都应该使用 Process\_Globals 和 Globals 来声明变量。

您还可以设置“简单”变量（数字，字符串和布尔值）的值。

你不应该在那里放任何其他代码。

您应该将代码放在 Activity\_Create 中。

#### 3.2.7 Sub Activity\_Create (FirstTime As Boolean)

创建活动时调用此子程序。

活动已创建

• 当用户首次启动应用程序时

• 设备配置已更改（用户旋转设备）并且活动被破坏

• 当活动在后台并且操作系统决定销毁它以释放内存时。

这个子程序的主要目的是加载或创建布局（以及其他用途）。

FirstTime 参数告诉我们这是否是第一次创建此活动。第一次涉及到当前的进程。

您可以使用 FirstTime 运行与流程变量相关的各种初始化。

例如，如果您有一个包含需要读取的值列表的文件，则可以在 FirstTime 为 True 时读取它，并通过在 Sub Process\_Globals 中声明该列表将列表存储为流程变量

现在我们知道，只要进程存在，这个列表就可用，即使重新创建活动，也不需要重新加载它。

总而言之，你可以测试FirstTime是否为True，然后初始化Activity的Sub Process\_Globals中声明的流程变量。

#### 3.2.8 变量声明总结

我们应该声明哪个变量在哪里以及在哪里初始化我们的变量：

- 您想从多个模块访问的变量和无用户界面对象。
- 像 SQL，地图，列表，位图等。
- 这些必须在 Starter Process\_Globals 中声明为 Public，例如： Sub **Process\_Globals** Public SQL1 As SQL Public Origin = 0 As Int Public MyBitmap As Bitmap End Sub 并在 Starter Service\_Create 中初始化，如： Sub **Service\_Create** SQL1.Initialize(...) MyBitmap.Initialize(...) End Sub
- 一个活动中的所有子程序都可以访问的变量，应该只初始化一次。
- 这些必须在 Activity Process\_Globals 中声明为 Private，例如： Sub **Process\_Globals** Private MyList As List Private MyMap As Map End Sub
- 并在 Activity\_Create 中初始化，如： Sub **Activity\_Create** MyList.Initialize MyMap.Initialize End Sub
- Class 或 Code module 中的变量
- 这些大多被声明为 Private，如果您希望它们可以从 Class 或 Code 模块外部访问，您可以将它们声明为 Public。
- [B4X Booklet CustomViews Booklet](https://www.b4x.com/guides/B4xCustomViews/?page=1) 中详细解释了类模块。
- 用户界面对象
- 这些必须在 Activity 模块中声明，它们在 Globals 中使用，例如： Sub **Globals** Private btnGoToAct2, btnChangeValues As Button Private lblCapital, lblInterest, lblRate As Label End Sub

像 Int，Double String 和 Boolean 这样的简单变量可以直接在声明行中初始化，即使在 Process\_Globals 例程中也是如此。

例子：

```b4x
Public Origin = 0 as Int
```

**不应在 Process\_Globals 例程中编写任何代码！**

#### 3.2.9 Sub Activity\_Resume Sub Activity\_Pause (UserClosed As Boolean)

Activity\_Resume 在 Activity\_Create 完成后或恢复暂停的活动后立即调用（活动移到后台，现在它返回到前台）。

请注意，当您打开不同的活动（通过调用 StartActivity）时，当前活动首先暂停，然后如果需要，将创建另一个活动并（始终）恢复。

每次活动从前台移动到后台时，都会调用 Activity\_Pause。

当 Activity 处于前台并且发生配置更改（这导致 Activity 暂停然后销毁）时，也会调用 Activity\_Pause。

Activity\_Pause 是保存重要信息的最后一个位置。

通常有两种机制可以让您保存活动状态。

仅与当前应用程序实例相关的信息可以存储在一个或多个流程变量中。

其他信息应存储在持久存储（文件或数据库）中。

例如，如果用户更改了某些设置，此时您应该将更改保存到持久存储中。否则更改可能会丢失。

每次活动从前台移动到后台时都会调用 Activity\_Pause。这可能是因为：

1. 开始了不同的活动。

2. 按下主页按钮。

3. 引发了配置更改事件（例如方向更改）。

4. 后退按钮被按下。

在场景 1 和 2 中，活动将被暂停并暂时保存在内存中，因为它预计稍后会被重用。

在场景 3 中，活动将被暂停，销毁，然后再次创建（并恢复）。

在场景 4 中，活动将被暂停并销毁。**按下返回按钮类似于关闭活动。**在这种情况下，您**不**需要保存任何特定于实例的信息（例如 pacman 在 PacMan 游戏中的位置）。

UserClosed 参数在这种情况下为真，在所有其他情况下为假。请注意，当您调用 Activity.Finish 时也是如此。该方法暂停并销毁当前活动，类似于后退按钮。

您可以使用 UserClosed 参数来决定要保存哪些数据以及是否将任何相关的流程变量重置为其初始状态（如果位置是流程变量，则将 pacman 位置移动到中心）。

#### 3.2.10 Activity.Finish / ExitApplication

关于如何以及何时使用 Activity.Finish 和 ExitApplication 的一些解释。

可以在这里找到一篇关于 Android 功能的有趣文章：

[Android 方式的多任务处理](http://android-developers.blogspot.com/2010/04/multitasking-android-way.html)。

**大多数应用程序不应该使用 ExitApplication 而是更喜欢 Activity.Finish 让操作系统决定何时终止进程。**

**仅当您确实需要完全终止该进程时才应使用它。**

我们什么时候应该使用 Activity.Finish 什么时候不应该？

让我们考虑以下没有任何 Activity.Finish 的示例：

- **Main****活动**

```b4x
StartActivity(SecondActivity)
```

- **SecondActivity 活动**

```b4x
StartActivity(ThirdActivity)
```

- **ThirdActivity 活动**
  - 单击返回按钮
  - 操作系统返回上一个活动，SecondActivity
- **SecondActivity 活动**
  - 单击返回按钮
  - 操作系统返回之前的活动，Main
- **Main****活动**
  - 单击返回按钮
  - 操作系统退出程序

现在让我们考虑以下在每个 StartActivity 之前使用 Activity.Finish 的示例：

- **Main活动**

```b4x
Activity.Finish
StartActivity(SecondActivity)
```

- **SecondActivity 活动**

```b4x
Activity.Finish
StartActivity(ThirdActivity)
```

- **ThirdActivity 活动**
  - 单击返回按钮
  - 操作系统退出程序

仅当我们不想使用 Back 按钮返回此活动时，我们才应该在开始另一个活动之前使用 Activity.Finish。

### 3.3 程序流程 B4i

B4i 中的程序流程比 B4A 程序流程简单得多。

当我们运行一个新项目时，我们会得到以下模板：

```b4x
Sub Process_Globals
 'These global variables will be declared once when the application starts.
 'Public variables can be accessed from all modules.
 Public App As Application
 Public NavControl As NavigationController
 Private Page1 As Page

End Sub

Private Sub Application_Start (Nav As NavigationController)
 'SetDebugAutoFlushLogs(True) 'Uncomment if program crashes before all logs are printed.
 NavControl = Nav
 Page1.Initialize("Page1")
 Page1.Title = "Page 1"
 Page1.RootPanel.Color = Colors.White
 NavControl.ShowPage(Page1)
End Sub

Private Sub Page1_Resize(Width As Int, Height As Int)

End Sub

Private Sub Application_Background

End Sub
```

当您启动程序时，例程将按上述顺序执行。

请注意，Page1 的尺寸在 Application\_Start 中是未知的，它们仅在 Page1\_Resize 例程的 Width 和 Height 参数中已知。

如果您想调整视图，您必须在此处进行。

### 3.4 程序流程 B4J

B4J 中的程序流程比 B4A 程序流程简单得多，类似于 B4i。

当我们运行一个新项目时，我们会得到以下模板：

```b4x
Sub Process_Globals
 Private fx As JFX
 Private MainForm As Form
End Sub

Sub AppStart (Form1 As Form, Args() As String)
 MainForm = Form1
 'MainForm.RootPane.LoadLayout("Layout1") '加载布局文件.
 MainForm.Show
End Sub

'返回 true 以允许默认异常处理程序处理未捕获的异常.
Sub Application_Error (Error As Exception, StackTrace As String) As Boolean
 Return True
End Sub
```

当您启动程序时，例程将按上述顺序执行。

如果要在用户调整表单大小时调整节点，则必须为此表单添加 Resize 例程，例如：

```b4x
Private Sub MainForm_Resize (Width As Double, Height As Double)
 '你的代码
End Sub
```

如果您在设计器中使用锚点，则在大多数情况下不需要调整大小事件。

### 3.5 程序流程 B4R

B4R 中的程序流程是直截了当的。

当我们运行一个新项目时，我们会发现这个代码模板：

```b4x
Sub Process_Globals
 '这些全局变量将在应用程序启动时声明一次。
 '可以从所有模块访问公共变量。
 Public Serial1 As Serial
End Sub

Private Sub AppStart
 Serial1.Initialize(115200)
 Log("AppStart")
End Sub
```

运行程序时，会执行 Process\_Globals，然后执行 AppStart。

Serial1.Initialize(115200) 初始化比特率。

```b4x
Log("AppStart")  ' 在日志中写入“AppStart”。
```

### 3.6 程序流程比较 B4A / B4i / B4J

#### 3.6.1 程序启动 B4A / B4i / B4J

**B4A** **B4i** **B4J**

Main Process\_Globals Main Process\_Globals Main Process\_Globals

Starter Process\_Globals

其他 modules Process\_Globals 其他modules Process\_Globals 其他modules Process\_Globals

Starter Service\_Create Main Application\_Start Main AppStart

Starter Service\_Start Main Page1\_Resize Main MainForm\_Resize

Main Globals

Main Activity\_Create

```b4x
FirstTime = True
```

Main Activity\_Resume

#### 3.6.2 旋转装置 B4A / B4i

**B4A** **B4i**

Main Activity\_Pause

Main Globals Main Page1\_Resize

Main Activity\_Create

```b4x
FirstTime = False
```

Main Activity\_Resume

## 4 B4X 语言

### 4.1 表达式

编程语言中的[表达式](http://en.wikipedia.org/wiki/Expression_(programming))是根据特定编程语言的特定优先级和关联规则解释的显式值，常量，变量，运算符和函数的组合，它计算然后产生（返回）另一个值。 这个过程，就像数学表达式一样，被称为求值。 该值可以是各种类型，例如数字，字符串和逻辑（来源 Wikipedia）。

例如，2 + 3 是算术和编程表达式，其计算结果为 5。变量是表达式，因为它是指向内存中值的指针，因此 y + 6 是表达式。 关系表达式的一个示例是 4 = 4，其计算结果为 True（来源 Wikipedia）。

#### 4.1.1 数学表达式

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >运算符</th><th >例子</th><th >优先级</th><th >运算</th></tr>
</thead>
<tbody>
<tr><td >+</td><td >x + y</td><td >3</td><td >添加</td></tr>
<tr><td >-</td><td >x - y</td><td >3</td><td >减法</td></tr>
<tr><td >*</td><td >x * y</td><td >2</td><td >乘法</td></tr>
<tr><td >/</td><td >x / y</td><td >2</td><td >分配</td></tr>
<tr><td >Mod</td><td >x Mod y</td><td >2</td><td >模数</td></tr>
<tr><td >Power</td><td >Power(x,y) xy</td><td >1</td><td >次方</td></tr>
</tbody>
</table>
</div>

优先级：在表达式中，级别 1 的操作在级别 2 的操作之前进行评估，而级别 2 的操作在级别 3 的操作之前进行评估。

例子：

```b4x
4 + 5 * 3 + 2 = 21  >   4 + 15 + 2

(4 + 5) * (3 + 2) = 45  >   9 * 5

(4 + 5)2 * (3 + 2) = 405 >   92 * 5 >   81 * 5
Power(4 + 5, 2) * (3 + 2)
```

11 Mod 4 = 3 \> Mod 是 11 / 4 的余数

233 Power(23, 3) \> 23 的 3 次方

```b4x
-22  = -4
(-2)2  = 4
```

#### 4.1.2 关系表达式

在关系表达式的计算机科学中，运算符测试两个实体之间的某种关系。 这些包括数值相等（例如，5 = 5）和不等式

（例如，4 \>= 3）。

在 B4X 中，这些运算符返回 **True** 或 **False**，这取决于两个操作数之间的条件关系是否成立。

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >运算符</th><th >例子</th><th >用于测试</th></tr>
</thead>
<tbody>
<tr><td >=</td><td >x = y</td><td >两个值的等价</td></tr>
<tr><td >&lt;&gt;</td><td >x &lt;&gt; y</td><td >两个值的否定等价</td></tr>
<tr><td >&gt;</td><td >x &gt; y</td><td >如果左边表达式的值大于右边的值</td></tr>
<tr><td >&lt;</td><td >x &lt; y</td><td >如果左侧表达式的值小于右侧表达式的值</td></tr>
<tr><td >&gt;=</td><td >x &gt;= y</td><td >如果左表达式的值大于或等于右表达式的值</td></tr>
<tr><td >&lt;=</td><td >x &lt;= y</td><td >如果左侧表达式的值小于或等于右侧表达式的值</td></tr>
</tbody>
</table>
</div>

#### 4.1.3 布尔表达式

在计算机科学中，Boolean expression 布尔表达式是在计算时产生Boolean布尔值的表达式，即 **True** 或 **False** 之一。 布尔表达式可以由布尔常量 **True** 或 **False****，**布尔类型变量，布尔值运算符和布尔值函数（来源 Wikipedia）的组合组成。

布尔运算符用于条件语句，例如 IF-Then 和 Select-Case。

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >运算符</th><th >评论</th></tr>
</thead>
<tbody>
<tr><td >Or 或</td><td >布尔 或   Z = X Or Y    Z = True 如果 X 或 Y 等于 True或 布两者都是 True</td></tr>
<tr><td >And 与</td><td >布尔 与   Z = X And Y   Z = True 如果 X 和 Y 都等于 True</td></tr>
<tr><td >Not( ) 非</td><td >布尔 非   X = True      Y = Not(X)   &gt;  Y = False</td></tr>
</tbody>
</table>
</div>

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th ></th><th >Or 或</th><th >And 与</th></tr>
<tr><th >X</th><th >Y</th><th >Z</th><th >Z</th></tr>
</thead>
<tbody>
<tr><td >False</td><td >False</td><td >False</td><td >False</td></tr>
<tr><td >True</td><td >False</td><td >True</td><td >False</td></tr>
<tr><td >False</td><td >True</td><td >True</td><td >False</td></tr>
<tr><td >True</td><td >True</td><td >True</td><td >True</td></tr>
</tbody>
</table>
</div>

### 4.2 标准关键字

并非所有关键字都在 B4R 中可用。

**Abs (Number As Double) As Double**

返回绝对值。

**ACos (Value As Double) As Double**

计算三角反余弦函数。 返回用弧度测量的角度。

**ACosD (Value As Double) As Double**

计算三角反余弦函数。 返回用度数测量的角度。

**Array**

创建指定类型的一维数组。

语法是：Array \[As type\]（值列表）。

如果省略类型，则将创建一个对象数组。

例子：

```b4x
Dim Days() As String  Days = Array As String("Sunday", "Monday", ...)
```

**Asc (Char As Char) As Int**

返回给定字符或字符串中第一个字符的 unicode 代码点。

**ASin (Value As Double) As Double**

计算三角反正弦函数。 返回用弧度测量的角度。

**ASinD (Value As Double) As Double**

计算三角反正弦函数。 返回用度数测量的角度。

**ATan (Value As Double) As Double**

计算三角反正切函数。 返回用弧度测量的角度。

**ATan2 (Y As Double, X As Double) As Double**

计算三角反正切函数。 返回用弧度测量的角度。

**ATan2D (Y As Double, X As Double) As Double**

计算三角反正切函数。 返回用度数测量的角度。

**ATanD (Value As Double) As Double**

计算三角反正切函数。 返回用度数测量的角度。

**BytesToString (Data() As Byte, StartOffset As Int, Length As Int, CharSet As String) As String**

将给定的字节数组解码为字符串。

数据 - 字节数组。

StartOffset - 要读取的第一个字节。

长度 - 要读取的字节数。

CharSet - 字符集的名称。

例子：

```b4x
Dim s As String  s = BytesToString(Buffer, 0, Buffer.Length, "UTF-8")
```

**CallSub (Component As Object, Sub As String) As Object**

调用给定的子程序。 CallSub 可用于调用属于不同模块的子程序。

但是，只有在其他模块没有暂停时才会调用子程序。 在这种情况下，将返回一个空字符串。

您可以使用 IsPaused 来测试模块是否已暂停。

这意味着一个活动不能调用不同活动的子程序。 因为其他活动肯定会暂停。

CallSub 允许活动调用子程序或服务调用活动子程序。

请注意，不能调用代码模块的子程序。

CallSub 也可以用于调用当前模块中的子程序。 在这种情况下，将 Me 作为组件传递。

例子：

```b4x
CallSub(Main, "RefreshData")
```

**CallSub2 (Component As Object, Sub As String, Argument As Object) As Object**

类似于 CallSub。 使用单个参数调用 sub。

**CallSub3 (Component As Object, Sub As String, Argument1 As Object, Argument2 As Object) As Object**

**CallSubDelayed (Component As Object, Sub As String)**

CallSubDelayed 是 StartActivity，StartService 和 CallSub 的组合。

与仅适用于当前正在运行的组件的 CallSub 不同，CallSubDelayed 将在需要时首先启动目标组件。

CallSubDelayed 也可以用于调用当前模块中的子程序。 不是直接调用这些子程序，而是将一条消息发送到消息队列。

处理消息时将调用子程序。 这在您想要在当前子程序“之后”执行某些操作（通常与 UI 事件相关）的情况下很有用。

请注意，如果您在整个应用程序处于后台（没有可见活动）时调用 Activity，则一旦目标活动恢复，子程序将被执行。

**CallSubDelayed2 (Component As Object, Sub As String, Argument As Object)**

类似于 CallSubDelayed。 使用单个参数调用子程序。

**CallSubDelayed3 (Component As Object, Sub As String, Argument1 As Object, Argument2 As Object)**

类似于 CallSubDelayed。 使用两个参数调用子程序。

**Catch**

在 Try 块中抛出的任何异常都将在 Catch 块中被捕获。

调用 LastException 以获取捕获的异常。

语法: Try ... Catch ... End Try

**cE As Double**

e（自然对数底）常数。

**Ceil (Number As Double) As Double**

返回大于或等于指定数字且等于整数的最小双精度数。

**CharsToString (Chars() As Char, StartOffset As Int, Length As Int) As String**

通过从数组中复制字符来创建一个新字符串。

复制从 StartOffset 开始，复制的字符数等于 Length。

**Chr (UnicodeValue As Int) As Char**

返回由给定 unicode 值表示的字符。

**Continue**

停止执行当前迭代并继续下一个迭代。

**Cos (Radians As Double) As Double**

计算三角余弦函数。 以弧度测量的角度。

**CosD (Degrees As Double) As Double**

计算三角余弦函数。 以度为单位测量的角度。

**cPI As Double**

PI 常数。

**CreateMap**

使用给定的键/值对创建一个 地图Map。

语法是： CreateMap (key1: value1, key2: value2, ...)

例子：

```b4x
Dim m As Map = CreateMap("January": 1, "February": 2)
```

**CRLF As String**

换行符。 Chr(10) 的值。

**Dim**

声明一个变量。

语法：

声明一个变量：

Dim变量名 \[As类型\] \[= 表达式\]

默认类型是字符串。

声明多个变量。 所有变量都将是指定的类型。

```b4x
Dim [Const]  ' 变量1 [= 表达式], 变量2 [= 表达式], ..., [As类型]
```

请注意，速记语法仅适用于 Dim 关键字。

例子：Dim a = 1, b = 2, c = 3 As Int

声明一个数组：

```b4x
Dim  ' 变量(排名1, 排名2, ...) [As类型]
```

例子：Dim Days(7) As String 对于零长度数组，可以省略实际排名。

**Exit**

退出最内层循环。

请注意，在 Select 块内退出将退出 Select 块。

**False As Boolean**

**Floor (Number As Double) As Double**

返回小于或等于指定数字且等于整数的最大双精度数。

**For**

语法：

```b4x
For
```

变量 = 值1 To 值2 \[步长间隔\]   ... Next 如果迭代器变量之前未声明，它将是 Int 类型。  或者：  For Each 值 As 类型 In 汇集   ... Next 例子: For i = 1 To 10    Log(i) '将打印 1 到 10（含）。  Next  For Each n As Int In Numbers '数组   Sum = Sum + n  Next

请注意，循环限制只会在第一次迭代之前计算一次。

**GetType (object As Object) As String**

返回表示对象的 java 类型的字符串。

**If**

单线：

```b4x
If
```

条件 Then 真实-声明 \[Else 虚假-声明\]

多行： If 条件 Then 声明 Else If 条件 Then 声明 ... Else 声明 End If

**IIf**

内联如果Inline If - 如果 条件 为 真实，则返回 真值，否则返回 假值。 仅评估相关表达式。

```b4x
IIf (Condition As Boolean, TrueValue As Object, FalseValue As Object)
```

**Is**

测试对象是否属于给定类型。

请注意，当数字转换为对象时，它可能会将其类型更改为不同类型的数字

（例如，Byte 可能会转换为 Int）。

例子：

```b4x
For Each v As View in Page1.RootPanel.GetAllViewsRecursive
 If v Is Button Then
  Dim b As Button = v
  b.Color = Colors.Blue
 End If
Next
```

**IsNumber (Text As String) As Boolean**

测试指定的字符串是否可以安全地解析为数字。

**LoadBitmap (Dir As String, FileName As String) As Bitmap**

加载位图。

请注意，Android 文件系统区分大小写。

如果图像尺寸很大，您应该考虑使用 LoadBitmapSample。

实际文件大小无关紧要，因为图像通常是压缩存储的。

例子：

```b4x
Activity.SetBackgroundImage(LoadBitmap(File.DirAssets, "SomeFile.jpg"))
```

**LoadBitmapResize (Dir As String, FileName As String, Width As Int, Height As Int, KeepAspectRatio As Boolean) As Bitmap**

加载位图并设置其大小。

位图比例将与设备比例相同。

与需要将容器 Gravity 设置为 FILL 的 LoadBitmapSample 不同，当 Gravity 设置为 CENTER 时，LoadBitmapResize 提供更好的结果。

例子：

```b4x
Dim bd As BitmapDrawable = Activity.SetBackgroundImage(LoadBitmapResize(File.DirAssets, "SomeFile.jpg", 100%x, 100%y, True))  ' bd.Gravity = Gravity.CENTER 或者：  Activity.SetBackgroundImage(LoadBitmapResize(File.DirAssets, "SomeFile.jpg", 100%x, 100%y, True)).Gravity = Gravity.CENTER
```

**LoadBitmapSample (Dir As String, FileName As String, MaxWidth As Int, MaxHeight As Int) As Bitmap**

加载位图。

如果 MaxWidth 或 MaxHeight 小于位图尺寸，解码器将对位图进行二次采样。

这可以在加载大图像时节省大量内存。

例子：

```b4x
Panel1.SetBackgroundImage(LoadBitmapSample(File.DirAssets, "SomeFile.jpg", Panel1.Width, Panel1.Height))
```

**Log (Message As String)**

记录一条消息。 可以在 Logs 选项卡中查看日志。

**Logarithm (Number As Double, Base As Double) As Double**

**LogColor (Message As String, Color As Int)**

记录一条消息。 该消息将以指定的颜色显示在 IDE 中。

**Max (Number1 As Double, Number2 As Double) As Double**

返回两个数字之间较大的数字。

**Me As Object**

对于类：返回对当前实例的引用。

对于活动和服务：返回对可与 CallSub，CallSubDelayed 和 SubExists 关键字一起使用的对象的引用。

不能在代码模块中使用。

**Min (Number1 As Double, Number2 As Double) As Double**

返回两个数字之间较小的数字。

**Not (Value As Boolean) As Boolean**

反转给定布尔值的值。

**Null As Object**

**NumberFormat (Number As Double, MinimumIntegers As Int, MaximumFractions As Int) As String**

将指定的数字转换为字符串。

该字符串将至少包含最小整数Minimum Integers和最多最大分数数字Maximum Fractions。

例子： Log(NumberFormat(12345.6789, 0, 2)) '"12,345.68" Log(NumberFormat(1, 3 ,0)) '"001"

**NumberFormat2 (Number As Double, MinimumIntegers As Int, MaximumFractions As Int, MinimumFractions As Int, GroupingUsed As Boolean) As String**

将指定的数字转换为字符串。

该字符串将至少包含最小整数Minimum Integers，最多最大分数数字Maximum Fractions和至少最小分数数字Minimum Fractions。

GroupingUsed - 确定是否对每三个整数进行分组。

例子：

```b4x
Log(NumberFormat2(12345.67, 0, 3, 3, false)) '"12345.670"
```

**Power (Base As Double, Exponent As Double) As Double**

返回基值Base的指数幂Exponent。

**QUOTE As String**

引号字符“。 Chr(34) 的值。

**Regex As Regex**

Regular expressions related methods.

**Return**

从当前子返回并可选择返回给定值。

语法：Return \[值\]

**Rnd (Min As Int, Max As Int) As Int**

返回 Min（包括）和 Max（不包括）之间的随机整数。

**RndSeed (Seed As Long)**

设置随机种子值。

此方法可用于调试，因为它允许您每次都获得相同的结果。

Round (Number As Double) As Long 返回与给定数字最接近的长数字。

**Round2 (Number As Double, DecimalPlaces As Int) As Double**

舍入给定的数字并保留指定的小数位数。

**Select**

将单个值与多个值进行比较。

例子：

```b4x
Dim value As Int  value = 7  Select value    Case 1      Log("One")    Case 2, 4, 6, 8      Log("Even")    Case 3, 5, 7, 9      Log("Odd larger than one")    Case Else      Log("Larger than 9")  End Select
```

**Sender As Object**

返回引发事件的对象。

仅在事件子内部有效。

例子：

```b4x
Sub Button_Click    Dim b As Button    b = Sender    b.Text = "I've been clicked"  End Sub
```

**Sin (Radians As Double) As Double**

计算三角正弦函数。 以弧度测量的角度。

**SinD (Degrees As Double) As Double**

计算三角正弦函数。 以度为单位测量的角度。

**Sleep (Value As Double) As Double**

暂停当前子程序执行并在指定时间后恢复它。

**SmartStringFormatter (Format As String, Value As Object) As String**

智能字符串文字使用的内部关键字。

**Sqrt (Value As Double) As Double**

返回正平方根。

**Sub**

用参数和返回类型声明一个子程序 sub。

语法：子程序名称 \[（参数列表）\] \[作为返回类型\]

参数包括名称和类型。

不应包括数组维度的长度。

例子： Sub **MySub** (FirstName As String, LastName As String, Age As Int, OtherValues() As Double) As Boolean ... End Sub 在此示例中，OtherValues 是一维数组。

返回类型声明与其他声明不同，因为数组括号跟随类型而不是

名称（在这种情况下不存在）。

**SubExists (Object As Object, Sub As String) As Boolean**

测试对象是否包含指定的方法。

如果对象未初始化或不是用户类的实例，则返回 false。

**TAB As String**

制表符。

**Tan (Radians As Double) As Double**

计算三角正切函数。 以弧度测量的角度。

**TanD (Degrees As Double) As Double**

计算三角正切函数。 以度为单位测量的角度。

**True As Boolean**

**Try**

在 Try 块中抛出的任何异常都将在 Catch 块中被捕获。 调用 LastException 以获取捕获的异常。 语法: Try ... Catch ... End Try

**Type**

声明一个结构。

只能在 Sub Globals 或 Sub Process\_Globals 中使用。

句法：

键入类型名称（字段1，字段2，...）

字段包括名称和类型。

例子：

```b4x
Type MyType (Name As String, Items(10) As Int)  Dim a, b As MyType  a.Initialize  a.Items(2) = 123
```

**Until**

循环直到条件为真。

句法： Do Until 条件 ... Loop

**While**

条件为真时循环。

语法： Do While 条件 ... Loop

### 4.3 条件语句

B4X 中提供了不同的条件语句。

#### 4.3.1 If - Then - Else

**If-Then-****Else** 结构允许操作条件测试并根据测试结果执行不同的代码段。

一般情况：

```b4x
If test1 Then
 ' 代码1
Else If test2 Then
 ' 代码2
Else
 ' 代码3
End If
```

**If-Then-Else** 结构的工作原理如下：

1. 到达带有 **If** 关键字的行时，执行**test1**。
1. 如果测试结果为 **True**，则执行 **代码1**，直到带有 **Else** **If** 关键字的那一行。并跳转到**End** **If** 关键字之后的行并继续。
1. 如果结果为 **False**，则执行**test2**。
1. 如果测试结果为**True**，则执行 **代码2**，直到包含 **Else** 关键字的那一行。并跳转到 **End** **If** 关键字之后的行并继续。
1. 如果结果为 **False**，则执行 **代码3** 并在 **End** **If** 关键字后面的行继续。

测试可以是任何类型的条件测试，有两种可能性 **True** 或 **False**。

一些例子：

```b4x
If b = 0 Then
```

a = 0 最简单的 **If-Then** 结构。

```b4x
End If

If b = 0 Then a = 0  ' 相同，但在一行中。

If b = 0 Then
```

a = 0 最简单的 **If-Then-Else** 结构。

```b4x
Else
 a = 1
End If

If b = 0 Then a = 0 Else a = 1  ' 相同，但在一行中。
```

就个人而言，我更喜欢多行的结构，更好的可读性。

几十年前 HP Basic 的一个旧习惯，这个 Basic 每行只接受一条指令。

注意： 以下两个区别：

B4X VB

```b4x
Else If   ElseIf
```

在 B4X 中，**Else** 和**If** 之间有一个空白字符。

一些用户尝试使用这种表示法：

```b4x
If b = 0 Then a = 0 : c = 1
```

B4X 和 VB 之间有很大的不同会导致错误：

上述语句等价于：

B4X VB

```b4x
If b = 0 Then If b = 0 Then
 a = 0  a = 0
End If  c = 1
c = 1 End If
```

以上一行中的冒号字符 ‘：’在B4X 中被视为CarriageReturn CR 字符。

此结构会引发错误。 Sub Plus1 : x = x + 1 : End Sub

您不能在同一行有一个 Sub 声明和 End Sub。

##### 4.3.1.1 布尔求值顺序

在这个例子中：

```b4x
If InitVar2(Var1) and Var1 > Var2 then ....
```

如果 InitVar2(Var1) 返回 false 是停止评估还是没有规则？

它从左到右运行，并在确定结果后立即停止（短路评估）。

这个非常重要。

它允许编写代码，例如：

```b4x
If i < List.Size And List.Get(i) = "abc" Then
```

#### 4.3.2 IIf 内联如果

**IIf** - 内联如果 Inline If，也称为三元如果 *ternary if*，因为它是具有三个参数的运算符。

```b4x
Label1.Text = IIf(EditText1.Text <> "", EditText1.Text, "Please enter value")
```

IIf 基本上相当于这个子：

```b4x
Sub PseudoIIf (Condition As Boolean, TrueValue As Object, FalseValue As Object) As Object
 If Condition = True Then Return TrueValue Else Return FalseValue
End Sub
```

与这个 sub 不同，IIf 关键字将只计算相关表达式。 这意味着此代码将正常工作：

```b4x
Return IIf(List1.Size > 0, List1.Get(0), "List is empty")
```

（还有一个与返回类型有关的细微差别。如果使用新的 As 方法显式设置它，编译器将避免将值转换为 Object 并返回到目标类型。这仅在非常紧凑和长循环中有意义）。

#### 4.3.3 Select - Case

**Select - Case** 结构允许将 **TestExpression** 与其他**表达式**进行比较，并根据 **TestExpression** 和**表达式**之间的匹配执行不同的代码段。

一般情况:

```b4x
Select TestExpression
```

TestExpression 是要测试的表达式。

```b4x
Case ExpressionList1  ExpressionList1
```

是要与 TestExpression 进行比较

```b4x
   ' code1    的表达式列表
Case ExpressionList2  ExpressionList2
```

是要与 TestExpression 进行比较

```b4x
        ' code2    的另一个表达式列表
     Case Else
        ' code3
 End Select

Select - Case
```

结构的工作原理如下：

1. 评估 **TestExpression**。

2. 如果 **ExpressionList1** 中的一个元素与 **TestExpression** 匹配，则执行 **code1** 并在 **End** **Select** 关键字之后的行继续。

3. 如果 **ExpressionList2** 中的一个元素与 **TestExpression** 匹配，则执行 **code2** 并继续 **End** **Select** 关键字之后的行。

4. 对于没有匹配的表达式，**TestExpression** 执行 **code3**

并在 **End** **Select** 关键字之后的行继续。

**TestExpression** 可以是任何表达式或值。

**ExpressionList1** 是任何表达式或值的列表。

例子：

```b4x
Select Value
```

Case 1, 2, 3, 4 Value 变量是一个数值。

```b4x
Select a + b
```

TestExpression 是 a + b 的总和

```b4x
     Case 12, 24

 Select Txt.CharAt(Index)  ' TestExpression 是给定索引处的字符。
     Case "A", "B", "C"

Sub Activity_Touch (Action As Int, X As Float, Y As Float)
    Select Action
      Case Activity.ACTION_DOWN

      Case Activity.ACTION_MOVE

      Case Activity.ACTION_UP

    End Select
End Sub
```

注意。 以下两者之间的差异:

B4X VB

```b4x
Select Value     Select Case Value
    Case 1, 2, 3, 4, 8, 9, 10      Case 1 To 4, 8 To 9
```

在 VB 中，关键字 Case 被添加在 Select 关键字之后。

VB 接受 Case 1 To 4，这在 B4X 中没有实现。

### 4.4 循环结构

B4X 中提供了不同的循环结构。

#### 4.4.1 For - Next

在 **For-Next** 循环中，代码块将被执行一定次数。

例子：

```b4x
For i = n1 To n2 Step n3 i  ' 增量变量
```

n1 初始值

```b4x
' 代码块 n2 终值
```

n3 步

```b4x
Next
```

**For–Next** 循环的工作原理如下：

1. 一开始，增量变量 **i** 等于初始值 **n1**。

```b4x
i = n1
```

1. 执行 **For** 和 **Next** 关键字之间的具体代码。
1. 到达 **Next** 时，增量变量 **i** 增加步长值 **n3**。

```b4x
i = i + n3。
```

1. 程序跳转回 **For**，比较增量变量 **i** 是否小于或等于最终值 **n2**。
- 测试 i \<= n2
1. 如果**是**，程序继续执行第 2 步，即 **For** 关键字之后的行。
1. 如果**否**，程序在 **Next** 关键字后面的行继续。

如果步长值等于“+1”，则不需要步长关键字。

```b4x
For i = 0 To 10  For i = 0 To 10 Step 1
```

是相同

```b4x
Next  Next
```

步长变量可以是负数。

```b4x
For i = n3 To 0 Step -1

Next
```

可以使用 Exit 关键字退出 For - Next 循环。

For i = 0 To 10 10 在本例中，如果变量 a 等于 0

```b4x
 ' code
 If A = 0 Then Exit  ' 然后退出循环。
 ' code
Next
```

**注意:** 以下两者之间的差异

B4X VB

```b4x
Next    Next i
Exit    Exit For
```

在 VB 中：

在 **Next** 关键字之后添加增量变量。

在 **Exit** 关键字之后指定循环类型。

#### 4.4.2 For - Each

它是 For - Next 循环的变体。

例子：

```b4x
For Each n As Type In Array
```

n 变量任何类型或对象

```b4x
Type
```

变量 n 的类型

```b4x
  ' 具体代码  Array 值或对象数组

 Next

For - Each
```

循环的工作原理如下：

1. 一开始，**n** 获取Array中第一个元素的值。

```b4x
n = Array(0)
```

1. 执行 **For** 和 **Next** 关键字之间的具体代码。
1. 当到达 **Next** 时，程序检查 **n** 是否是数组中的最后一个元素。
1. 如果**否**，变量 **n** 获取数组中的下一个值并继续执行步骤 2，即 **For** 关键字之后的行。

```b4x
n = Array(next)
```

1. 如果**是**，程序在 **Next** 关键字后面的行继续。

```b4x
For - Each
```

例子:

```b4x
Private Numbers() As Int
Private Sum As Int

Numbers = Array As Int(1, 3, 5 , 2, 9)

Sum = 0
For Each n As Int In Numbers
 Sum = Sum + n
Next
```

相同的示例，但带有 For - Next 循环:

```b4x
Private Numbers() As Int
Private Sum As Int
Private i As Int

Numbers = Array As Int(1, 3, 5 , 2, 9)

Sum = 0
For i = 0 To Numbers.Length - 1
 Sum = Sum + Numbers(i)
Next
```

此示例显示了 For - Each 循环的强大功能：

```b4x
 For Each lbl As Label In Activity
  lbl.TextSize = 20
 Next

For - Next
```

循环的相同示例：

```b4x
For i = 0 To Activity.NumberOfViews - 1
 Private v As View
 v = Activity.GetView(i)
 If v Is Label Then
  Private lbl As Label
  lbl = v
  lbl.TextSize = 20
 End If
Next
```

#### 4.4.3 Do - Loop

存在几种配置:

```b4x
Do While test test
```

是任何表达式

```b4x
 ' 代码 在 test 为 True 时执行代码
Loop

Do Until test test
```

是任何表达式

```b4x
 ' 代码 执行代码直到 test 为 True
Loop
```

**Do While-Loop** 循环的工作原理如下：

1. 一开始，对 **test** 进行评估。
1. 如果为 **True**，则执行代码
1. 如果 **False** 在 **Loop** 关键字之后的行继续。

**Do Until-Loop** 循环的工作原理如下：

1. 一开始，对 **test** 进行评估。
1. 如果为 **False**，则执行**代码**
1. 如果 **True** 在 **Loop** 关键字之后的行继续。

可以使用 Exit 关键字退出 Do-Loop 结构。

```b4x
Do While test
 ' 代码
 If a = 0 Then Exit  ' 如果 a = 0 则退出循环
 ' 代码
Loop
```

例子：

```b4x
Do Until Loop:
 Private i, n As Int

 i = 0
 Do Until i = 10
  ' 代码
  i = i + 1
 Loop

Do While Loop:
 Private i, n As Int

 i = 0
 Do While i < 10
  ' 代码
  i = i + 1
 Loop
```

读取一个文本文件并填写一个列表：

```b4x
Private lstText As List
Private line As String
Private tr As TextReader

tr.Initialize(File.OpenInput(File.DirInternal, "test.txt"))
lstText.Initialize
line = tr.ReadLine
Do While line <> Null
 lstText.Add(line)
 line = tr.ReadLine
Loop

tr.Close
```

**注意:** 以下两者之间的差异

B4X VB

```b4x
Exit    Exit Loop
```

在 VB 中，循环类型在 **Exit** 关键字之后指定。

VB 还接受以下循环，这些循环在 B4X 中不受支持。

```b4x
Do    Do
  ' 代码     ' 代码
Loop While test  Loop Until test
```

### 4.5 内联转换 As

**As** - 内联转换。 允许从一种类型到另一种类型的内联转换。 一些例子：

```b4x
 Dim Buttons As List = Array(Button1, Button2, Button3, Button4, Button5)
 Dim s As String = Buttons.Get(2).As(B4XView).Text
 Buttons.Get(2).As(B4XView).Text = "abc"
 Dim j As String = $"{
data: {
key1: value1,
complex_key2: {key: value2}
},
items: [0, 1, 2]
}"$

 Dim parser As JSONParser
 parser.Initialize(j)
 Dim m As Map = parser.NextObject
 Dim value1 As String = m.Get("data").As(Map).Get("key1")
 Dim value2 As String = m.Get("data").As(Map).Get("complex_key2").As(Map).Get("key")
```

而且，对于 B4J：

```b4x
Button1.As(JavaObject).RunMethod("setMouseTransparent", Array(True))
```

它也可以与数字一起使用，这在使用 JavaObject 调用外部 API 时特别有用，因为类型需要准确（对于 B4J）：

```b4x
 Log(Me.As(JavaObject).RunMethod("sum", Array((10).As(Float), (20).As(Double))))
 '相当于：
 Dim jme As JavaObject = Me
 Dim f As Float = 10
 Dim d As Double = 20
 Log(jme.RunMethod("sum", Array(f, d)))

#if Java
public double sum(float n1, double n2) {
return n1 + n2;
}
#End If
```

### 4.6 子程序

子程序是一段代码。 它可以是任意长度，并且具有独特的名称和定义的范围（以前面讨论的变量范围的方式）。 在 B4X 代码中，子程序称为“Sub”，相当于其他编程语言中的过程，函数，方法和子程序。 Sub 中的代码行从头到尾执行，如程序流程章节所述。

不建议使用包含大量代码的 Subs，它们的可读性会降低。

#### 4.6.1 声明

子程序通过以下方式声明：

```b4x
Sub CalcInterest (Capital As Double, Rate As Double) As Double
 Return Capital * Rate / 100
End Sub
```

它以关键字 **Sub** 开头，然后是子程序的名称，然后是参数列表，然后是返回类型，并以关键字 **End Sub** 结束。

子程序总是在模块的顶层声明，你不能将两个子程序嵌套在另一个里面。

#### 4.6.2 调用子程序

当你想执行子程序中的代码行时，你只需写下子程序的名称。

例如：

```b4x
Interest = CalcInterest(1234, 5.2)
```

Interest 子程序返回的值。

CalcInterest 子程序名称。

1235 传输到子程序的Capital值。

5.25 传输到子程序的Rate值。

#### 4.6.3 从另一个模块调用子程序

在代码模块中声明的子程序例程可以从任何其他模块访问，但例程的名称必须以声明它的模块的名称为前缀。

示例：如果 CalcInterest 例程在模块 MyModule 中声明，则调用例程必须是：

```b4x
Interest = MyModule.CalcInterest(1234, 5.2)
```

而不是：

```b4x
Interest = CalcInterest(1234, 5.2)
```

#### 4.6.4 命名

基本上，您可以为子程序命名任何对变量合法的名称。 建议使用有意义的名称命名子程序，例如示例中的 **CalcInterest**，这样您可以通过阅读代码来了解它的作用。

您可以添加无限数量的子程序到程序中，但不允许在同一个模块中有两个同名的子程序。

#### 4.6.5 参数

参数 Parameters 可以传输到子程序。 该列表遵循子程序名称。 参数列表放在括号中。

参数类型应直接在列表中声明。

```b4x
Sub CalcInterest (Capital As Double, Rate As Double) As Double
 Return Capital * Rate / 100
End Sub
```

在 B4X 中，参数是按值传输 by value 的，而不是按引用传输 by reference 的。

#### 4.6.6 返回值

子程序可以返回一个值，这可以是任何对象。

返回值是使用 Return 关键字完成的。

返回值的类型添加在参数列表之后。

```b4x
Sub CalcInterest(Capital As Double, Rate As Double) As Double
 Return Capital * Rate / 100
End Sub
```

您可以返回任何对象。

```b4x
Sub InitList As List
 Private MyList As List
 MyList.Initialize

 For i = 0 To 10
  MyList.Add("Test" & i)
 Next
 Return MyList
End Sub
```

如果要返回一个数组，则需要在对象类型的末尾添加一个括号。

```b4x
Sub StringArray As String ()
 Public strArr(2) As String
 strArr(0) = "Hello"
 strArr(1) = "world!"
 Return strArr
End Sub
```

如果要返回多维数组，则需要为每个补充维度添加逗号。

一个逗号表示二维数组。

```b4x
Sub StringMatrix As String (,)
 Public strMatrix(2,2) As String
 strMatrix(1,1) = "Hello world!"
 Return strMatrix
End Sub
```

### 4.7 可恢复子程序

可恢复子程序 (Resumable Subs) 是 B4A v7.00 / B4i v4.00 / B4J v5.50 中添加的一项新功能。它大大简化了异步任务的处理。

（此功能是无堆栈[协程](https://en.wikipedia.org/wiki/Coroutine)的变体。）

您可以在[论坛](https://www.b4x.com/android/forum/threads/b4x-resumable-subs-sleep-wait-for.78601/)中找到更多示例。

可恢复子程序的特殊功能是它们可以暂停，而无需暂停执行线程，稍后再恢复。

程序不会等待可恢复子程序继续。其他事件将照常引发。

任何具有一个或多个 Sleep 或 Wait For 调用的子程序都是可恢复子程序。

IDE 在子程序声明旁边显示此指示符：

```b4x
Private Sub CountDown(Start As Int)
 For i = Start To 0 Step -1
  Label1.Text = i
  Sleep(1000)
 Next
End Sub
```

#### 4.7.1 Sleep

暂停当前子执行并在指定时间后恢复。

```b4x
Sleep (Milliseconds As Int) Milliseconds,  time delay in milliseconds.
```

例子：

```b4x
Sleep(1000)
```

使用 Sleep 很简单：

```b4x
Log(1) Sleep(1000) Log(2)
```

潜艇将暂停 1000 毫秒，然后恢复。 您可以调用 Sleep(0) 来实现最短的暂停。这可用于刷新 UI。它是 DoEvents 的一个很好的替代方案（B4J 和 B4i 中不存在 DoEvents，在 B4A 中应避免使用）。

```b4x
Sub VeryBusySub
 For i = 1 To 10000000
  '做点什么
  If i Mod 1000 = 0 Then Sleep(0) '允许 UI 每 1000 次迭代刷新一次。
 Next
 Log("finished!")
End Sub
```

#### 4.7.2 Wait For

B4X 编程语言是事件驱动的。异步任务在后台运行，并在任务完成时引发事件。

使用新的 Wait For 关键字，您可以在当前子程序中处理事件。

例如，此代码将等待 GoogleMap Ready 事件（B4J 示例）：

```b4x
Sub AppStart (Form1 As Form, Args() As String)
 MainForm = Form1
 MainForm.RootPane.LoadLayout("1") 'Load the layout file.

 gmap.Initialize("gmap")
 Pane1.AddNode(gmap.AsPane, 0, 0, Pane1.Width, Pane1.Height)
 MainForm.Show
 Wait For gmap_Ready '<----------------
 gmap.AddMarker(10, 10, "Marker")
End Sub
```

使用 FTP 的稍微复杂一点的示例：

列出远程文件夹中的所有文件，然后下载所有文件：

```b4x
Sub DownloadFolder (ServerFolder As String)   FTP.List(ServerFolder)   Wait For FTP_ListCompleted (ServerPath As String, Success As Boolean, Folders() As      FTPEntry, Files() As FTPEntry) '<----   If Success Then     For Each f As FTPEntry In Files       FTP.DownloadFile(ServerPath & f.Name, False, File.DirApp, f.Name)       Wait For FTP_DownloadCompleted (ServerPath2 As String, Success As Boolean) '<----       Log($"File ${ServerPath2} downloaded. Success = ${Success}"$)      Next   End If   Log("Finish") End Sub
```

当调用 Wait For 关键字时，子程序会暂停，内部事件调度程序会在事件发生时将其恢复。如果事件从未发生，则子程序将永远不会恢复。程序仍将完全响应。

如果稍后使用同一事件调用 Wait For，则新的子程序实例将取代前一个。

假设我们要创建一个下载图像并将其设置为 ImageView 的子程序：

```b4x
'坏例子。不要使用。
Sub DownloadImage(Link As String, iv As ImageView)
 Dim job As HttpJob
 job.Initialize("", Me) 'note that the name parameter is no longer needed.
 job.Download(Link)
 Wait For JobDone(job As HttpJob)
 If job.Success Then
  iv.SetImage (job.GetBitmap) 'replace with iv.Bitmap = job.GetBitmap in B4A / B4i
 End If
 job.Release
End Sub
```

如果我们调用它一次，它就会正常工作（更准确地说，如果我们在前一次调用完成之前不再调用它）。

如果我们像这样调用它：

```b4x
DownloadImage("https://www.b4x.com/images3/android.png", ImageView1)
DownloadImage("https://www.b4x.com/images3/apple.png", ImageView2)
```

然后只会显示第二幅图像，因为第二次调用 Wait For JobDone 将覆盖前一个图像。

这将我们带到了 Wait For 的第二种变体。

为了解决这个问题，Wait For 可以根据事件发送者区分事件。

这是通过一个可选参数完成的： *Wait For* (\<sender\>) \<event signature\> 例子：

```b4x
'很好的例子。使用。
Sub DownloadImage(Link As String, iv As ImageView)
   Dim job As HttpJob
   job.Initialize("", Me) 'note that the name parameter is no longer needed.
   job.Download(Link)
   Wait For (job) JobDone(job As HttpJob)
   If job.Success Then
     iv.SetImage (job.GetBitmap) 'replace with iv.Bitmap = job.GetBitmap in B4A / B4i
   End If
   job.Release
End Sub
```

通过上述代码，每个可恢复的子实例将等待不同的事件，并且不会受到其他调用的影响。

不同之处在于 Wait For 行：

坏的： Wait For JobDone(job As HttpJob)

好的： Wait For (job) JobDone(job As HttpJob)

#### 4.7.3 代码流

```b4x
Sub S1
 Log("S1: A")
 S2
 Log("S1: B")
End Sub

Sub S2
 Log("S2: A")
 Sleep(0)
 Log("S2: B")
End Sub
```

输出为： S1: A S2: A S1: B S2: B

每当调用 Sleep 或 Wait For 时，当前子程序都会暂停。这相当于调用 Return。

#### 4.7.4 等待可恢复子程序任务完成

当一个子程序调用第二个可恢复子程序时，第一个子程序中的代码将在第一个 Sleep 或 Wait For 调用（在第二个子程序中）之后继续执行。 如果您想等待第二个子程序完成，那么您可以从第二个子程序引发一个事件并在第一个子程序中等待它：

```b4x
Sub FirstSub
 Log("FirstSub started")
 SecondSub
 Wait For SecondSub_Complete
 Log("FirstSub completed")
End Sub

Sub SecondSub
 Log("SecondSub started")
 Sleep(1000)
 Log("SecondSub completed")
 CallSubDelayed(Me, "SecondSub_Complete")
End Sub
```

日志： FirstSub started SecondSub started SecondSub completed FirstSub completed 注意：

- 使用 CallSubDelayed 比使用 CallSub 更安全。如果第二个子程序从未暂停（例如，如果仅根据某些条件调用 Sleep），CallSub 将失败。

- 这里有一个假设，即 FirstSub 在完成之前不会再次被调用。

#### 4.7.5 可恢复子程序返回值

可恢复子程序可以返回一个 *ResumableSub* 值。

例子：

```b4x
Sub Button1_Click
 Sum(1, 2)
 Log("after sum") End Sub

Sub Sum(a As Int, b As Int)
 Sleep(100) '这将导致代码流返回到父级
 Log(a + b) End Sub
```

输出:

```b4x
after sum
3
```

这就是为什么不能简单地返回一个值的原因。

**解决方案。**

可恢复的子程序可以返回一个名为 ResumableSub 的新类型。其他子程序可以使用此值等待子程序完成并获取所需的返回值。

```b4x
Sub Button1_Click    Wait For(Sum(1, 2)) Complete (Result As Int)    Log("result: " & Result)    Log("after sum") End Sub  Sub Sum(a As Int, b As Int) As ResumableSub    Sleep(100)    Log(a + b)    Return a + b End Sub
```

输出：

```b4x
3 result: 3 after sum
```

上述 Button1\_Click 代码等效于：

```b4x
Sub Button1_Click    Dim rs As ResumableSub = Sum(1, 2)    Wait For(rs) Complete (Result As Int)    Log("result: " & Result)    Log("after sum") End Sub
```

所需步骤如下：

1. 将 As ResumableSub 添加到可恢复子签名中。
1. 使用您想要返回的值调用 Return。
1. 在调用子程序中，使用 Wait For (\<sub here\>) Complete (Result As \<matching type\>) 调用可恢复子程序

注意事项和提示：

- 如果您不需要返回值但仍想等待可恢复子程序完成，则从可恢复子程序返回 Null，并将调用子程序中的类型设置为 Object。
- 多个子程序可以安全地调用可恢复子程序。完成事件将到达正确的父级。
- 您可以在其他模块中等待可恢复子程序（在 B4A 中，它仅与类相关）。
- 可以更改结果参数名称。

#### 4.7.6 B4A 仅限 KeyPress 和 Wait For MsgBox2Async

在 B4A 中，通常会检查“返回”键，以防止用户无意中退出程序。

您可以使用此代码：

```b4x
Sub Activity_KeyPress (KeyCode As Int) As Boolean '返回 True 以使用事件
 Select KeyCode
  Case KeyCodes.KEYCODE_BACK
   OpenMsgBox
   Return True
  Case Else
   Return False
 End Select
End Sub

Sub OpenMsgBox
 Private Answ As Int

 Msgbox2Async("Do you want to exit?", "E x i t", "Yes", "", "No", Null, False)
 Wait For Msgbox_Result (Answ As Int)
 If Answ = DialogResponse.POSITIVE Then
  Activity.Finish
 End If
End Sub
```

#### 4.7.7 DoEvents 已弃用 !

从 B4A v7.0 开始，DoEvents 调用将出现以下警告：

**DoEvents 已弃用。它可能导致稳定性问题。改用 Sleep(0)（如果确实需要）。**

DoEvents 的目的是允许在主线程繁忙时更新 UI。DoEvents 与模式对话框实现共享相同的实现，是一种低级实现。它访问进程消息队列并运行一些等待消息。

随着 Android 的发展，消息队列的处理变得更加复杂和脆弱。

弃用 DoEvents 的原因是：

1. 它是不稳定问题的主要来源。它可能导致难以调试的崩溃或 ANR（应用程序无响应）对话框。请注意，这也适用于模式对话框（例如 Msgbox 和 InputList）。
1. 有更好的方法可以让主线程保持空闲。例如，使用[异步 SQL 方法](https://www.b4x.com/android/forum/threads/b4x-sql-with-wait-for.79532/)而不是同步方法。
1. 它没有执行许多开发人员期望它执行的操作。由于它仅处理与 UI 相关的消息，因此大多数事件无法通过 DoEvents 调用引发。
1. 现在可以调用 Sleep 暂停当前子进程，并在处理完等待消息后恢复它。[Sleep 实现](https://www.b4x.com/android/forum/threads/b4x-resumable-subs-sleep-wait-for.78601/)与 DoEvents 完全不同。它不保留线程。而是在保留子进程状态的同时释放线程。
- 与仅处理与 UI 相关的消息的 DoEvents 不同，使用 Sleep 将处理所有消息并引发其他事件。（请注意，使用 Wait For 等待事件比在循环中调用 Sleep 更好。）
- 话虽如此，DoEvents 仍然存在，现有应用程序将完全像以前一样工作。

#### 4.7.8 对话框

模态对话框 = 保持主线程直到对话框关闭的对话框。

如上所述，模态对话框与 DoEvents 共享相同的实现。因此建议改用新的异步对话框。

使用 [Wait For](https://www.b4x.com/android/forum/threads/b4x-resumable-subs-sleep-wait-for.78601/) 实际上是一个简单的更改：

而不是：

```b4x
Dim res As Int = Msgbox2("Delete?", "Title", "Yes", "Cancel", "No", Null)
If res = DialogResponse.POSITIVE Then
 '...
End If
```

您应该使用：

```b4x
Msgbox2Async("Delete?", "Title", "Yes", "Cancel", "No", Null, False)
Wait For Msgbox_Result (Result As Int)
If Result = DialogResponse.POSITIVE Then
 '...
End If
```

*Wait For* 不会占用主线程。相反，它会保存当前子状态并释放它。当用户单击其中一个对话框按钮时，代码将恢复。

其他类似的新方法有：MsgboxAsync，InputListAsync 和 InputMapAsync。 除了 MsgboxAsync 之外，新方法还添加了一个新的 *可取消* 参数。如果该参数为真，则可以通过单击返回键或在对话框外部关闭对话框。这是旧方法的默认行为。

由于其他代码可以在异步对话框可见时运行，因此可能会同时出现多个对话框。

如果这种情况与您的应用相关，那么您应该在 Wait For 调用中设置发送方过滤器参数：

```b4x
Dim sf As Object = Msgbox2Async("Delete?", "Title", "Yes", "Cancel", "No", Null, False)
Wait For (sf) Msgbox_Result (Result As Int)
If Result = DialogResponse.POSITIVE Then
 '...
End If
```

这允许显示多条消息并且结果事件将被正确处理。

#### 4.7.9 带有Wait For的 SQL

新的可恢复子功能使得处理大型数据集变得更简单，同时对程序响应能力的影响最小。 插入数据的新标准方式是：

```b4x
For i = 1 To 1000
 SQL1.AddNonQueryToBatch("INSERT INTO table1 VALUES (?)", Array(Rnd(0, 100000)))
Next
Dim SenderFilter As Object = SQL1.ExecNonQueryBatch("SQL")
Wait For (SenderFilter) SQL_NonQueryComplete (Success As Boolean)
Log("NonQuery: " & Success)
```

步骤如下：

- 为每个应发出的命令调用 AddNonQueryToBatch。

- 使用 ExecNonQueryBatch 执行命令。这是一种异步方法。命令将在后台执行，完成后将引发 NonQueryComplete 事件。

- 此调用返回一个可用作发送方筛选器参数的对象。这很重要，因为可能有多个后台批处理执行正在运行。使用筛选器参数，在所有情况下，正确的 Wait For 调用都会捕获事件。

- 请注意，SQL1.ExecNonQueryBatch 在内部开始和结束事务。

##### 4.7.9.1 查询

在大多数情况下，查询速度会很快，因此应与 SQL1.ExecQuery2 同步发出。但是，如果查询速度很慢，则应切换到 SQL1.ExecQueryAsync：

```b4x
Dim SenderFilter As Object = SQL1.ExecQueryAsync("SQL", "SELECT * FROM table1", Null)
Wait For (SenderFilter) SQL_QueryComplete (Success As Boolean, rs As ResultSet)
If Success Then
 Do While rs.NextRow
  Log(rs.GetInt2(0))
 Loop
 rs.Close
Else
 Log(LastException)
End If
```

与前一种情况一样，ExecQueryAsync 方法返回一个用作发送方过滤器参数的对象。

提示：

1. B4A 中的 ResultSet 类型扩展了 Cursor 类型。如果愿意，您可以将其更改为 Cursor。使用 ResultSet 的优点是它与 B4J 和 B4i 兼容。
1. 如果查询返回的行数很大，则 Do While 循环在调试模式下会很慢。您可以将其放在不同的子项目中并清理项目（Ctrl + P），以使其更快：

```b4x
 Wait For (SenderFilter) SQL_QueryComplete (Success As Boolean, rs As ResultSet)
 If Success Then
  WorkWithResultSet(rs)
 Else
  Log(LastException)
 End If
End Sub

Private Sub WorkWithResultSet(rs As ResultSet)
 Do While rs.NextRow
  Log(rs.GetInt2(0))
 Loop
 rs.Close
End Sub
```

这与可恢复子系统中当前已禁用的调试器优化有关。

在发布模式下，两种解决方案的性能将相同。

##### 4.7.9.2 B4J

- 需要 jSQL v1.50+ ([https://www.b4x.com/android/forum/threads/updates-to-internal-libaries.48274/#post-503552](https://www.b4x.com/android/forum/threads/updates-to-internal-libaries.48274/)).
- 建议将日志模式设置为WAL：[https://www.b4x.com/android/forum/t...ent-access-to-sqlite-databases.39904/#content](https://www.b4x.com/android/forum/t...ent-access-to-sqlite-databases.39904/)

#### 4.7.10 注意事项和提示

- 在大多数情况下，可恢复子程序在发布模式下的性能开销应该微不足道。在调试模式下，开销可能会更大。（如果这成为一个问题，则将代码中运行缓慢的部分移至从可恢复子程序调用的其他子程序。）
- 等待事件处理程序先于常规事件处理程序。
- 可恢复子程序不会创建额外的线程。代码由主线程或服务器解决方案中的处理程序线程执行。

### 4.8 事件

在面向对象编程中，我们有可以对不同用户操作（称为事件）做出反应的对象。

对象可以引发的事件的数量和类型取决于对象的类型。

#### 4.8.1 B4A

在安卓中，用户界面对象被称为“视图”。

不同视图的事件摘要：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th class="cell-wide" colspan="18">Events事件</th></tr>
<tr><th >Views 视图</th><th >Click</th><th >LongClick</th><th >Touch</th><th >Down</th><th >Up</th><th >KeyPress</th><th >KeyUp</th><th >ItemClick</th><th >ItemLongClick</th><th >CheckedChange</th><th >EnterPressed</th><th >FocusChanged</th><th >TextChanged</th><th >ScrollChanged</th><th >ValueChanged</th><th >TabChanged</th><th >OverrideUrl</th><th >PageFinished</th></tr>
</thead>
<tbody>
<tr><td >Activity</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >CheckBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >EditText</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >HorizontalScrollView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Label</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ListView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Panel</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >RadioButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ScrollView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >SeekBar</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td></tr>
<tr><td >Spinner</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TabHost</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ToggleButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >WebView</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
</tbody>
</table>
</div>

最常见的事件是：

**Click** 当用户点击视图时引发事件。

例子： Sub **Button1\_Click** ' 您的代码 End Sub

**LongClick** 当用户点击视图并按住一段时间时引发事件。 例子： Sub **Button1\_LongClick** ' 您的代码 End Sub

**Touch** (Action As Int, X As Float, Y As Float) 当用户触摸屏幕时引发事件。 处理三种不同的操作： - Activity.ACTION\_DOWN, 用户触摸屏幕。 - Activity.ACTION\_MOVE, 用户移动手指而不离开屏幕。 - Activity.ACTION\_UP, 用户离开屏幕。 给出了手指位置的 X 和 Y 坐标。

例子：

```b4x
Sub Activity_Touch (Action As Int, X As Float, Y As Float)   Select Action   Case Activity.ACTION_DOWN     ' 您的 DOWN 操作代码   Case Activity.ACTION_MOVE     ' 您的 MOVE 行动代码   Case Activity.ACTION_UP     ' 您的 UP 行动代码   End Select End Sub
```

**CheckChanged** (Checked As Boolean) 当用户点击 CheckBox 或 RadioButton 时引发的事件 如果视图被选中，则 Checked 等于 True，如果未选中，则 Checked 等于 False。 例子： Sub **CheckBox1\_CheckedChange**(Checked As Boolean) If Checked = True Then ' 您的代码（如果已检查） Else ' 您的代码（如果未检查） End If End Sub

**KeyPress** (KeyCode As Int) As Boolean 当用户按下物理或虚拟按键时引发事件。

KeyCode 是所按下按键的代码，您可以使用 KeyCodes 关键字获取它们。 ![B4A](images/fig-007.png) 事件可以返回：

- True，事件已被“消耗”，操作系统认为事件已执行，不会采取进一步行动。

- False，事件未被消耗，并传输到系统进行进一步操作。

例子：

```b4x
Sub Activity_KeyPress(KeyCode As Int) As Boolean   Private Answ As Int   Private Txt As String      If KeyCode = KeyCodes.KEYCODE_BACK Then ' 检查 KeyCode 是否为 Back Key     Txt = "Do you really want to quit the program ?"     Answ = Msgbox2(Txt,"A T T E N T I O N","Yes","","No",Null)' 消息框     If Answ = DialogResponse.POSITIVE Then  ' 如果返回值为 Yes，则       Return False    ' 返回 = False 事件 不会被消耗     Else     '    我们离开程序       Return True    ' 返回 = True 事件 将被消耗以避免     End If     '               退出程序   End If End Sub
```

#### 4.8.2 B4i

在 iOS 中，用户界面对象被称为“视图”。

不同视图的事件摘要：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th class="cell-wide" colspan="15">Events 事件</th></tr>
<tr><th >Views 视图</th><th >Click</th><th >LongClick</th><th >BeginEdit</th><th >EndEdit</th><th >EnterPressed</th><th >TextChanged</th><th >Touch</th><th >Resize</th><th >ScrollChanged</th><th >ValueChanged</th><th >ItemSelected</th><th >IndexChanged</th><th >OverrideUrl</th><th >PageFinished</th></tr>
</thead>
<tbody>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TextField</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TextView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Label</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Panel</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ScrollView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Slider</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Picker</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td></tr>
<tr><td >Stepper</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Switch</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >SegmentedControl</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >Slider</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Stepper</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >WebView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
</tbody>
</table>
</div>

最常见的事件是：

**Click** 当用户点击视图时引发事件。 例子： Private Sub **Button1\_Click** ' 您的代码 End Sub

**LongClick** 当用户点击视图并按住一段时间时引发事件。 例子： Private Sub **Button1\_LongClick** ' 您的代码 End Sub

**Touch** (Action As Int, X As Float, Y As Float) 当用户触摸屏幕上的面板时引发事件。 处理三种不同的操作： - Panel.ACTION\_DOWN, 用户触摸屏幕。 - Panel.ACTION\_MOVE, 用户移动手指而不离开屏幕。 - Panel.ACTION\_UP, 用户离开屏幕。 手指位置的 X 和 Y 坐标以点为单位给出，而不是以像素为单位。 例子： Private Sub **Panel\_Touch** (Action As Int, X As Float, Y As Float) Select Action Case Panel.ACTION\_DOWN ' 您的 DOWN操作代码 Case Panel.ACTION\_MOVE ' 您的 MOVE 行动代码 Case Panel.ACTION\_UP ' 您的 UP 行动代码 End Select End Sub

#### 4.8.3 B4J

用户界面对象在 Java 中被称为“节点”(Nodes)。

不同节点的事件摘要：

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th ></th><th class="cell-wide" colspan="19">Events</th></tr>
<tr><th >Nodes</th><th >Action</th><th >FocusChanged</th><th >MouseClicked</th><th >MouseDragged</th><th >MouseMoved</th><th >MouseEntered</th><th >MouseExited</th><th >MousePressed</th><th >MouseReleased</th><th >Resize</th><th >CheckedChange</th><th >SelectedIndexChangedd</th><th >ValueChange</th><th >SelectedChange</th><th >H / VScrollChanged</th><th >TabChanged</th><th >TextChanged</th><th >PageFinished</th><th >Touch</th></tr>
</thead>
<tbody>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Canvas</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >CheckBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ChoiceBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ComboBox</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Label</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ListView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Pane</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >RadioButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >ScrollPane</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Slider</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >Spinner</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >TabPane</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td></tr>
<tr><td >TextArea</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >TextField</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ToggleButton</td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td></tr>
<tr><td >WebView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
</tbody>
</table>
</div>

最常见的事件是：

**Action** 当用户点击节点（按钮或文本字段）时引发事件。 例子： Private Sub **Button1\_Action** ' 您的代码 End Sub

**FocusChanged** (HasFocus As Boolean) 当节点获得或失去焦点时引发事件。 例子： Private Sub **TextField****1\_FocusChanged** (HasFocus As Boolean) ' 您的代码 End Sub

**MouseClicked** (EventData As MouseEvent) 当用户点击节点时引发事件。 例子： Private Sub **Pane1\_MouseClicked** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseDragged** (EventData As MouseEvent) 当用户拖动节点（按下按钮移动）时引发事件。

类似于 B4A Touch 事件中的 ACTION\_MOVE。 例子： Private Sub **Pane1\_MouseDragged** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseEntered** (EventData As MouseEvent) 当用户进入节点时引发的事件。 例子： Private Sub **Pane1\_MouseEntered** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseExited** (EventData As MouseEvent) 当用户退出节点时引发的事件。 例子： Private Sub **Pane1\_MouseExited** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseMoved** (EventData As MouseEvent) 当用户移动到节点上（没有按下按钮）时引发事件。 例子： Private Sub **Pane1\_MouseMoved** (EventData As MouseEvent) ' 您的代码 End Sub

**MousePressed** (EventData As MouseEvent) 当用户按下节点时引发事件。

类似于 B4A Touch 事件中的 ACTION\_DOWN。 例子： Private Sub **Pane1\_MousePressed** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseReleased** (EventData As MouseEvent) 当用户释放节点时引发事件。

类似于 B4A Touch 事件中的 ACTION\_UP。 例子： Private Sub **Pane1\_MouseReleased** (EventData As MouseEvent) ' 您的代码 End Sub

**MouseEvent** MouseEvent 对象中包含的数据：

**ClickCount** 返回与此事件相关的点击次数。

**Consume** 消耗当前事件并阻止其被节点父级处理。

**MiddleButtonDown** 如果中间按钮当前处于按下状态，则返回 true。

**MiddleButtonPressed** 如果中间按钮负责引发当前点击事件，则返回 true。

**PrimaryButtonDown** 如果主按钮当前处于按下状态，则返回 true。

**PrimaryButtonPressed** 如果主按钮负责引发当前点击事件，则返回 true。

**SecondaryButtonDown** 如果辅助按钮当前处于按下状态，则返回 true。

**SecondaryButtonPressed** 如果辅助按钮负责引发当前点击事件，则返回 true。

**X** 返回与节点边界相关的 X 坐标。

**Y** 返回与节点边界相关的 Y 坐标。 例子： Private Sub **pnlMain\_MouseMoved** (EventData As MouseEvent) Private x, y As Int If EventData.MiddleButtonPressed = True Then x = EventData.X y = EventData.Y ' 其他代码 End If End Sub

**Touch** (Action As Int, X As Float, Y As Float) 当用户“触摸”屏幕时引发事件。

此事件类似于 B4A 和 B4i 中的触摸事件。 处理三种不同的操作： - Pane1.TOUCH\_ACTION\_DOWN, 用户触摸屏幕。 - Pane1.TOUCH\_ACTION\_MOVE, 用户移动手指而不离开屏幕。 - Pane1.TOUCH\_ACTION\_UP, 用户离开屏幕。 给出了鼠标光标位置的 X 和 Y 坐标。 例子： Sub **Pane1****\_Touch** (Action As Int, X As Float, Y As Float) Select Action Case Pane1.TOUCH\_ACTION\_DOWN ' 您的 DOWN行动代码 Case Pane1.TOUCH\_ACTION\_MOVE ' 您的 MOVE 行动代码 Case Pane1.TOUCH\_ACTION\_UP ' 您的 UP 行动代码 End Select End Sub 或 Sub **Pane1\_Touch** (Action As Int, X As Float, Y As Float) Select Action Case 0 'DOWN ' 您的 DOWN行动代码 Case 2 'MOVE ' 您的 MOVE 行动代码 Case 1 'UP ' 您的 UP 行动代码 End Select End Sub

#### 4.8.4 B4R

在 B4R 中，只有 Pin 和 Timer 对象会引发事件：

- Pin **StateChanged** (State As Boolean) 当引脚改变其状态时引发事件。 例子： Sub Pin1\_StateChanged(State As Boolean) ' 您的代码 End Sub
- Timer **Tick** 每隔给定间隔引发事件 例子： Private Timer1 As Timer Timer1.Initialize("Timer1\_Tick",1000) Sub **Timer1\_Tick** ' 您的代码 End Sub 请注意，B4R 中的初始化方法与其他 B4X 产品不同。
- 您必须声明完整的子名称，如 "Timer1\_Tick"，而不是像其他产品中那样声明 "Timer1"。

#### 4.8.5 用户界面摘要

“标准”用户界面对象。

这显示了三个操作系统之间的差异。

一些不作为标准对象存在的视图/节点可以作为 CustomViews 存在于其他操作系统中。您应该查看论坛。

<div class="table-wrap">
<table class="doc-table">
<thead>
<tr><th >View / node</th><th >B4A</th><th >B4i</th><th >B4J</th></tr>
</thead>
<tbody>
<tr><td >Activity</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >Button</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >CheckBox</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >EditText</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >HorizontalScrollView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ImageView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Label</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ListView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Panel</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >RadioButton</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ScrollView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >SeekBar</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >Spinner</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TabHost</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td ></td></tr>
<tr><td >ToggleButton</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >WebView</td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TextField</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TextView</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >ScrollView 与 B4A 2D 不同</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Slider</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Picker</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Stepper</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Switch</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >SegmentedControl</td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td><td ></td></tr>
<tr><td >Canvas  独立节点</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ChoiceBox</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ComboBox</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >Pane  类似于 B4A 和 B4i 中的面板</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >ScrollPane  similar to ScrollView</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TabPane</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
<tr><td >TextArea</td><td ></td><td ></td><td class="cell-yes"><span class="check" aria-label="支持">✓</span></td></tr>
</tbody>
</table>
</div>

对于跨平台项目，您可以查看 [B4X 跨平台项目](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)手册和更具体的[第 4 章。兼容性 B4A B4i B4J XUI](https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html)。

### 4.9 库

库为 B4X 添加了更多对象和功能。

其中一些库随 B4X 产品一起提供，是标准开发系统的一部分。

其他库通常由用户开发，可以下载（仅限注册用户）以向 B4X 开发环境添加补充功能。

当您需要一个库时，您必须：

- 如果您已经有该库，请在 Libs 选项卡中检查它。

- 对于其他库，请检查它是否是最新版本。

您可以在文档页面 [B4A](https://www.b4x.com/android/documentation.html)，[B4i](https://www.b4x.com/b4i/documentation.html)，[B4J](https://www.b4x.com/b4j/documentation.html)，[B4R](https://www.b4x.com/b4r/documentation.html) 中查看版本

或在论坛中的 [Libraries Google 表格](https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m_ywBoJvZ47gSTVAuN_X04SI0_XBw/edit)中查看。

要查找库文件，请在您的互联网浏览器中使用类似 [http://www.b4x.com/search?query=betterdialogs+library](http://www.b4x.com/search?query=betterdialogs+library)

的查询。

- 如果**是**，则检查列表中的库以将其选中。 ![库](images/fig-008.png)

- 如果**不是**，请下载库，解压并将

\<库名称\>.jar 和 \<库名称\>.xml 文件复制到给定产品的附加库文件夹。

如果是 B4XLibrary，请将 \<库名称\>.b4xlib 文件复制到附加库\\B4X 文件夹。

- 右键单击 Lib 区域，然后单击 ![库](images/fig-009.png) 并选中列表中的库以将其选中。 ![库](images/fig-010.png)

#### 4.9.1 标准库

标准 B4X 库保存在 B4X 程序文件夹中的 Libraries 文件夹中。

通常位于：

C:\\Program Files\\Anywhere Software\\B4A\\Libraries

C:\\Program Files\\Anywhere Software\\B4i\\Libraries

C:\\Program Files\\Anywhere Software\\B4J\\Libraries

C:\\Program Files\\Anywhere Software\\B4R\\Libraries

#### 4.9.2 附加库文件夹

附加库由两个文件组成：*xxx*.jar 和 *xxx*.xml 文件。

B4X 库只有一个文件 *xxx.b4xlib*。

对于附加库，需要设置一个特殊文件夹以将它们保存在其他地方。

此文件夹必须具有以下结构：

![附加库文件夹](images/fig-011.png) B4A 附加库文件夹。

B4i 附加库文件夹。

B4J 附加库文件夹。

B4R 附加库文件夹。

[B4X 库](https://www.b4x.com/guides/B4XLanguage.html)文件夹。

代码片段文件夹。B4X 文件夹中的子文件夹。

B4X 库 XML 文件的文件夹。

每个产品一个子文件夹：B4A，B4i，B4J，B4R 以及用于 B4X 库的另一个 B4X。

当您安装 B4X 产品的新版本时，所有标准库都会自动更新，但附加库不会包含在内。特殊文件夹的优点是您无需关心它们，因为安装新版本的 B4X 时此文件夹不会受到影响。

附加库不会随新版本的 B4X 系统更新。

当 IDE 启动时，它首先在 B4X 的 Libraries 文件夹中查找可用的库，然后在附加库文件夹中查找。![附加库文件夹](images/fig-012.png)

要设置特殊的附加库文件夹，请单击 IDE 菜单上的“工具/配置路径”。

在我的系统中，我添加了一个 B4XlibXMLFiles 文件夹用于存放 XML 帮助文件。

标准库和附加库都有一个 XML 文件。B4X 库没有。

但是，如果您使用 [B4X 帮助查看器](https://www.b4x.com/android/forum/threads/b4x-help-viewer.46969/)，您会对这些帮助文件感兴趣（如果它们可用）。B4X 帮助查看器在 [B4X 帮助工具手册](https://www.b4x.com/guides/B4XHelpTools/?page=18)中有说明。

您可以使用此工具为 b4xlib 库创建 xml 文件：[b4xlib – XML 生成](https://www.b4x.com/android/forum/threads/tool-b4xlib-xml-generation.101450/)。

##### 4.9.2.1 路径配置 B4A

![路径配置 B4A](images/fig-013.png)

输入文件夹名称并点击 ![路径配置 B4A](images/fig-014.png) .

##### 4.9.2.2 路径配置 B4i

![路径配置 B4i](images/fig-015.png)

##### 4.9.2.3 路径配置 B4J

![路径配置 B4J](images/fig-016.png)

##### 4.9.2.4 路径配置 B4R

![路径配置 B4R](images/fig-017.png)

#### 4.9.3 B4X 库 \*.b4xlib

B4X 库是 B4A 8.80，B4i 5.50 和 B4J 7.00 中引入的跨平台库。

这些库包含跨平台类，无需编译为库。

B4XLibraries 在 [B4X 自定义视图手册](https://www.b4x.com/guides/B4XCustomViews.html)中进行了说明。

B4X 库是一个简单的 zip 文件，具有以下结构：

- 代码模块。支持所有类型，包括活动和服务。
- 文件，包括布局文件。
- 可选清单文件，具有以下字段：
  - 版本
  - 作者
  - DependsOn（所需库的列表），支持的平台。字段可以在平台之间共享，也可以是特定于平台的。
- 代码片段文件夹，其中包含特定于库的代码片段。

文件和代码模块也可以是特定于平台的。

创建 B4X 库非常简单。您只需创建一个包含这些资源的 zip 文件。Zip 文件扩展名应为 b4xlib。就这样。

请注意，可以从 B4X 库中提取源代码。

B4X 库与“库”选项卡中的所有其他库一样出现。

示例：AnotherDatePicker.b4xlib

zip 文件结构：

![B4X 库 *.b4xlib](images/fig-018.png)

*Files*包含所有需要的文件，即示例中的三个布局文件。

![B4X 库 *.b4xlib](images/fig-019.png)

*AnotherDatePicker.bas* 是跨平台自定义视图文件。

*Manifest.txt* 包含：

Version=2.00 版本号。

B4J.DependsOn=jXUI, jDateUtils 用于 B4J 的库。

B4A.DependsOn=XUI, DateUtils 用于 B4A 的库。

B4i.DependsOn=iXUI, iDateUtils 用于 B4i 的库。

将 xxx.b4xlib 文件复制到AdditionalLibaries\\B4X 文件夹。

如果有 xxx.xml 文件，则不能将其保存在那里，而应保存在另一个文件夹中。

B4XLibraries 在 [B4X 自定义视图手册](https://www.b4x.com/guides/B4XCustomViews/?page=1)中有说明。

#### 4.9.4 加载和更新库

在 B4X 网站上可以找到官方和附加库的列表以及相关帮助文档的链接：

B4A Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

B4i Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

B4J Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

B4R Documentation page: [List of Libraries](https://www.b4x.com/android/documentation.html).

Or in the [B4X Libraries Google sheet](https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m_ywBoJvZ47gSTVAuN_X04SI0_XBw/edit).

要查找库文件，请在您的互联网浏览器中使用类似 [http://www.b4x.com/search?query=betterdialogs+library](http://www.b4x.com/search?query=betterdialogs+library)

的查询。

要加载或更新库，请按照以下步骤操作：

将库 zip 文件下载到某处。

把它解压。

将 xxx.jar 和 xxx.xml 文件复制到

B4X 库文件夹（用于标准 B4X 库）

附加库文件夹 附加库文件夹（用于附加库）。

右键单击 [库管理器选项卡](https://www.b4x.com/guides/B4XIDE/?page=110)，然后单击 ![加载和更新库](images/fig-009.png) 并选择库。 ![加载和更新库](images/fig-010.png)

#### 4.9.5 错误消息“您是否缺少库引用？”

如果您收到类似这样的消息，则意味着您忘记检查 Lib Tab 列表中的指定库！

![错误消息“您是否缺少库引用？”](images/fig-020.png)

#### 4.9.6 在哪里可以找到库？

要查找库，您可以：

• 在论坛中搜索其名称。

• 或查看在线库索引。

##### 4.9.6.1 在线库索引

您可以通过以下链接查看在线库索引：[https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m\_ywBoJvZ47gSTVAuN\_X04SI0\_XBw/edit#gid=0](https://docs.google.com/spreadsheets/d/1qFvc3Q70RriJS3m_ywBoJvZ47gSTVAuN_X04SI0_XBw/edit)

截屏：

![在线库索引](images/fig-021.png)

![在线库索引](images/fig-022.png)

您将找到：

• 库名称。

• 简短描述。

• 文件名（不带扩展名）和相关平台。

• 上次更新：最新版本和更新日期。

• 作者

• IDE 评论此评论将显示在库管理器中的 IDE 中。

• 论坛链接：此链接将引导您进入找到库的论坛主题。

### 4.10 字符串操作

#### 4.10.1 B4A, B4i, B4J 字符串

B4A，B4i 和 B4J 允许像其他 Basic 语言一样进行字符串操作，但有一些区别。

这些操作可以直接在字符串上完成。

示例：

```b4x
txt = "123,234,45,23"
txt = txt.Replace(",", ";")
```

结果：123;234;45;23

不同的功能包括：

**CharAt(Index)** 返回给定索引处的字符。

**CompareTo(Other)** 按字典顺序将该字符串与其他字符串进行比较。

**Contains(SearchFor)** 测试字符串是否包含给定的 SearchFor 字符串。

**EndsWith(Suffix)** 如果字符串以给定的后缀子字符串结尾，则返回 True。

**EqualsIgnoreCase(Other)** 如果两个字符串相等（忽略大小写），则返回 True。

**GetBytes(Charset)** 将 Charset 字符串编码为新的字节数组。

**IndexOf(SearchFor)** 返回字符串中 SearchFor 第一次出现的索引。索引从 0 开始。如果未找到任何结果，则返回 -1。

**IndexOf2(SearchFor, Index)** 返回字符串中 SearchFor 第一次出现的索引。从给定的索引开始搜索。

索引从 0 开始。如果未找到任何结果，则返回 -1。

**LastIndexOf(SearchFor)** 返回字符串中 SearchFor 第一次出现的索引。搜索从字符串的末尾开始，然后前进到开头。 索引从 0 开始。如果未找到任何结果，则返回 -1。

**LastIndexOf2(SearchFor)** 返回字符串中 SearchFor 第一次出现的索引。搜索从给定的索引开始并前进到开头。

索引从 0 开始。如果未找到任何结果，则返回 -1。

**Le****n****g****th** 返回字符串的长度，字符数。

**Replace(Target, Replacement)** 返回用 Replacement 替换所有出现的 Target 后产生的新字符串。

**StartsWith(Prefix)** 如果此字符串以给定的前缀开头，则返回 True。**Substring(BeginIndex)** 返回一个新字符串，它是原始字符串的子字符串。 新的字符串将包含 BeginIndex 处的字符并延伸到字符串的末尾。

**Substring2(BeginIndex,** **EndIndex)** 返回一个新字符串，它是原始字符串的子字符串。新字符串将包含 BeginIndex 处的字符并延伸到 EndIndex 处的字符，但不包括最后一个字符。 请注意，EndIndex 是结束索引，而不是其他语言中的长度。

**ToLowerCase** 返回将该字符串小写化后的新字符串。

**ToUpperCase** 返回将该字符串大写后的新字符串。

**Trim** 返回原始字符串的副本，不包含任何前导或尾随空格。

**注意：**字符串函数区分大小写。

如果您想使用不区分大小写的函数，则应使用 ToLowerCase 或 ToUpperCase。

例子：

```b4x
NewString = OriginalString.ToLowerCase.StartsWith("pre")
```

#### 4.10.2 字符串连接

连接字符串的连接字符是：&

例子：

- 字符串 Private MyString As String MyString = "aaa" & "bbb" & "ccc" 结果： aaabbbccc
- 字符串和数字 MyString = "$: " & 1.25 结果： $: 1.25
- 字符串和变量，它可以是另一个字符串或数字。 Private Val As Double Val = 1.25 MyString = "$: " & Val 结果： $: 1.25

不要与 VB 语法混淆：

```b4x
MyString = "aaa" + "bbb" + "ccc"
```

这不管用！

#### 4.10.3 B4A, B4i, B4J 字符串生成器

StringBuilder 是一个可变字符串，与不可变的常规字符串不同。

当您需要连接多个字符串时，StringBuilder 特别有用。

下面的代码演示了StringBuilder的性能提升：

```b4x
Dim start As Long  start = DateTime.Now  '常规字符串  Dim s As String  For i = 1 To 5000    s = s & i  Next  Log(DateTime.Now - start)  '字符串生成器  start = DateTime.Now  Dim sb As StringBuilder  sb.Initialize  For i = 1 To 5000    sb.Append(i)  Next  Log(DateTime.Now - start)
```

在真实设备上测试，第一个“for 循环”大约需要 20 秒，第二个需要不到十分之一秒。

原因是代码：s = s & i 每次迭代都会创建一个新字符串（字符串是不可变的）。

方法 StringBuilder.ToString 将对象转换为字符串。

##### 4.10.3.1 StringBuilder 方法

```b4x
Append (Text As String) As StringBuilder
```

在末尾附加指定文本。

返回相同的对象，因此您可以链接方法。

示例：  sb.Append("First line").Append(CRLF).Append("Second line")

**Initialize**

初始化对象。 例子： Dim sb As StringBuilder sb.Initialize sb.Append("The value is: ").Append(其他变量).Append(CRLF)

```b4x
Insert (Offset As Int, Text As String) As StringBuilder
```

在指定偏移量处插入指定文本。

**IsInitialized** As Boolean

是否已初始化为布尔值

**Length** As Int \[只读\]

返回字符数。

```b4x
Remove (StartOffset As Int, EndOffset As Int) As StringBuilder
```

删除指定的字符。

StartOffset - 要删除的第一个字符。

EndOffset - 结束索引。此字符不会被删除。

**ToString** As String

将对象转换为字符串。

#### 4.10.4 智能字符串文字

“智能字符串”文字是标准字符串文字的更强大版本。

它具有三个主要优点：

1. **支持多行字符串**：无需使用换行连接符，直接在 $"..."$ 中编写多行。

2. **无需转义引号**：内部的双引号和单引号不需要转义，使含引号文本更易编写。

3. **支持字符串插值**：可以在字符串中直接嵌入 B4X 代码表达式，编译时会被替换为实际数值。

智能字符串文字以 $" 开头，以 "$" 结尾。

**示例 - 基本用法**：

```b4x
Dim greeting As String = $"Hello, world!"
Log($"The answer is: ${42}"$)
```

**示例 - 含引号文本**：

```b4x
Log($"他说：“不需要转义” $"$)
```

##### 4.10.4.1 字符串插值

智能字符串可以保存零个或多个带有代码的占位符。占位符可以轻松格式化。

占位符以 $\[可选格式化程序\]{ 开头，以 } 结尾：

```b4x
Log($"5 * 3 = ${5 * 3}"$) '5 * 3 = 15
```

您可以在占位符内放置任何您喜欢的代码。

```b4x
Dim x = 1, y = 2, z = 4 As Int Log($"x = ${x}, y = ${y}, z = ${Sin(z)}"$) 'x = 1, y = 2, z = -0.7568024953079282
```

这是一个编译时功能。例如，您无法从文件加载字符串。

##### 4.10.4.2 数字格式化程序

数字格式化程序允许您设置整数的最小数量和小数的最大数量。它类似于 NumberFormat 关键字。

数字格式化程序结构：MinIntegers.MaxFractions。MaxFractions 组件是可选的。

示例：

```b4x
Dim h = 2, m = 15, s = 7 As Int Log($"剩余时间 $2{h}:$2{m}:$2{s}"$) '剩余时间 02:15:07 Log($"10 / 7 = $0.3{10 / 7}"$) '10 / 7 = 1.429 Log($"$1.2{"该值不是数字!"}"$) 'NaN
```

##### 4.10.4.3 其他格式化程序

请注意，格式化程序不区分大小写。

**Date** - 相当于 DateTime.Date:

```b4x
Log($"当前日期为 $date{DateTime.Now}"$) '当前日期为 02/02/2015
```

**Time** - 相当于 DateTime.Time:

```b4x
Log($"当前时间为 $time{DateTime.Now}"$) '当前时间为 11:17:45
```

**DateTime** - 相当于 DateTime.Date & " " & DateTime.Time:

```b4x
Log($"当前时间为 $DateTime{DateTime.Now}"$) '当前时间为 02/02/2015 11:18:36
```

**XML** - 转义五个 XML 实体 (", ', \<, \>, &):

```b4x
Dim UserString As String = $"它会破坏您的解析器 ><'"&?"$ Log($"  ' 用户输入是： $xml{UserString}"$) '用户输入是：它会破坏您的解析器 &gt;&lt;&#39;&quot;&amp;?
```

这对于 html 内容也很有用。

#### 4.10.5 B4A, B4i 字符序列 CS生成器

CharSequence 是 Android SDK 中的原生接口。它是字符串类型的底层表示，提供比 String 更多的底层操作功能。

**String 是 CharSequence 的一种实现**：在 B4A/B4i/B4J 中，普通的 String 变量可以 wherever CharSequence 期望的地方使用。

CharSequence 还有其他实现，它们提供了更多功能，允许我们格式化字符串、添加图像，甚至使文本的某些部分可点击。

从 B4A v6.80 开始，许多方法都接受 CharSequence 而不是 String。现有代码将正常工作，因为您可以传递常规字符串。但是，您现在还可以传递更有趣的 CharSequence。

**库开发人员请注意**：如果您的库调用与 CharSequence 一起使用的 API，那么您应该将方法签名更改为使用 CharSequence 而不是 String。这将允许开发人员格式化文本并使用高级样式。

本节介绍 CSBuilder 对象，它是创建带有样式的 CharSequence 的主要方式。

CSBuilder 与 StringBuilder 类似。它不是构建字符串，而是构建包含样式信息的 CharSequence。这使其非常适合创建带有颜色、粗体、下划线和其他格式的动态文本。

使用它非常简单，因为几乎所有方法都会返回对象本身。这使我们能够链接方法调用，创建简洁、可读的代码。

##### 4.10.5.1 文本

文本始终使用 Append 方法附加。您可以链接多个 Append 调用来构建复杂的文本字符串。



![文本](images/fig-023.png) 默认背景颜色可能因 Android 版本的不同而不同。

CSBuilder 的几乎所有方法都会返回对象本身。这使我们能够链接方法调用。

文本始终使用 Append 方法附加。

可以设置各种属性。设置属性标记样式跨度的开始。

##### 4.10.5.2 颜色

可以使用 SetColor 方法设置文本颜色。颜色可以是预定义的 Colors 常量，也可以是自定义 RGB 值。







##### 4.10.5.3 粗体和样式

CSBuilder 提供了多种样式选项。最常用的包括：

- **Bold** - 粗体
- **Italic** - 斜体
- **Underline** - 下划线
- **Strikethrough** - 删除线





##### 4.10.5.4 Pop 和 PopAll 方法

这些方法用于结束当前的样式跨度，以便应用新的样式。

- **Pop** - 结束最后添加的跨度（尚未结束）
- **PopAll** - 结束所有打开的跨度。始终在末尾调用 PopAll 以确保所有跨度都已关闭，这很方便





##### 4.10.5.5 高级用法示例



##### 4.10.5.6 CSBuilder 与 String 的转换



##### 4.10.5.7 常见使用场景

1. **错误和警告消息**：使用红色粗体突出显示重要信息
2. **成功确认**：使用绿色表示操作完成
3. **超链接文本**：创建可点击的文本区域
4. **日志输出**：以不同颜色区分信息类型
5. **UI 标签**：在标签中混合应用不同的样式
6. **Toast 消息**：带有彩色文本的 Toast 消息
7. **活动标题**：带有样式的动态标题

CSBuilder 是 B4A/B4i 开发中处理带样式动态文本的强大工具。掌握其用法可以显著提升应用的用户界面质量和信息展示效果.


[TextFlow 类](https://www.b4x.com/android/forum/threads/class-textflow-similar-to-b4a-b4i-richstring.61237/) 使用 JavaObject 创建 TextFlow 节点。使用 TextFlow，您可以显示具有不同颜色，字体和其他属性的富文本。

用法：

- 将 TextFlow 类模块添加到您的项目（工具 - 添加现有模块）。

- 创建 TextFlow 对象。

- 调用 AddText 添加文本部分并设置其属性。

- 最终您应该调用 CreateTextFlow 来创建将添加到布局的节点。

请注意，设置的属性返回允许链接调用的类实例。

示例代码：

```b4x
Dim tf As TextFlow tf.Initialize tf.AddText("1 2 3").SetColor(fx.Colors.Red).SetUnderline(True) tf.AddText(" 4 5 6 ").SetColor(fx.Colors.Green).SetFont(fx.CreateFont("", 17, True, True)) tf.AddText("7 8 9").SetColor(fx.Colors.Blue).SetStrikethrough(True).SetFont(fx.DefaultFont(20)) Dim pane As Pane = tf.CreateTextFlow MainForm.RootPane.AddNode(pane, 10, 10, 200, 100)
```

#### 4.10.7 B4R

B4R 不支持其他 Basic 语言中的字符串操作。

此类操作可以通过 rRandomAccesFile 库中的 ByteConverter 对象完成。

B4R 字符串与其他 B4X 工具中的字符串不同。造成这些差异的原因是：

• 内存非常有限。

• 缺少 Unicode 编码器。

B4R 中的 String 对象与 C 语言 char\* 字符串相同。它是一个字节数组，末尾有一个额外的零字节。

最后一个零字节的要求使得无法在不将内存复制到新地址的情况下创建子字符串。

**因此，字节数组比字符串更可取。**

各种与字符串相关的方法都适用于字节数组。

将字符串转换为字节数组非常简单，不涉及任何内存复制。编译器会在需要时自动执行此操作：

```b4x
Private b() As Byte = "abc" '相当于 Private b() As Byte = "abc".GetBytes
```

仅支持两个功能：

这些功能包括：

**GetBytes(Charset)** 将字符串内容作为字节数组返回。

请注意，数组和字符串共享相同的内存

**Length** 返回字符串的长度，字符数。

**字符串方法** 标准字符串方法在 ByteConverter 类型（rRandomAccessFile 库）中可用。 它们与其他 B4X 工具中的字符串方法类似：

```b4x
Private Sub AppStart    Serial1.Initialize(115200)    Log("AppStart")       Dim bc As ByteConverter    Log("索引: ", bc.IndexOf("0123456", "3")) '索引: 3    Dim b() As Byte = " abc,def,ghijkl "    Log("子字符串: ", bc.SubString(b, 3)) '子字符串: c,def,ghijkl    Log("修剪: ", bc.Trim(b)) '修剪: abc,def,ghijkl    For Each s() As Byte In bc.Split(b, ",")      Log("分裂: ", s)      '分裂: abc      '分裂: def      '分裂: ghijkl    Next    Dim c As String = JoinStrings(Array As String("毫秒数: ", Millis, CRLF, "微机数量: ", Micros))    Log("c = ", c)    Dim b() As Byte = bc.SubString2(c, 0, 5)    b(0) = Asc("X")    Log("b = ", b)    Log("c = ", c) '第一个字符将是 X End Sub
```

请注意，字符串和字节数组都可以使用，因为编译器会自动将字符串转换为字节数组。

除 JoinStrings 外，上述方法均不会复制原始字符串/字节。

这意味着修改返回的数组（如最后三行所示）也会修改原始数组。

这也会发生在共享相同内存块的字符串文字上：

```b4x
Private Sub AppStart
 Serial1.Initialize(115200)
 Log("AppStart")
 Dim bc As ByteConverter
 Dim b() As Byte = bc.Trim("abcdef ")
 b(0) = Asc("M") '此行将改变文字字符串的值
 Dim s as String = "abcdef "
 Log(s) 'Mbcdef End Sub
```

rRandomAccessFile 库中的 ByteConverter 对象中的字符串操作：

**EndsWith(Source As Byte(), Suffix As Byte())** 如果字符串以给定的后缀子字符串结尾，则返回 True。

**IndexOf(Source As Byte(), SearchFor As Byte())** 返回字符串中第一次出现的 SearchFor 的索引。

**IndexOf2(Source As Byte(), SearchFor As Byte(), Index As UInt)** 返回字符串中 SearchFor 第一次出现的索引。从给定的索引开始搜索。

**LastIndexOf(Source As Byte(), SearchFor As Byte())** 返回源字符串中 SearchFor 第一次出现的索引。

从字符串末尾开始搜索。

**LastIndexOf2(Source As Byte(), SearchFor As Byte(), Index As UInt)** 返回源字符串中 SearchFor 第一次出现的索引。

从给定的索引开始搜索并前进到开头。

**StartsWith(Source As Byte(), Prefix As Byte())** 如果此字符串以给定的前缀开头，则返回 True。

**Substring(Source As Byte(), BeginIndex As UInt)** 返回一个新字符串，它是原始字符串的子字符串。

新字符串将包含 BeginIndex 处的字符并延伸到字符串的末尾。

**Substring2(Source As Byte(), BeginIndex As UInt, EndIndex As UInt)** 返回一个新字符串，它是原始字符串的子字符串。新字符串将包含 BeginIndex 处的字符并延伸到 EndIndex 处的字符，但不包括最后一个字符。

**Trim(Source As Byte())** 返回原始字符串的副本，不包含任何前导或尾随空格。

### 4.11 数字格式

#### 4.11.1 B4A, B4i, B4J

数字格式化，将数字显示为不同格式的字符串，有两个关键字：

**NumberFormat**(Number As Double, MinimumIntegers As Int, MaximumFractions As Int) NumberFormat(12345.6789, 0, 2) = 12,345.68 NumberFormat(1, 3 ,0) = 001 NumberFormat(Value, 3 ,0) 可以使用变量。 NumberFormat(Value + 10, 3 ,0) 可以使用算术运算。 NumberFormat((lblscore.Text + 10), 0, 0) 如果一个变量是字符串，则添加括号。

```b4x
NumberFormat2(Number As Double, MinimumIntegers As Int, MaximumFractions As Int, MinimumFractions As Int, GroupingUsed As Boolean) NumberFormat2(12345.67, 0, 3, 3, True)  =  12,345.670 NumberFormat2(12345.67, 0, 3, 3, False)  =  12345.670
```

#### 4.11.2 B4X 数字格式化程序

[B4XFormatter](https://www.b4x.com/android/forum/threads/b4x-b4xformatter-advanced-number-formatter.102055/) 是 NumberFormat / NumberFormat2 关键字的替代方案。它在 B4X 中作为 b4xlib 实现，并且是跨平台的。

库中有两种类型：

B4XFormatter - 主类。

B4XFormatData - 具有各种可配置字段的类型。

格式化程序包含格式数据对象列表。新的格式化程序以单一格式数据作为默认格式开始。

#### 4.11.3 B4R

**数字格式化，**将数字显示为具有不同格式的字符串：

**NumberFormat**(Number As Double, MinimumIntegers As Int, MaximumFractions As Int) NumberFormat(12345.6789, 0, 2) = 12,345.68 NumberFormat(1, 3 ,0) = 001 NumberFormat(Value, 3 ,0) 可以使用变量。 NumberFormat(Value + 10, 3 ,0) 可以使用算术运算。 NumberFormat((lblscore.Text + 10), 0, 0) 如果一个变量是字符串，则添加括号。

### 4.12 计时器

计时器Timer对象以指定的间隔生成 Tick 事件。使用计时器是长循环的一个很好的替代方案，因为它允许 UI 线程处理其他事件和消息。

请注意，当 UI 线程忙于运行其他代码时，计时器事件不会触发。

当活动暂停时，或者当阻塞对话框（如 Msgbox）可见时，计时器事件不会触发。

在 B4A 中，在活动暂停时禁用计时器，然后在活动恢复时启用它也很重要。这将节省 CPU 和电池。

计时器具有：

- 三个参数。
  - **Initialize** 使用两个参数初始化计时器，即 EventName 和间隔。Timer1.Initialize(EventName As String, Interval As Long)
- 例如：Timer1.Initialize("Timer1", 1000)
  - **Interval** 设置计时器间隔（以毫秒为单位）。

```b4x
Timer1.Interval = Interval
```

- 例如：Timer1.Interval = 1000, 1 秒
  - **Enabled** 启用或禁用计时器。默认情况下为 False。
- 例如：Timer1.Enabled = True
- 一个事件
  - **Tick** 每个时间间隔都会调用 Tick 例程。
- 例如：Sub Timer1\_Tick

**必须在 Process\_Global 例程中声明计时器。**

```b4x
Sub Process_Globals
 Public Timer1 As Timer
```

**但是必须在使用定时器滴答事件例程的模块中的下列例程之一中对其进行初始化。**

**B4A:** Activity\_Create 常规

```b4x
Sub Activity_Create(FirstTime As Boolean)
 If FirstTime = True Then
  Timer1.Initialize("Timer1", 1000)
 End If
```

**B4i:** Application\_Start 常规

```b4x
Private Sub Application_Start (Nav As NavigationController)
 Timer1.Initialize("Timer1", 1000)
```

**B4J:** AppStart 常规

```b4x
Sub AppStart (Form1 As Form, Args() As String)
 Timer1.Initialize("Timer1_Tick", 1000)
```

**B4R:** AppStart 常规

```b4x
Private Sub AppStart
 Timer1.Initialize("Timer1", 1000)
```

以及 Timer Tick 事件例程。

操作系统每秒（1000 毫秒）都会调用此例程。

```b4x
Private Sub Timer1_Tick
 '做点什么
End Sub
```

### 4.13 文件B4A, B4i, B4J

许多应用程序需要访问持久存储。最常见的两种存储类型是文件和数据库。

Android 和 iOS 有自己的文件系统。B4A 和 B4i 程序都无法访问 Windows 系统中的文件。

要将文件添加到您的项目中，您必须在 IDE 中的“文件”选项卡中添加这些文件。这些文件将添加到项目“文件”文件夹中。

#### 4.13.1 文件对象

预定义对象File具有许多用于处理文件的函数。

##### 4.13.1.1 文件位置

有几个重要的位置可以读取或写入文件。

```b4x
File.DirAssets
```

assets 文件夹包含使用 IDE 中的文件管理器添加的文件。

它是项目文件夹中的 Files 文件夹。

**这些文件是只读的！**

您无法在此文件夹中创建新文件（实际上位于 apk 文件中）。

如果 Dir.Assets 文件夹中有数据库文件，则需要将其复制到另一个文件夹才能使用它。

###### 4.13.1.1.1 B4X

为了保存由应用程序生成且仅由应用程序使用的数据，您可以使用 xui（jxui 或 ixui）库获取默认文件夹。

```b4x
xui.DefaultFolder
```

此文件夹与以下文件夹相同：

- B4A - 与 File.DirInternal 相同。
- B4i - 与 File.DirDocuments 相同。
- B4J - 与 File.DirData 相同。 您必须先调用一次 SetDataFolder，然后才能使用此文件夹。 **xui.****SetDataFolder**(AppName As String)

###### 4.13.1.1.2 仅限 B4A

**File.DirInternal / File.DirInternalCache** 这两个文件夹存储在设备的主内存中，仅供您的应用程序使用。其他应用程序无法访问这些文件。

如果需要更多空间，操作系统可能会删除缓存文件夹。

**File.DirRootExternal** **仅在真正需要时才使用此文件夹。** 存储卡根文件夹。大多数情况下，这是内部存储卡，而不是外部 SD 卡。 **File.DirDefaultExternal** SD 卡中应用程序的默认文件夹。

该文件夹为：\<存储卡\>/Android/data/\<包\>/files/

如果需要，将创建该文件夹。

请注意，调用上述两个属性中的任何一个都会为您的应用程序添加 EXTERNAL\_STORAGE 权限。 提示：您可以使用 **File.ExternalReadable** 和 **File.ExternalWritable** 检查是否存在存储卡以及是否可用。

**外部存储。**

您应该使用 RuntimePermissions 库来获取最佳文件夹：

```b4x
MyFolder = RuntimePermissions.GetSafeDirDefaultExternal(SubFolder As String)
```

返回应用程序在辅助存储设备上的默认文件夹的路径。

如果没有可用的辅助存储，则将返回 File.DirInternal 的路径。

它是 File.DirDefaultExternal 的更好替代方案。

在 Android 4.4+ 上，无需任何权限即可访问此文件夹。

SubFolder - 将为您的应用程序创建的子文件夹。如果不需要，请传递一个空字符串。

在 Android 中，访问外部存储设备中的文件变得很麻烦。

Erel 编写了一个类 ExternalStorage - 访问 SD 卡和 USB 棒以“简化”访问。

摘自 Erel 的线程：

在我们开始之前：

1. 外部存储是指真正的 SD 卡或连接的大容量存储 USB 设备。

2. 它与 File.DirRootExternal / DirDefaultExternal 无关，后者实际上指向内部存储。

3. 它与运行时权限无关。

4. 您可以使用 RuntimePermissions.GetAllSafeDirsExternal 直接访问 SD 卡上的特定文件夹。

5. 此类的最低版本为 Android 5。它可能适用于 Android 4.4（如果您想尝试，请更改 minSdkVersion）。

从 Android 4.4 开始，不再可能直接访问外部存储。

访问这些存储的唯一方法是通过存储访问框架 (SAF)，这是一个相当复杂且文档不足的框架。

ExternalStorage 类使使用 SAF 变得更加简单。

用法：

1. 调用 ExternalStorage.SelectDir。这将打开一个对话框，允许用户选择根文件夹。一旦选择，根文件夹的 uri 就会被存储，以后可以使用，而无需用户再次选择文件夹。即使在设备启动后也是如此。

2. 等待 ExternalFolderAvailable 事件。

现在您可以访问 Storage.Root 下的文件，包括子文件夹内的文件。

3. 文件表示为名为 ExternalFile 的自定义类型。

4. 支持以下操作：ListFiles，Delete，CreateNewFile，FindFile，OpenInputStream 和 OpenOutputStream。

参见附件示例。

依赖于：ContentResolver 和 JavaObject 库。

添加：

```b4x
#AdditionalJar: com.android.support:support-core-utils
```

###### 4.13.1.1.3 仅限 B4i

```b4x
File.DirDocuments
```

文档文件夹仅用于存储用户生成的内容。可以通过 iTunes 共享此文件夹。

此文件夹由 iTunes 自动备份。

```b4x
File.DirLibrary
```

任何非用户生成的持久文件的位置。此文件夹由 iTunes 自动备份。

您可以创建一个名为 Caches 的子文件夹。该文件夹下的文件将不会被备份。

```b4x
File.DirTemp
```

临时文件夹。此文件夹中的文件不会由 iTunes 备份，可能会不时被删除。

**B4i 访问外部资源或共享到外部应用程序的方法。**

论坛中的这个主题显示了一些共享文件的方法：

[访问外部资源或共享到外部应用程序的方法列表。](https://www.b4x.com/android/forum/threads/list-of-methods-to-access-external-resources-or-share-to-external-apps.99368/)

###### 4.13.1.1.4 仅限 B4J

```b4x
File.DirApp
```

返回应用程序文件夹。

```b4x
File.DirData
```

返回适合写入文件的文件夹路径。

在 Windows 上，Program Files 下的文件夹是只读的。因此 File.DirApp 也将是只读的。

此方法返回与非 Windows 计算机上的 File.DirApp 相同的路径。

在 Windows 上，它返回用户数据文件夹的路径。例如：

C:\\Users\\\[用户名\]\\AppData\\Roaming\\\[AppName\]

```b4x
File.DirTemp
```

返回临时文件夹。

##### 4.13.1.2 文件存在？ B4A, B4i, B4J

要检查文件是否已存在，请使用：

```b4x
File.Exists ( Dir As String, FileName As String)
```

如果文件存在则返回 True，如果不存在则返回 False。

**注意：File.Exists 不适用于 File.DirAssets !!!**

##### 4.13.1.3 常用方法 B4A, B4i, B4J

File 对象包含多种写入文件和读取文件的方法。

要写入文件或读取文件，必须打开文件。

```b4x
File.OpenOutput (Dir As String, FileName As String, Append As Boolean)
```

- 打开给定文件进行输出，Append 参数指示是否将文本添加到现有文件的末尾。如果文件不存在，则会创建该文件。

```b4x
File.OpenInput (Dir As String, FileName As String)
```

- 打开文件进行读取。

```b4x
File.WriteString (Dir As String, FileName As String, Text As String)
```

- 将给定文本写入新文件。

```b4x
File.ReadString (Dir As String, FileName As String) As String
```

- 读取文件并将其内容作为字符串返回。

```b4x
File.WriteList (Dir As String, FileName As String, List As List)
```

- 将列表中存储的所有值写入文件。如果需要，所有值都会转换为字符串类型。每个值都将存储在单独的行中。

请注意，如果值包含换行符，它将保存在多行中，当您读取它时，它将被读取为多个项目。

```b4x
File.ReadList (Dir As String, FileName As String) As List
```

- 读取文件并将每行存储为列表中的项目。

```b4x
File.WriteMap (Dir As String, FileName As String, Map As Map)
```

- 获取包含键和值元素对的映射对象并将其存储在文本文件中。文件格式称为 Java 属性文件：[.properties - 维基百科，自由百科全书](http://en.wikipedia.org/wiki/.properties)

除非文件需要手动编辑，否则文件格式不太重要。这种格式使手动编辑变得容易。

File.WriteMap 的一个常见用途是将“设置”映射保存到文件中。

```b4x
File.ReadMap (Dir As String, FileName As String) As Map
```

- 读取属性文件并将其键/值对作为 Map 对象返回。请注意，返回的条目顺序可能与原始顺序不同。

```b4x
File.WriteBytes (Dir As String, FileName As String, Data As Byte())
```

- 将给定的文本写入新文件。

```b4x
File.ReadBytes (Dir As String, FileName As String)
```

- 从给定的文件中读取数据。

返回：Byte()

```b4x
File.Copy (DirSource As String, FileSource As String, DirTarget As String, FileTarget As String)
```

- 将源文件从源目录复制到目标目录中的目标文件。

请注意，无法将文件复制到 Assets 文件夹。

```b4x
File.Copy2 (In As InputStream, Out As OutputStream)
```

- 将输入流中的所有可用数据复制到输出流。

输入流在结束时自动关闭。

```b4x
File.Delete (Dir As String, FileName As String)
```

- 从给定目录中删除给定文件。

```b4x
File.ListFiles (Dir As String) As List
```

- 列出指定目录中的文件和子目录。

示例：

```b4x
Private List1 As List
List1 = File.ListFiles(File.DirInternal)
```

List1 可以在 Sub Globals 中声明

```b4x
File.Size (Dir As String, FileName As String)
```

- 返回指定文件的大小（以字节为单位）。

此方法不支持资源文件夹中的文件。

```b4x
File.MakeDir (Parent As String, Dir)
```

- 创建给定文件夹（根据需要创建所有文件夹）。

示例：

```b4x
File.MakeDir(File.DirInternal, "music/90")
```

#### 4.13.2 文件名

B4X 文件名允许使用以下字符：

**a** 到 **z**, **A** 到 **Z**, **0** 到 **9**, 点 **.** 下划线 \_ 以及后面的字符 **+ - % &**

不允许使用空格和后面的字符 **\*** **?**。

示例：MyFile.txt

请注意，B4X 文件名区分大小写！

**MyFile.txt** 与 **myfile.txt** 不同

#### 4.13.3 子文件夹

您可以在 B4X 中定义子文件夹。

```b4x
File.MakeDir(File.DirInternal, "Pictures")
```

要访问子文件夹，您应该将子文件夹名称添加到文件夹名称中，中间用“/”隔开。

```b4x
ImageView1.Bitmap = LoadBitmap(File.DirInternal & "/Pictures", "test1.png")
```

或者在文件名前添加子文件夹名称，中间用“/”隔开。

```b4x
ImageView1.Bitmap = LoadBitmap(File.DirInternal, "Pictures/test1.png")
```

两种方法都可行。

#### 4.13.4 B4A, B4J TextWriter

对于文本文件，还有另外两个有用的函数：**TextWriter** 和 TextReader：

```b4x
TextWriter.Initialize (OutputStream As OutputStream)
```

- 将 TextWriter 对象初始化为输出流。

示例：

```b4x
Private Writer As TextWriter
Writer.Initialize(File.OpenOutput(File.DirInternal, "Test.txt", False))
```

Writer 可以在 Sub Globals 中声明。

```b4x
TextWriter.Initialize2 (OutputStream As OutputStream , Encoding As String)
```

- 将 TextWriter 对象初始化为输出流。

- Encoding 表示文本编码的 CodePage（也称为 CharacterSet）（请参阅下一章）。

示例：

```b4x
Private Writer As TextWriter
Writer.Initialize2(File.OpenOutput(File.DirInternal,"Test.txt" ,False)," ISO-8859-1")
```

Writer 可以在 Sub Globals 中声明。

参见：文本编码

```b4x
TextWriter.Write (Text As String)
```

- 将给定的文本写入流。

```b4x
TextWriter.WriteLine (Text As String)
```

- 将给定的文本写入流，后跟换行符 LF Chr(10)。

```b4x
TextWriter.WriteList (List As List)
```

- 将列表中的每个项目作为一行写入。

请注意，包含 CRLF 的值将保存为两行（使用 ReadList 读取时将返回两个项目）。

所有值都将转换为字符串。

```b4x
TextWriter.Close
```

- 关闭流。

示例：

```b4x
Private Writer As TextWriter
Writer.Initialize(File.OpenOutput(File.DirInternal, "Text.txt", False))
Writer.WriteLine("This is the first line")
Writer.WriteLine("This is the second line")
Writer.Close
```

#### 4.13.5 B4A, B4J TextReader

对于文本文件，还有另外两个有用的函数：TextWriter 和 **TextReader**：

```b4x
TextReader.Initialize (InputStream As InputStream)
```

- 将 TextReader 初始化为输入流。

示例：

```b4x
Private Reader  TextReader
Reader.Initialize(File.OpenInput(File.DirInternal, "Test.txt"))
```

Reader 可以在 Sub Globals 中声明。

```b4x
TextReader.Initialize2 (InputStream As InputStream, Encoding As String)
```

- 将 TextReader 初始化为输入流。

- Encoding 表示 CodePage（也称为 CharacterSet），即文本编码。

示例：

```b4x
Private Reader  TextReader
Reader.Initialize2(File.OpenInput(File.DirInternal, "Test.txt", "ISO-8859-1")
```

Reader 可以在 Sub Globals 中声明。

参见：文本编码

```b4x
TextReader.ReadAll As String
```

- 读取所有剩余文本并关闭流。

示例：

```b4x
txt = Reader.ReadAll

TextReader.ReadLine As String
```

- 从流中读取下一行。

不返回换行符。

如果没有更多字符可读取，则返回 Null。

示例：

```b4x
Private Reader As TextReader
Reader.Initialize(File.OpenInput(File.DirInternal, "Text.txt"))
Private line As String
line = Reader.ReadLine
Do While line <> Null
 Log(line)
 line = Reader.ReadLine
Loop
Reader.Close

TextReader.ReadList As List
```

- 读取剩余文本并返回一个由行填充的 List 对象。

完成后关闭流。

示例：

```b4x
List1 = Reader.ReadList
```

#### 4.13.6 文本编码

文本编码或字符编码由将给定库中的每个字符与其他字符配对的代码组成。其他术语，如字符集 (charset)，有时还有字符映射或代码页，几乎可以互换使用（来源 Wikipedia）。

Android 中的默认字符集是 Unicode UTF-8。

在 Windows 中，最常见的字符集是 ASCII 和 ANSI。

- ASCII 包含 128 个字符的定义，其中 33 个是非打印控制字符（现在大部分已过时），会影响文本和空格的处理方式。
- ANSI，Windows-1252 或 CP-1252 是拉丁字母的字符编码，在 Microsoft Windows 的旧版组件中默认使用英语和其他一些西方语言，具有 256 个定义（一个字节）。前 128 个字符与 ASCII 编码中的相同。

在西方国家，Windows 程序生成的许多文件都使用 ANSI 字符集进行编码。例如：默认情况下，Excel csv 文件，记事本文件。

但是使用记事本，文件可以使用 *UTF-8* 编码保存。

B4X 可以使用以下字符集：

- UTF-8 默认字符集
- UTF -16
- UTF - 16 BE
- UTF – LE
- US-ASCII ASCII 字符集
- ISO-8859-1 几乎相当于 ANSI 字符集
- Windows-1251 西里尔字符
- Windows-1252 拉丁字母

要读取使用 ANSI 编码的 Windows 文件，您应该使用 *Windows-1252* 字符集。

如果您需要编写用于 Windows 的文件，您也应该使用 *Windows-1252* 字符集。

Windows 和 B4X 之间的另一个区别是行尾字符：

- B4X，仅在行尾添加 LF（换行符）字符 Chr(10)。
- Windows，在行尾添加两个字符 CR（Carriage Return Chr(13)）和 LF Chr(10)。如果您需要为 Windows 编写文件，则必须自行添加 CR。

行尾符号为：

- B4X CRLF Chr(10)
- Basic4PPC CRLF Chr(13) & Chr(10)

要读取或写入具有不同编码的文件，您必须使用带有 Initialize2 方法的 TextReader 或 TextWriter 对象。即使读取 csv 文件也是如此。

读取 Excel csv 文件的提示：

您可以：

- 在桌面上，在 *NotePad* 或 *Notepad++* 等文本编辑器中加载 csv 文件
- 使用 *UTF-8* 编码保存文件 使用 *Notepad++* 使用 UTF-8 无 BOM 编码，看下文。

或者

- 使用 TextReader.Initialize2 和“Windows-1252”编码读取整个文件。
- 使用 TextWriter.Initialize 以标准 Android 编码将其保存回来。
- 使用 StringUtils 库中的 LoadCSV 或 LoadCSV2 读取文件。

```b4x
Private txt As String
Private tr As TextReader
tr.Initialize2(File.OpenInput(File.DirAssets, "TestCSV1_W.csv"), "Windows-1252")
txt = tr.ReadAll
tr.Close

Private tw As TextWriter
tw.Initialize(File.OpenOutput(File.DirInternal, "TestCSV1_W.csv", False))
tw.Write(txt)
tw.Close

lstTest = StrUtil.LoadCSV2(File.DirInternal, "TestCSV1_W.csv", ";", lstHead)
```

使用 NotePad 保存文件时，会添加三个额外字节。

这些字节称为 BOM 字符 (Byte Order Mark)（字节顺序标记）。

在 *UTF-8* 中，它们由以下字节序列表示：0xEF，0xBB，0xBF。

将文本解释为 *Windows-1252* 的文本编辑器或 Web 浏览器将显示字符 ï»¿。

为避免这种情况，您可以使用 *Notepad++* 代替 *NotePad*，并使用不带 BOM 的 *UTF-8* 编码。

![文本编码](images/fig-031.png)

将文本从 *Windows-1252* 更改为 *UTF-8* 的另一种可能性是使用以下代码。

```b4x
Private var, result As String
var = "Gestió"
Private arrByte() As Byte
arrByte = var.GetBytes("Windows-1252")
result = BytesToString(arrByte, 0, arrByte.Length, "UTF8")
```

### 4.14 列表 仅限 B4A，B4i 和 B4J

列表类似于动态数组。

列表List 必须先初始化，然后才能使用。

Initialize 初始化一个空列表。 Private List1 As List List1.Initialize List1.AddAll(Array As Int(1, 2, 3, 4, 5))

Initialize2（一些数组） 用给定的值初始化一个列表。 此方法应用于将数组转换为列表。 请注意，如果您将列表传递给此方法，则两个对象将共享同一个列表，如果您传递数组，则列表将具有固定大小。

这意味着您以后不能添加或删除元素。

示例 1： Private List1 As List List1.Initialize2(Array As Int(1, 2, 3, 4, 5)) 示例 2： Private List1 As List Private SomeArray(10) As String ' Fill the array List1.Initialize2(SomeArray)

您可以从列表中添加和删除元素，它会相应地更改其大小。

无论是：

Add (item As Object) 在列表末尾添加一个值。 List1.Add(Value)

AddAll (Array As String("value1", "value2")) 将数组的所有元素添加到列表的末尾。 List1.AddAll(List2) List1.AddAll(Array As Int(1, 2, 3, 4, 5))

AddAllAt (Index As Int, List As List) 从给定位置开始将数组的所有元素插入列表中。 List1.AddAll(12, List2) List1.AddAllAt(12, Array As Int(1, 2, 3, 4, 5))

InsertAt (Index As Int, Item As Object) 在指定索引中插入指定元素。

结果，所有索引大于或等于指定索引的项目都会被移动。 List1.InsertAt(12, Value)

RemoveAt (Index As Int) 从列表中删除给定位置的指定元素。 List1.RemoveAt(12)

列表可以包含任何类型的对象。 然而，如果一个列表被声明为一个进程全局对象，它就不能保存活动对象（如视图）。

B4X 自动将常规数组转换为列表。 因此，当需要一个 List 参数时，您可以改为传递一个数组。

获取列表的大小：

```b4x
List1.Size
```

使用 Get 方法从列表中获取元素（列表索引基于 0）：

要获取第一项，请使用 Get(0)。

要获取最后一项，请使用 Get(List1.Size - 1)。

Get(Index As Int) number = List1.Get(i) 您可以使用 For 循环遍历所有值： For i = 0 To List1.Size - 1 Private number As Int number = List1.Get(i) ... Next

列表可以通过以下文件保存和加载：

```b4x
File.WriteList(Dir As String, FileName As String, List As List) File.WriteList(File.DirRootExternal, "Test.txt", List1)
File.ReadList (Dir As String, FileName As String) List1 = File.ReadList(File.DirRootExternal, "Test.txt")
```

可以通过以下方式更改单个项目：

```b4x
List1. Set(Index As Int, Item As Object) List1.Set(12, Value)
```

可以使用以下方式对列表进行排序（元素必须全部为数字或字符串）：

```b4x
Sort(Ascending As Boolean) List1.Sort(True)  sort ascending List1.Sort(False)  sort descending
SortCaseInsensitive(Ascending As Boolean)
```

清除列表：

```b4x
List1.Clear
```

#### 4.14.1 非动态列表

下面的代码将无法运行，会出现一个错误：

```b4x
List1 = Array As String("Val1", "Val2", "Val3")
List1.Add("Val4")
```

此代码也不会起作用：

```b4x
List1.Initialize2(Array As String("Val1", "Val2", "Val3"))
List1.Add("Val4")
```

因为上面的初始化会生成非动态列表，这些列表无法更改。

请注意，如果您想复制列表，下面的代码也将不起作用：

```b4x
Private List1 As List
List1.Initialize
List1.AddAll(Array As String("Val1", "Val2", "Val3"))
Private List2 As List
List2 = List1
Log(List1.Size)
Log(List2.Size)
List1.Add("Val4")
Log(List1.Size)
Log(List2.Size)
```

![非动态列表](images/fig-032.png)

日志显示：

您会发现，当您修改 List1 中的某些内容时，List2 中的内容也会被修改。

这是设计使然，列表是通过引用传递的。

要获得 List 的独立副本，您需要将：

```b4x
List2 = List1
```

替换为

```b4x
List2.Initialize
List2.AddAll(List1)
```

就像下面的代码：

```b4x
Private List1 As List
List1.Initialize
List1.AddAll(Array As String("Val1", "Val2", "Val3"))
Private List2 As List
List2.Initialize
List2.AddAll(List1)
Log(List1.Size)
Log(List2.Size)
List1.Add("Val4")
Log(List1.Size)
Log(List2.Size)
```

![非动态列表](images/fig-033.png)

日志显示： 您会看到 List2 的大小没有改变。

### 4.15 地图 仅限 B4A，B4i 和 B4J

地图Map 是一个包含键和值对的集合。

钥匙是独一无二的。 这意味着如果您添加一个键/值对（条目）并且该集合已经包含具有相同键的条目，则先前的条目将从映射中删除。

键应该是字符串或数字。 该值可以是任何类型的对象。

与列表类似，地图可以保存任何对象，但是如果它是流程全局变量，则它不能保存活动对象（如视图）。

地图对于存储应用程序设置非常有用。

本例中使用了地图：

DBUtils 模块 用于数据库条目，键是列名，值是列值。

Map 必须先初始化，然后才能使用。

Initialize 初始化一个空地图。 Private Map1 As Map Map1.Initialize

添加一个新条目：

```b4x
Put(Key As Object, Value As Object) Map1.Put("Language", "English")
```

获取条目：

```b4x
Get(Key As Object) Language = Map1.Get("Language")
```

获取给定索引处的键或值（仅 B4A 和 B4J）：

返回给定索引处元素的值。

GetKeyAt 和 GetValueAt 应该用于遍历所有元素。

这些方法针对按升序迭代项目进行了优化。

```b4x
GetKeyAt(Index As Int) Key = Map1.GetKeyAt(12)
```

获取给定索引处的值（仅 B4A 和 B4J）：

```b4x
GetValueAt(Index As Int) Value = Map1.GetValueAt(12)
```

检查 Map 是否包含条目，测试是否存在具有给定键的条目：

```b4x
ContainsKey(Key As Object): If Map1.ContainsKey("Language") Then  Msgbox("There is already an entry with this key !", "ATTENTION")  Return End If
```

删除一个条目：

```b4x
Remove(Key As Object) Map1.Remove("Language")
```

清除，清除地图中的所有元素：

```b4x
Clear Map1.Clear
```

地图可以保存和加载：

```b4x
File.WriteMap(Dir As String, FileName As String, Map As Map) File.WriteMap(File.DirInternal, "settings.txt", mapSettings)
```

ReadMap(Dir As String, FileName As String) 读取文件并将每一行解析为键值对（字符串）。

请注意，地图中项目的顺序可能与文件中的顺序不同。 mapSettings = File.ReadMap(File.DirInternal, "settings.txt")

File.ReadMap2(Dir As String, FileName As String, Map As Map) 类似于 ReadMap。 ReadMap2 将项目添加到给定的 Map。

通过使用带有填充地图的 ReadMap2，您可以根据需要强制项目排序。 mapSettings = File.ReadMap2(File.DirInternal, "settings1.txt", mapSettings)

### 4.16 类模块

在 B4X 中，您可以使用三种类型的类模块：

- Standard Class modules 标准类
- B4XPages B4XPages
- CustomView Class Modules 专用于自定义视图的

在本章中，我们将仅看到标准类模块。

B4XPages 在 [B4XPages 跨平台项目](https://www.b4x.com/android/forum/threads/b4x-documentation-booklets.88985/)手册中进行了说明。

CustomView 类模块在 [B4X CustomViews](https://www.b4x.com/android/forum/threads/b4x-documentation-booklets.88985/) 手册中进行了说明。

#### 4.16.1 入门

来自 [Wikipedia](http://en.wikipedia.org/wiki/Classes_%28computer_science%29) 的类别定义：

在面向对象编程中，类是一种用于创建自身实例的构造 - 称为类实例，类对象，实例对象或简称为对象。类定义组成成员，使其实例具有状态和行为。数据字段成员（成员变量或实例变量）使类实例能够保持状态。其他类型的成员，尤其是方法，使类实例能够具有行为。类定义其实例的类型。

类通常表示名词，例如人，地点或事物，或名词化的东西。例如，“香蕉”类将表示香蕉的一般属性和功能。单个特定的香蕉将是“香蕉”类的一个实例，即“香蕉”类型的对象。

我们先从一个例子开始，源代码：/Person 文件夹中的 *SourceCode\\Person*。

在 Person 模块中

```b4x
'人员模块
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

主模块。

```b4x
Sub Activity_Create(FirstTime As Boolean)
 Private p As Person
 p.Initialize("John", "Doe", DateTime.DateParse("05/12/1970"))
 Log(p.GetCurrentAge)
End Sub
```

我将首先解释类，代码模块和类型之间的区别。

与类型类似，类是模板。从此模板，您可以实例化任意数量的对象。

类型字段类似于类全局变量。但是，与仅定义数据结构的类型不同，类还定义行为。行为在类的子类中定义。

与作为对象模板的类不同，代码模块是子类的集合。代码模块和类之间的另一个重要区别是，代码模块始终在调用子类的上下文中运行。代码模块不保存对任何上下文的引用。因此，无法处理事件或将 CallSub 与代码模块一起使用。

类存储对调用 Initialize 子类的模块上下文的引用。这意味着类对象与初始化它们的模块共享相同的生命周期。

##### 4.16.1.1 添加类模块

通过选择“项目”\>“添加新模块”\>“类模块”或“添加现有模块”，可以添加新的或现有的类模块。

与其他模块一样，类保存为带有 *bas* 扩展名的文件。

![添加类模块](images/fig-034.png)

![添加类模块](images/fig-035.png)

![添加类模块](images/fig-036.png)

有两种类模块类型：![添加类模块](images/fig-037.png)

Standard Class

CustomView

```b4x
CustomView (XUI)
```

仅当选择 XUI 库时才会显示 CustomView (XUI)！ ![添加类模块](images/fig-038.png)

如果您使用 B4XPages 模板，您可以选择 B4XPage 来创建 B4XPage 类。

![添加类模块](images/fig-039.png)

##### 4.16.1.2 多态性

多态性(Polymorphism)允许您以相同的方式处理遵循相同接口的不同类型的对象。

B4X 多态性类似于 Duck 类型[Duck typing](http://en.wikipedia.org/wiki/Duck_typing)概念。

作为示例，我们将创建两个名为 Square 和 Circle 的类。

每个类都有一个名为 Draw 的子类，用于将对象绘制到画布上：

Draw 文件夹中的源代码 *Draw*。

以下代码是 B4A 代码。

```b4x
'类 Square 模块
Sub Class_Globals
 Private mx, my, mWidth As Int
End Sub

'初始化对象。如果需要，您可以向此方法添加参数。
Sub Initialize (Shapes As List, x As Int, y As Int, length As Int)
 mx = x
 my = y
 mLength = length
 Shapes.Add(Me)
End Sub

Sub Draw(c As Canvas)
 Private r As Rect
 r.Initialize(mx, my, mx + mLength, my + mLength)
 c.DrawRect(r, Colors.Red, False, 1dip)
End Sub

'类 Circle 模块
Sub Class_Globals
 Private mx, my, mRadius As Int
End Sub

'初始化对象。如果需要，您可以向此方法添加参数。
Sub Initialize (Shapes As List, x As Int, y As Int, radius As Int)
 mx = x
 my = y
 mRadius = radius
 Shapes.Add(Me)
End Sub

Sub Draw(cvs As Canvas)
 cvs.DrawCircle(mx, my, mRadius, Colors.Blue, False, 1dip)
End Sub
```

在主模块中，我们创建一个包含正方形和圆形的Shapes列表。然后我们遍历列表并绘制所有对象：

```b4x
Sub Process_Globals
 Public Shapes As List
End Sub

Sub Globals
 Private cvs As Canvas
End Sub

Sub Activity_Create(FirstTime As Boolean)
 cvs.Initialize(Activity)
 Private Square1, Square 2 As Square
 Private Circle1 As Circle
 Shapes.Initialize
 Square1.Initialize(Shapes, 110dip, 110dip, 50dip)
 Square2.Initialize(Shapes, 10dip, 10dip, 100dip)
 Circle1.Initialize(Shapes, 50%x, 50%y, 100dip)

 DrawAllShapes
End Sub

Sub DrawAllShapes
 For i = 0 To Shapes.Size - 1
  CallSub2(Shapes.Get(i), "Draw", cvs)
 Next
 Activity.Invalidate
End Sub
```

如您所见，我们不知道列表中每个对象的具体类型。我们只是假设它有一个 Draw 方法，该方法需要一个 Canvas 参数。稍后我们可以轻松添加更多类型的形状。

您可以使用 SubExists 关键字来检查对象是否包含特定子对象。

您还可以使用 Is 关键字来检查对象是否属于特定类型。

##### 4.16.1.3 自引用

Me 关键字返回对当前对象的引用。Me 关键字只能在类模块内部使用。

考虑上面的例子。我们将 Shapes 列表传递给 Initialize 子程序，然后将每个对象从 Initialize 子程序添加到列表中：

```b4x
Sub Initialize (Shapes As List, x As Int, y As Int, radius As Int)
 mx = x
 my = y
 mRadius = radius
 Shapes.Add(Me)
End Sub
```

##### 4.16.1.4 活动对象 仅限 B4A

这一点与 Android 活动特殊生命周期有关。

请务必先阅读[活动和进程生命周期教程](http://www.basic4ppc.com/forum/basic4android-getting-started-tutorials/6487-android-process-activities-life-cycle.html)。

Android UI 元素保存对父活动的引用。由于操作系统被允许终止后台活动以释放内存，因此不能将 UI 元素声明为进程全局变量（这些变量与进程一样长）。此类元素称为 Activity 对象。自定义类也是如此。如果一个或多个类全局变量属于 UI 类型（或任何活动对象类型），则该类将被视为“活动对象”。这意味着不能将此类的实例声明为进程全局变量。

#### 4.16.2 标准类模块

##### 4.16.2.1 结构

标准类的默认模板：

**B4A 和 B4i**

```b4x
Sub Class_Globals

End Sub

'Initializes the object. You can add parameters to this method if needed.
Public Sub Initialize

End Sub
```

**B4J**

```b4x
Sub Class_Globals
 Private fx As JFX
End Sub

'Initializes the object. You can add parameters to this method if needed.
Public Sub Initialize

End Sub
```

仅预定义了两个例程：

Sub **Class\_Globals** - 此子类与 Main Globals 子类类似。这些变量将是类全局变量（有时称为实例变量或实例成员）。

在 B4J 中，默认声明 fx 库。如果不需要，您可以将其删除。 Sub **Initialize** – 必须先初始化类对象，然后才能调用任何其他子程序。通过调用 Initialize 子程序来初始化对象。调用 Initialize 时，可以设置对象的上下文（父对象或服务）。

请注意，您可以修改此子签名并根据需要添加参数。

示例：Person 类模块

源代码位于 Person 文件夹中。

所有三个 B4X 平台（B4A，B4i，B4J）的代码均相同。

```b4x
'Class Person module
Sub Class_Globals
 Private mFirstName, mLastName As String
 Private mBirthDate As Long
End Sub

Sub Initialize (FirstName As String, LastName As String, BirthDate As Long)
 mFirstName = FirstName
 mLastName = LastName
 mBirthDate = BirthDate
End Sub

Public Sub GetName As String
  Return mFirstName & " " & mLastName
End Sub

Public Sub GetCurrentAge As Int
  Return GetAgeAt(DateTime.Now)
End Sub

Public Sub GetAgeAt(Date As Long) As Int
 Dim diff As Long
 diff = Date - mBirthDate
 Return Floor(diff / DateTime.TicksPerDay / 365)
End Sub
```

在上面的代码中，我们创建了一个名为 Person 的类，然后在主模块中实例化该类型的对象：

```b4x
Private p As Person
p.Initialize("John", "Doe", DateTime.DateParse("05/12/1970"))
Log(p.GetCurrentAge)
```

如果对象本身已经初始化，则不需要调用初始化：

```b4x
Private p2 As Person
```

p2 = p '两个变量现在指向同一个 Person 对象。

```b4x
Log(p2.GetCurrentAge)
```

## 5 查找对象方法,属性,事件

### 5.1 B4X 帮助查看器

B4X 帮助工具手册中详细介绍了 B4X 帮助查看器。

您可以选择一个平台、一个库、一个对象并显示主题。

![B4X 帮助查看器](images/fig-040.png)

可以通过以下链接从论坛下载：

[https://www.b4x.com/android/forum/threads/b4x-help-viewer.46969/](https://www.b4x.com/android/forum/threads/b4x-help-viewer.46969/)

### 5.2 悬停在对象上

在代码中，将鼠标悬停在某个对象上就会显示内联帮助，示例中为一个列表。

![悬停在对象上](images/fig-041.png)

![悬停在对象上](images/fig-042.png)

当您将鼠标悬停在“在线搜索”上并点击:

![悬停在对象上](images/fig-043.png)

您可以在论坛中看到此页面，将鼠标悬停在List上.

而结果.

![悬停在对象上](images/fig-044.png)

### 5.3 定义事件例程

在代码中输入 Private Sub 或 Sub 和一个空格：

![定义事件例程](images/fig-045.png)

然后按 Tab，您将获得项目中可能的所有对象的列表，包括所选库的对象。

![定义事件例程](images/fig-046.png)

选择一个对象，示例中的 Activity：

![定义事件例程](images/fig-047.png)

选择事件：

![定义事件例程](images/fig-048.png)

输入对象名称并按回车键。

![定义事件例程](images/fig-049.png)

而结果：

![定义事件例程](images/fig-050.png)

## 6 代码片段

您可以将代码片段添加到 IDE。

代码片段是一段代码，只需单击几下即可将其添加到您的代码中。

代码片段可以包含任意数量的变量或占位符，这些变量或占位符将在插入代码片段后立即突出显示和编辑。

这些是带有代码的简单文本文件。

您可以在代码片段中使用任意数量的变量。这些变量位于两个 $ 字符之间，如 $*我的变量*$。

复制代码片段时，这些变量将被复制而不带 $ 字符并突出显示。

在 *Code snippet in a b4xlib library* 中显示了一个示例。

有一个保留变量名 $*end*$，当复制代码片段时，它会将光标移动到此位置。

在*AdditionalLibraries\\B4X\\Snippets* 文件夹中的简单代码片段一章中显示了一个示例。

### 6.1 在 IDE 中复制代码片段

在 IDE 中输入“co”作为代码。

所有代码片段都以 Code\_ 开头。

单击它们时，您将看到注释（如果有）。

![在 IDE 中复制代码片段](images/fig-051.png)

在上面的例子中，您会看到两个代码片段。

- Code\_MsgBoxWaitFor 位于 AdditionalLibraries\\B4X\\Snippets 文件夹中的代码。
- Code\_xChartMini\_CreateLineChartWith3Lines 位于 xChartMini b4xlib 库中的代码片段。

当您单击 Code\_MsgBoxWaitFor 时，代码片段将被复制到编辑器中。

![在 IDE 中复制代码片段](images/fig-052.png)

### 6.2 代码片段示例

#### 6.2.1 AdditionalLibraries\\B4X\\Snippets 文件夹中的简单代码片段

让我们为具有 Wait / For 结构的 MessageBox 制作一个代码片段。

代码：

```b4x
'Creates the code for a MsgBox with Wait For
Private sf As Object = xui.Msgbox2Async("Message", "Title", "Positive", "Cancel", "Negative", Null)
Wait For (sf) Msgbox_Result (Result As Int)
If Result = xui.DialogResponse_Positive Then
$end$
End If
```

我们将代码保存在AdditionalLibraries\\B4X\\Snippets文件夹中的txt文件中，文件名为MsgBoxWaitFor.txt。

该文件的名称就是您在IDE中看到的*Code\_*前缀后的内容。

![AdditionalLibraries\B4X\Snippets 文件夹中的简单代码片段](images/fig-053.png)

IDE 中（代码片段）后面的注释是代码中第一个注释行，此行不会被复制。

在代码的倒数第二行中，您会看到 $end$。

这是一个特殊的词，当复制代码片段时，它会将光标直接设置在其位置，看下文。

![AdditionalLibraries\B4X\Snippets 文件夹中的简单代码片段](images/fig-052.png)

#### 6.2.2 b4xlib 库中的代码片段

这是 xChartMini b4xlib 库创建折线图的代码片段。

代码：

```b4x
'Create a line chart with 3 lines
Private Sub CreateLineChart
  ' clear previous data
  $xChart1$.ClearData
  ' initialize the line data
  $xChart1$.AddLine("Random", xui.Color_Blue)
  $xChart1$.AddLine("Cos", xui.Color_Red)
  $xChart1$.AddLine("Sin", xui.Color_Magenta)
  ' set the max and min scale values
  $xChart1$.YScaleMaxValue = 10
  $xChart1$.YScaleMinValue = 0
  ' Add the line points.
  Dim Val1, Val2, Val3 As Double
  For i = 0 To 720 Step 15
    ' In the case of 2 lines or more we are adding an array of values.
    ' One for each line.
    Val1 = Rnd(-100, 101) / 50 + 5
    Val2 = 3 * CosD(i) + 5
    Val3 = 4 * SinD(i) + 5
    $xChart1$.AddLineMultiplePoints(i, Array As Double(Val1, Val2, Val3), i Mod 90 = 0)
  Next
  ' draw the chart
  $xChart1$.DrawChart
End Sub
```

在代码中我使用了一个变量 *$xChat1$*，它用作代码中 xChart 对象的占位符。

当用户复制代码片段时，*$xChat1$* 将突出显示，用户可以更改它。当他更改第一个出现的位置时，所有其他位置将自动更新。

代码以文本文件的形式保存在 xChartMini b4xlib 库的 Snippets 文件夹中，名称为 CreateLineChartWith3Lines。

在 IDE 中我们看到：

Code\_ 这是代码片段前缀。

xChartMini 这是 b4xlib 库的名称。

CreateLineChartWith3Lines 这是代码片段的文件名。

Create a line chart with 3 lines 这是注释，它是上面代码片段中的第一行。

![b4xlib 库中的代码片段](images/fig-054.png)

当我们点击：

![b4xlib 库中的代码片段](images/fig-054.png)

代码被复制到 IDE 中，并且变量 xChart1 在此例中以红色突出显示，因为 xChart1 尚未声明。

![b4xlib 库中的代码片段](images/fig-055.png)

当我们将 xChart1 更改为 LineChart1 时，所有 xChart1 变量都会更新。

当然，LineChart1 已在 Class\_Globals 例程中声明。

![b4xlib 库中的代码片段](images/fig-056.png)

xChart1 被 LineChart1 替换，LineChart1 的颜色正常，因为该变量已在测试项目中声明。

如果新变量尚未声明，则新变量将保持为红色。

![b4xlib 库中的代码片段](images/fig-057.png)

### 6.3 代码片段的位置

#### 6.3.1 在附加库文件夹下的特殊 Snippets 子文件夹中

带有 Snippets 子文件夹的 AdditionalLibraries 文件夹结构:

![在附加库文件夹下的特殊 Snippets 子文件夹中](images/fig-058.png)

B4A 附加库的文件夹。

B4i 附加库的文件夹。

B4J 附加库的文件夹。

B4R 附加库的文件夹。

B4X 库的文件夹。

代码片段的文件夹。B4X 文件夹中的子文件夹。

B4X 库 XML 文件的文件夹。

#### 6.3.2 在 b4xlib 库中

您可以通过将代码片段文本文件添加到 b4xlib zip 文件中的 Snippets 文件夹中，在 b4xlib 库中添加代码片段。

b4xlib 库的结构在 B4X 库 \*.b4xlib 章中进行了说明。

## 7 应避免的“代码异味”代码

“代码异味”是一种常见模式，可以表明代码中存在问题。问题并不意味着代码无法工作，可能是代码难以维护，或者有更优雅的方法来实现相同的功能。

请记住，并非所有事情都是明确的，任何规则都有例外。

### 7.1 初始化一个对象，然后将不同的对象赋给同一个变量

```b4x
'不好
Dim List1 As List
List1.Initialize '<-- 此处创建了一个新列表
List1 = SomeOtherList '<--- 先前的列表已被替换

'好
Dim List1 As List = SomeOtherList
```

### 7.2 已弃用的方法 - DoEvents，Msgbox

这些方法已被弃用，因此您不应再使用这些方法。

更多信息请见：

[https://www.b4x.com/android/forum/t...cated-and-async-dialogs-msgbox.79578/#content](https://www.b4x.com/android/forum/threads/doevents-deprecated-and-async-dialogs-msgbox.79578/)

### 7.3 已弃用的方法 - Map.GetKeyAt / GetValueAt

已弃用的方法 - Map.GetKeyAt / GetValueAt - 这些方法是在 For Each 循环可用之前添加的。它们不是跨平台的，也不是处理地图的正确方法。

```b4x
'不好
For i = 0 To Map1.Size - 1
   Dim key As String = Map1.GetKeyAt(i)
   Dim value As String = Map1.GetValueAt(i)
Next

'好
For Each key As String In Map1.Keys
 Dim value As String = Map1.Get(key)

Next
```

### 7.4 File.DirDefaultExternal - 这始终是一个错误

File.DirDefaultExternal - 这始终是个错误。在大多数情况下，正确的文件夹应该是 XUI.DefaultFolder (=File.DirInternal)。如果您确实需要使用外部存储，请使用 RuntimePermissions.GetSafeDirDefaultExternal。

File.DirRootExternal - 它很快就会变得无法直接访问。如果确实需要，请使用 ContentChooser 或 ExternalStorage。

### 7.5 不使用参数化查询

对于数据库查询，使用参数化查询。

```b4x
'非常糟糕
SQL.ExecNonQuery("INSERT INTO table1 VALUES ('" & EditText1.Text & "'") '丑陋，如果文本中有撇号，则会中断，并且容易受到 SQL 注入攻击。

'非常好
SQL.ExecNonQuery2("INSERT INTO table1 VALUES (?)", Array(EditText1.Text))
```

### 7.6 使用 Cursor 代替 ResultSet-Cursor

对于数据库查询，请使用 ResultSet 而不是 Cursor。

Cursor 是 B4A 专用对象。ResultSet 使用起来更简单一些，而且是跨平台的。

```b4x
'好
Dim rs As ResultSet = SQL.ExecQuery2(...)
Do While rs.NextRow
 ...
Loop
rs.Close
```

### 7.7 以编程方式构建完整布局

以编程方式构建完整布局。这在 B4J 和 B4i 中尤其错误，因为存在调整大小事件，而且如果您想构建跨平台解决方案。布局可以非常轻松地移植。

### 7.8 重复代码

这个有很多种模式，但它们都很糟糕。

```b4x
'糟糕
If b = False Then
 Button1.Text = "disabled"
 Button2.Text = "disabled"
 Button3.Text = "disabled"
 Button1.Enabled = False
 Button2.Enabled = False
 Button3.Enabled = False
Else
 Button1.Text = "enabled"
 Button2.Text = "enabled"
 Button3.Text = "enabled"
 Button1.Enabled = True
 Button2.Enabled = True
 Button3.Enabled = True
End If

'好
For Each btn As Button In Array(Button1, Button2, Button3)
 btn.Enabled = b
 If b Then btn.Text = "enabled" Else btn.Text = "disable"
Next
```

### 7.9 不使用智能字符串的长字符串

更多信息：[https://www.b4x.com/android/forum/threads/50135/#content](https://www.b4x.com/android/forum/threads/50135/)

```b4x
'糟糕
Dim s As String = "This is the " & QUOTE & "first" & QUOTE & "line" & CRLF & _
 "and this is the second one. The time is " & DateTime.Time(DateTime.Now) & "."

'好
Dim s As String = $"This is the "first" line
and this is the second one. The time is $Time{DateTime.Now}."$
```

### 7.10 在不需要时使用全局变量

```b4x
'糟糕
Job.Initialize(Me, "") '全局变量
...

'好
Dim job As HttpJob
job.Initialize(Me, "")
```

### 7.11 当可用的时候不使用 Wait For

可用的时候却不使用 Wait For。JobDone 就是一个很好的例子：\[B4X\] OkHttpUtils2 with Wait For

### 7.12 使用代码模块而不是类

B4A 中的代码模块非常有限。在大多数情况下，您应该使用类而不是代码模块。代码模块是类的单个实例。

### 7.13 理解布尔值

```b4x
'不优雅
Dim result As Boolean = DoingSomethingThatReturnTrueOrFalse
If result = True Then
 Return True
Else
 Return False
End If

' 优雅
Return DoingSomethingThatReturnTrueOrFalse
```

### 7.14 将“随机”字节转换为字符串

使用 BytesToString 转换为字符串的唯一有效原始字节是代表文本的字节。在所有其他情况下，转换为字符串都是错误的。即使它似乎有效，但在其他情况下也会失败。

如果您认为使用原始字节更复杂，那么您不熟悉有用的 B4XBytesBuilder 对象：

[https://www.b4x.com/android/forum/threads/b4x-b4xcollections-more-collections.101071/#content](https://www.b4x.com/android/forum/threads/b4x-b4xcollections-more-collections.101071/)

### 7.15 手动生成或解析 XML/JSON

手动生成或解析 XML / JSON。这些格式绝非易事，而且有各种没人记得的极端情况。

```b4x
'糟糕
Dim s As String = "{""version"":""" & Version & """,""colors"":[""red"",""green"",""blue""]}"

'好
Dim jg As JSONGenerator
jg.Initialize(CreateMap("colors": Array("red", "green", "blue"), "version": Version))
Log(jg.ToPrettyString(4))
```

### 7.16 假设地图保持秩序

与列表或数组不同，(哈希)映射通常不保留顺序。这是哈希映射工作方式所固有的，并且适用于所有编程语言。B4X 中有一些例外：- B4A 和 B4J 常规映射确实保留了顺序。- B4XCollections 中的 B4XOrderedMap 构建为列表 + 映射，它保留了顺序。它实际上允许对键进行排序，这在某些情况下很有用。常见的混淆情况是 JSON 对象（= Map）解析和生成。JSON 规范明确指出“不为名称/值对的排序赋予任何意义”。

## 8 Erel 建议避免的功能

B4X 和底层平台都发生了许多变化。我将尝试在此列出所有具有更好替代方案的（旧）功能。

B4X 向后兼容，因此这些功能仍然有效。这些建议更适用于新项目或实施新功能时。

**(B4A) ListView** **➤** **xCustomListView****。** ListView 操作起来很困难，无法自定义。它也不是跨平台的。

**(B4i) TableView** **➤** **xCustomListView:** 同上。

**CustomListView** **模块** **➤** **xCustomListView** **库。** 使用该模块将会破坏其他库。

```b4x
Sub JobDone ➤ Wait For (j) JobDone。 [B4X] OkHttpUtils2 with Wait For
Sub Smtp_MessageSent (  ' 和其他) ➤ Wait For ... https://www.b4x.com/android/forum/threads/b4x-net-library-ftp-smtp-pop-with-wait-for.84821/#content
```

**DoEvents / Msgbox** **➤** [DoEvents 已弃用和异步对话框 (msgbox)](https://www.b4x.com/android/forum/threads/79578/)

**各类自定义对话框** **➤** **B4XDialogs****。** B4XDialogs 是跨平台的并且完全可定制。 [\[B4X\] 分享您的 B4XDialog + 模板主题代码](https://www.b4x.com/android/forum/threads/131243/)

```b4x
File.DirDefaultExternal ➤ RuntimePermissions.GetSafeDirDefaultExternal。 https://www.b4x.com/android/forum/threads/67689/#content
File.DirRootExternal ➤ ContentChooser / SaveAs。 https://www.b4x.com/android/forum/threads/132731/#content
File.DirInternal / DirCache / DirLibrary / DirTemp / DirData ➤ XUI.DefaultFolder
```

**Round2** **➤** **NumberFormat, B4XFormatter** Round2 的大部分用途是格式化数字。修改数字并不是正确的方法。

**带有网络流的** **TextReader / TextWriter** **➤** **AsyncStreams** 尝试在主线程上实现网络通信总是会导致糟糕的结果。

**TextReader / TextWriter** **➤** **File.ReadString / ReadList** 两个例外 - 非 UTF8 文件或大文件（与 B4J 更相关）。

**Activities** **➤** **B4XPages** 这是一个很大的变化，也是最重要的变化。很难解释 B4XPages 让事情变得多么简单。项目越复杂，使用 B4XPages 就越重要。在构建非跨平台项目时也是如此。[\[B4X\] \[B4XPages\] 它到底解决了什么问题？](https://www.b4x.com/android/forum/threads/119078/)

**特定于平台的 API** **➤** **跨平台 API****。** 当存在跨平台 API 时，这当然是相关的。一些开发人员误以为跨平台功能与平台特定的 API 相比有缺点。 - 节点 / 窗格 / 按钮 / ... ➤ B4XView - 画布 \> B4XCanvas - 各种平台特定的自定义视图 ➤ 跨平台自定义视图（例如 XUI 视图）。 - EditText / TextField / TextArea / TextView **➤** B4XFloatTextField - fx (和其他) **➤** XUI

**CallSubDelayed 表示可恢复子任务已完成** **➤** **作为 ResumableSub。** [B4X\] 返回值的可恢复子任务（ResumableSub）](https://www.b4x.com/android/forum/threads/82670/)

**CallSubDelayed / CallSubPlus 稍后再做一些事情** **➤** **Sleep(x)。**

**多种布局变体** **➤** **锚点** **+** **设计器脚本。** Android 刚发布时，屏幕尺寸非常少。现在情况已经不同了。您应该构建适合任何屏幕尺寸的灵活布局。使用锚点 + 设计器脚本更容易实现。维护多个变体很困难。

**以编程方式构建布局** **➤** **尽可能使用设计器。** 如果您仅使用 B4A 进行开发，那么以编程方式构建布局是一个错误，但不是一个大错误。B4J 和 B4i 处理屏幕大小调整的方式不同，并且以编程方式处理更改要困难得多（有相关视频教程）。 大多数自定义视图只能使用设计器添加（有解决方法允许以编程方式添加它们）。 在不同平台和项目之间复制和粘贴设计器布局非常简单。

**带连接的多行字符串** **➤** **智能字符串。** [\[B4X\] Smart String Literal](https://www.b4x.com/android/forum/threads/50135/)

**(SQL) Cursor** **➤** **ResultSet****。** ResultSet 是跨平台的并且使用起来也更简单一些。

**ExecQuery (****非参数化查询****)** **➤** **ExecQuery2****。** 进行非参数化查询确实不可接受。有关更多信息，请参阅第 5 点：[https://www.b4x.com/android/forum/t...ommon-mistakes-and-other-tips.116651/#content](https://www.b4x.com/android/forum/t...ommon-mistakes-and-other-tips.116651/) ExecNonQuery 也是如此

**当可能没有结果时，使用 ExecQuerySingleResult** **➤** **ExecQuery2。** 这是一个历史性的设计错误。Null 和 String 不能混用。如果 ExecQuerySingleResult 有可能不返回任何结果（=Null），那么就不要使用它，而应该使用 ExecQuery2。

**使用 OkHttpUtils2（=iHttpUtils2）以外的任何其他库或源下载/发出 http 请求** **➤** **OkHttpUtils2。** OkHttpUtils2 功能非常强大，可以进行很多扩展，不需要修改源码，使用也非常简单。

**共享模块文件夹** **➤** **引用的模块。** 共享模块功能在 B4X 早期非常有用。随着引用模块的引入，使用共享模块就没有什么意义了。引用模块涵盖了相同的用例，甚至更多。

**VideoView** **➤** **ExoPlayer** ExoPlayer 功能更加强大，可定制性更强。

## 9 提示

这些是 Erels 为 B4X 开发人员提供的建议（[\[B4X\] 为 B4X 开发人员提供的建议](https://www.b4x.com/android/forum/threads/b4x-tips-for-b4x-developers.62121/)）。

### 9.1 将数据与代码分离

将数据直接放入代码会使您的程序难以阅读且难以维护。

有很多简单的方法来处理数据。例如，您可以将文本文件添加到“文件”选项卡，然后使用以下命令将其读取到列表中：

```b4x
Dim data As List = File.ReadList(File.DirAssets, "SomeFile.txt")
```

### 9.2 不要重复自己（DRY 原则）

如果您发现自己多次复制和粘贴相同的代码片段，然后做了一些小改动，那么最好停下来并尝试寻找更优雅的解决方案。

重复的代码很难维护和更新。Sender 关键字在许多情况下可以提供帮助（旧的但仍然相关的教程：[Tick-Tack-Toe：使用视图数组](https://www.b4x.com/android/forum/threads/8506/)）。

### 9.3 地图集合

所有开发人员都应该知道如何使用 Map 集合。这是迄今为止最有用的集合。 教程：[https://www.b4x.com/android/forum/threads/map-collection-the-most-useful-collection.60304/](https://www.b4x.com/android/forum/threads/map-collection-the-most-useful-collection.60304/)

### 9.4 新技术和新特点。

不要害怕学习新事物。作为开发人员，我们总是需要学习新事物。无论我们是否愿意，一切都在发展。我将以 [MQTT](https://www.b4x.com/android/forum/threads/59471/) 为例。我并不熟悉这项技术。当我开始学习它时，我惊讶地发现这个解决方案是多么简单和强大。

所有开发人员都应该知道的 B4X 特定功能：

- 智能字符串文字：[https://www.b4x.com/android/forum/threads/50135/#content](https://www.b4x.com/android/forum/threads/50135/)

- For Each 迭代器：[https://www.b4x.com/android/forum/threads/loops.57877/](https://www.b4x.com/android/forum/threads/loops.57877/)

- 类：[https://www.b4x.com/android/forum/threads/18626/#content](https://www.b4x.com/android/forum/threads/18626/)

### 9.5 日志

您应该在应用程序运行时监控日志。特别是如果有任何错误。如果您由于某种原因无法看到日志，请花时间解决它。具体来说，使用 B4A-Bridge，日志只会在调试模式下出现。如果您遇到仅在发布模式下发生的问题，则需要切换到 USB 调试模式。

### 9.6 B4A 避免调用 DoEvents

DoEvents 会干扰内部消息队列。它可能会导致意外问题。只有极少数情况下需要它。B4A v1.0 发布时情况并非如此。从那时起，库已经发展起来，现在提供更好的解决方案。例如，如果数据库操作太慢（并且您正确使用了事务），那么您应该切换到异步方法。或者您应该使用 Sleep 或 Wait For。

### 9.7 字符串由字符而不是字节组成。

不要尝试将原始字节存储为字符串。这行不通。请改用字节数组。将字节转换为字符串的正确方法是使用 base 64 编码或 ByteConverter.HexFromBytes。

### 9.8 B4A 使用服务，尤其是入门服务

服务比活动简单。它们不会暂停，而且几乎总是可访问。 **关于全局变量的三个一般规则：**

1. 所有非 UI 相关变量都应在 Process\_Globals 中声明。
1. 应在 Starter 服务的 Service\_Create 中声明和设置/初始化公共 (process\_global) 变量。
1. 仅当 FirstTime 为 true 时才应初始化活动进程全局变量。

这仅与 B4A 相关。B4J 和 B4i 更简单，因为没有特殊的生命周期，模块永远不会暂停。

### 9.9 UI 布局

B4X 提供了多种工具来帮助您实现适应所有屏幕尺寸的灵活布局。主要工具是：锚点和设计器脚本。避免添加多个变体（两个就可以了）。变体是在 v1.00 中引入的，早于其他功能。变体难以维护，可以用脚本替换。

锚点非常简单且功能强大。

不要过度使用百分比单位（除非您正在构建游戏）。

### 9.10 B4J 作为后端解决方案

B4A，B4i，B4J 共享相同的语言，相同的概念和大部分相同的 API。使用 B4XSerializator 在不同平台之间交换数据也很简单。

使用 B4J 可以轻松实现强大的服务器解决方案。特别是当客户端使用 B4A，B4i 或 B4J 实现时。

### 9.11 搜索

使用论坛搜索功能。您可以通过将平台（例如 B4A）添加到查询或单击结果页面中的某个过滤器来筛选结果。

论坛中提出的大多数问题都可以通过几次搜索来解决。

![搜索](images/fig-059.png)

### 9.12 Notepad++

有时我们需要处理文本文件。我强烈建议所有开发人员使用一款优秀的文本编辑器，该编辑器可以显示编码、行尾字符和其他重要功能。[https://notepad-plus-plus.org/](https://notepad-plus-plus.org/)

#### 9.12.1 编码

要显示文本文件的当前编码，您可以加载它，然后在菜单中单击“编码”。当前编码已选中。

您可以选择其他编码并保存文件。

![编码](images/fig-060.png)

![编码](images/fig-061.png)

![编码](images/fig-062.png)

![编码](images/fig-063.png)

当您使用 Excel 生成的 csv 文件以 ANSI 编码进行编码，但 B4X 使用 UTF-8 编码时，这会很有用。

原始文件：

更改编码并使用另一个文件名保存文件。

当你重新加载此文件并检查编码时，你会看到以下内容：
