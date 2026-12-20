# 术语表

本术语表是 12 本 B4X 手册简体中文版的统一用词依据。翻译时优先沿用《B4X 语言 V2.5 简体》已有译法；如确需调整，请同时更新本表和对应译文。

## 通用规则

- **B4X 产品名不翻译**：B4A、B4i、B4J、B4R、B4X、B4XPages、B4Xlib、XUI、B4XView、B4XTable 等保持原样。
- **代码与 API 不翻译**：关键字、类型名、方法名、属性名、事件名、库名、文件名、路径、URL、字符串字面量保持英文原样。
- **界面文字**：菜单、按钮、选项卡、对话框等界面标签使用中文；首次出现时在中文后用括号附英文原文，例如 `项目 (Project) > 新建 (New)`。后续重复出现可只用中文。
- **平台限定语**：`仅限 B4A`、`B4A / B4i / B4J`、`B4A, B4i, B4J` 等表达中的平台名保持英文。
- **代码注释**：示例代码中的说明性注释译为中文；代码本身不译。保留原有 `'` 注释符号。
- **截图与图表**：保留原始截图和示意图，不重绘、不替换；仅翻译图注、正文引用与替代文本。

## 核心术语

| 英文 | 推荐中文 | 说明 |
| --- | --- | --- |
| B4X | B4X | 统称 B4A、B4i、B4J、B4R 及其共享语言与工具，不翻译 |
| B4A | B4A | Android 开发工具 |
| B4i | B4i | iOS 开发工具 |
| B4J | B4J | Java / 桌面 / 服务器开发工具 |
| B4R | B4R | Arduino / ESP8266 开发工具 |
| B4XPages | B4XPages | 跨平台页面框架，不翻译 |
| XUI | XUI | 跨平台界面库，不翻译 |
| B4XView | B4XView | XUI 提供的跨平台视图接口，不翻译 |
| CustomView | 自定义视图 (CustomView) | 首次出现附英文，后续可用“自定义视图” |
| Visual Designer | 可视化设计器 (Visual Designer) | 首次出现附英文 |
| IDE | 集成开发环境 (IDE) | 首次出现附英文，后续可用 IDE |
| project | 项目 (Project) | 界面菜单路径中首次出现附英文 |
| module | 模块 (Module) | 如活动模块、服务模块、类模块、代码模块 |
| Activity | 活动 (Activity) | B4A 界面组件；代码中的 `Activity` 不翻译 |
| Service | 服务 (Service) | B4A 后台组件 |
| Starter Service | 启动服务 (Starter Service) | B4A 程序入口服务 |
| Class module | 类模块 (Class module) | 代码模块的一种 |
| Code module | 代码模块 (Code module) | 普通代码模块 |
| view | 视图 (View) | B4A / B4i 的界面对象；代码中的 `View` 不翻译 |
| node | 节点 (Node) | B4J 的界面对象；代码中的 `Node` 不翻译 |
| layout | 布局 (Layout) | 可视化设计器生成的界面文件 |
| event | 事件 (Event) | 如 `Click`、`TextChanged` |
| event routine | 事件例程 (Event routine) | 响应事件的 `Sub` |
| sub / subroutine | 子程序 (Sub) | 代码中的 `Sub` 不翻译 |
| resumable sub | 可恢复子程序 (Resumable Sub) | 使用 `Wait For` 或 `Sleep` 的子程序 |
| parameter / argument | 参数 (Parameter / Argument) | 视语境使用，保持全篇一致 |
| return value | 返回值 (Return value) | — |
| scope | 作用域 (Scope) | 变量的可见范围 |
| variable | 变量 (Variable) | — |
| constant | 常量 (Constant) | 代码中的 `Const` 不翻译 |
| array | 数组 (Array) | 代码中的 `Array` 不翻译 |
| list | 列表 (List) | 代码中的 `List` 不翻译 |
| map | 映射 / 地图 (Map) | 现有译稿多用“地图”；正式文档建议首次写“映射 (Map)”，并保持单本手册内一致 |
| collection | 集合 (Collection) | 指 List、Map 等 |
| type | 类型 (Type) | 代码中的 `Type` 声明不翻译 |
| object | 对象 (Object) | — |
| primitive type | 基元类型 (Primitive type) | 也作“原始类型”；同一手册内统一 |
| non-primitive type | 非基元类型 (Non-primitive type) | — |
| library | 库 (Library) | 如 `SQL` 库、`XUI` 库 |
| additional library | 附加库 (Additional Library) | 附加库文件夹中的库 |
| b4xlib | b4xlib 库 | B4X 库文件格式，不翻译 |
| reference | 引用 (Reference) | 如“缺少库引用” |
| expression | 表达式 (Expression) | — |
| operator | 运算符 (Operator) | — |
| precedence | 优先级 (Precedence) | — |
| boolean expression | 布尔表达式 (Boolean expression) | — |
| short-circuit evaluation | 短路求值 (Short-circuit evaluation) | — |
| inline conditional | 内联条件 (Inline If) | 指 `IIf` |
| loop | 循环 (Loop) | 如 `For`、`Do While` |
| iteration | 迭代 (Iteration) | — |
| string literal | 字符串字面量 (String literal) | — |
| smart string literal | 智能字符串字面量 (Smart String Literal) | — |
| string interpolation | 字符串插值 (String interpolation) | — |
| string builder | 字符串生成器 (StringBuilder) | 代码中的 `StringBuilder` 不翻译 |
| character sequence | 字符序列 (CharSequence) | 代码中的 `CharSequence` 不翻译 |
| regex | 正则表达式 (Regular Expression) | — |
| database | 数据库 (Database) | — |
| query | 查询 (Query) | — |
| transaction | 事务 (Transaction) | — |
| cursor | 游标 (Cursor) | 代码中的 `Cursor` 不翻译 |
| result set | 结果集 (ResultSet) | — |
| prepared statement | 预编译语句 (Prepared Statement) | 参数化查询相关 |
| parameterized query | 参数化查询 (Parameterized Query) | — |
| asynchronous / async | 异步 (Asynchronous) | — |
| thread | 线程 (Thread) | — |
| main thread | 主线程 (Main thread) | — |
| UI | 用户界面 (UI) | 首次出现附英文 |
| background | 后台 (Background) | — |
| debug / release mode | 调试模式 (Debug mode) / 发布模式 (Release mode) | — |
| breakpoint | 断点 (Breakpoint) | — |
| stack trace | 堆栈跟踪 (Stack trace) | — |
| exception | 异常 (Exception) | — |
| error message | 错误消息 (Error message) | — |
| warning | 警告 (Warning) | — |
| deprecated | 已弃用 (Deprecated) | — |
| code snippet | 代码片段 (Code Snippet) | — |
| code smell | 代码异味 (Code Smell) | 保留原文标题中的引号风格 |
| bitmap | 位图 (Bitmap) | 代码中的 `Bitmap` 不翻译 |
| canvas | 画布 (Canvas) | — |
| image view | 图像视图 (ImageView) | 代码中的 `ImageView` 不翻译 |
| panel | 面板 (Panel) | 代码中的 `Panel` 不翻译 |
| button | 按钮 (Button) | 代码中的 `Button` 不翻译 |
| label | 标签 (Label) | 代码中的 `Label` 不翻译 |
| text field | 文本框 (TextField) | B4J 对应 `TextField`；B4A / B4i 常见 `EditText` |
| dialog | 对话框 (Dialog) | — |
| layout variant | 布局变体 (Layout Variant) | — |
| anchor | 锚点 (Anchor) | 可视化设计器中的布局机制 |
| designer script | 设计器脚本 (Designer Script) | — |
| JSON / XML | JSON / XML | 不翻译 |
| SQL | SQL | 不翻译 |
| JavaObject / NativeObject | JavaObject / NativeObject | 不翻译 |

## 界面标签常用对照

| 英文 | 中文 |
| --- | --- |
| File | 文件 (File) |
| Edit | 编辑 (Edit) |
| Project | 项目 (Project) |
| Tools | 工具 (Tools) |
| Window | 窗口 (Window) |
| Help | 帮助 (Help) |
| New | 新建 (New) |
| Open | 打开 (Open) |
| Save | 保存 (Save) |
| Save As | 另存为 (Save As) |
| Add New Module | 添加新模块 (Add New Module) |
| Add Existing Modules | 添加现有模块 (Add Existing Modules) |
| Libraries | 库 (Libraries) |
| Library Manager | 库管理器 (Library Manager) |
| Compile & Run | 编译并运行 (Compile & Run) |
| Debug | 调试 (Debug) |
| Release | 发布 (Release) |
| Designer | 设计器 (Designer) |
| Generate Members | 生成成员 (Generate Members) |
| Find All References | 查找所有引用 (Find All References) |
| Quick Search | 快速搜索 (Quick Search) |
| Logs | 日志 (Logs) |
| Tabs | 选项卡 (Tabs) |
| OK | 确定 (OK) |
| Cancel | 取消 (Cancel) |
| Yes | 是 (Yes) |
| No | 否 (No) |
| Close | 关闭 (Close) |

> 说明：现有《B4X 语言 V2.5 简体》译稿中的界面标签译法并不完全统一。新译稿和后续校订统一采用上表；旧译稿在整理为 Markdown 时尽量保留原译，待专项校对时按本表统一。

## 不作为术语翻译的内容

以下内容一律保持原样，不放入代码格式之外做“意译”：

- B4X 代码、关键字、内置函数、类型名、事件名、库名。
- 文件名、文件夹名、路径、注册表项、命令行参数。
- URL、论坛链接、帖子编号。
- 截图中的原始界面文字（截图本身不修改）。
- 版本号、日期、版权声明与作者署名。
