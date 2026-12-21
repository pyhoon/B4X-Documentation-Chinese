# B4X-Documentation-Chinese

B4A、B4i、B4J、B4R 官方手册的简体中文 Markdown 与静态站点。

> 原始仓库说明（保留）：所有页面现已翻译。
>
 > **当前状态：阶段 0–3 初稿完成，需补漏。** 12 本手册均已发布为中文 Markdown 初稿并接入静态站点，但相比原始 PDF 仍有部分需要补全与精校。详细进度见下方[手册进度](#手册进度)与 [docs/sources.yml](docs/sources.yml)。后续将逐章补齐缺失内容。

## 项目目标

把 [B4X 官方文档页](https://www.b4x.com/android/documentation.html) 列出的 12 本手册（约 1,155 页）完整译为简体中文：

- 每本手册输出一份 Markdown（`docs/zh-CN/<slug>/index.md`），截图与示意图存放在同目录 `images/` 下。
- 提供可直接浏览的静态 HTML 站点（`site/`）：首页手册卡片、左侧导航、本页目录、上一本/下一本、中文搜索、响应式布局、代码复制与图片放大。
- 保留 B4X 代码、关键字、API 名称、字符串字面量、路径、URL 与原始截图；翻译正文、标题、表格、图注与替代文本。
- 12 本手册共用一份 [术语表](docs/glossary.md) 与 [翻译与排版风格指南](docs/style-guide.md)。

### 站点功能

- **导航**：左侧列出 12 本官方手册及状态；已发布手册显示章节导航。
- **阅读辅助**：右侧本页目录随滚动高亮；顶部显示阅读进度；支持上一本/下一本跳转。
- **代码与图片**：B4X 代码块带语法高亮与“复制”按钮；截图可点击放大查看。
- **搜索**：支持中文标题、正文关键词与英文 API 名称，例如 `Wait For`、`B4XPages`、`Process_Globals`；按 `/` 可快速聚焦搜索框。
- **响应式与打印**：适配桌面、平板和手机；提供打印样式，隐藏导航与侧栏。
- **可部署**：`site/` 内全部为静态文件，已包含 `.nojekyll`，可部署到任意静态托管或子路径。

## 手册进度

官方页面顺序如下；`阶段` 是本仓库的翻译批次。

| 序号 | 手册 | 英文名 | 页数 | 版本 | 阶段 | 状态 |
| --- | --- | --- | ---: | --- | --- | --- |
| 01 | [B4X 入门](docs/zh-CN/getting-started/index.md) | B4X Getting Started | 241 | 2.5 | 第 3 阶段 | **需补漏** |
| 02 | [B4X 语言](docs/zh-CN/b4x-language/index.md) | B4X Language | 159 | 2.5 | 第 0 阶段 | **需补漏** |
| 03 | [B4X 集成开发环境](docs/zh-CN/b4x-ide/index.md) | B4X IDE | 145 | 2.6 | 第 3 阶段 | **需补漏** |
| 04 | [B4X 可视化设计器](docs/zh-CN/b4x-visual-designer/index.md) | B4X Visual Designer | 110 | 2.5 | 第 2 阶段 | **需补漏** |
| 05 | [B4X 自定义视图](docs/zh-CN/b4x-custom-views/index.md) | B4X Custom Views | 76 | 2.5 | 第 2 阶段 | **需补漏** |
| 06 | [B4XPages 跨平台项目](docs/zh-CN/b4xpages/index.md) | B4XPages - Cross Platform | 47 | 2.5 | 第 1 阶段 | **需补漏** |
| 07 | [B4X 图形](docs/zh-CN/b4x-graphics/index.md) | B4X Graphics | 75 | 2.5 | 第 2 阶段 | **需补漏** |
| 08 | [B4X XUI](docs/zh-CN/xui/index.md) | B4X XUI | 53 | 2.5 | 第 1 阶段 | **需补漏** |
| 09 | [B4R 示例项目](docs/zh-CN/b4r-example-projects/index.md) | B4R Example Projects | 110 | 2.5 | 第 2 阶段 | **需补漏** |
| 10 | [B4X 帮助工具](docs/zh-CN/help-tools/index.md) | B4X Help Tools | 32 | 2.5 | 第 1 阶段 | **需补漏** |
| 11 | [B4X SQLite 数据库](docs/zh-CN/sqlite-database/index.md) | B4X SQLite Database | 66 | 2.5 | 第 1 阶段 | **需补漏** |
| 12 | [B4X JavaObject 与 NativeObject](docs/zh-CN/javaobject-nativeobject/index.md) | B4X JavaObject-NativeObject | 41 | 2.5 | 第 1 阶段 | **需补漏** |

各阶段页数与状态：

| 阶段 | 手册 | 页数（约） | 状态 |
| --- | --- | ---: | --- |
| 第 0 阶段 | B4X 语言 | 159 | 已完成（试点） |
| 第 1 阶段 | 帮助工具、JavaObject–NativeObject、B4XPages、XUI、SQLite 数据库 | 239 | 已完成 |
| 第 2 阶段 | 图形、自定义视图、可视化设计器、B4R 示例项目 | 371 | 已完成 |
| 第 3 阶段 | 集成开发环境、入门 | 386 | 已完成 |

版本说明：除《B4X 集成开发环境》对应 Edition 2.6（更新于 2025-04-22）外，其余手册均对应 Edition 2.5（2024-01）。权威元数据见 [docs/sources.yml](docs/sources.yml)。

## 快速开始

### 浏览已生成的站点

`site/` 是可直接部署的静态站点（无后端依赖）。本地预览：

```bash
python3 -m http.server 8765 --directory site
# 浏览器打开 http://127.0.0.1:8765/
```

搜索功能需要读取 `search-index.json`，请通过 HTTP 服务器访问，不要直接双击 HTML 文件。

### 重新生成站点

依赖：Python 3 及 `markdown-it-py`、`PyYAML`、`beautifulsoup4`。不需要 MkDocs、Jinja2 或 Pandoc。

```bash
python3 scripts/build_site.py
```

构建脚本会清空并重建 `site/`，复制 `docs/assets/`、已发布手册的 `images/`、`docs/sources.yml` 与根目录 `LICENSE`，生成首页、手册页、术语表、风格指南、搜索页、`search-index.json` 和 `.nojekyll`。

### 部署到静态托管

`site/` 是完整的发布目录，可直接部署到 GitHub Pages、Cloudflare Pages、Netlify 或任意 Web 服务器：

1. **GitHub Pages（推荐）**：仓库已包含 `.github/workflows/pages.yml`。在 GitHub 仓库的 **Settings → Pages → Build and deployment → Source** 中选择 **GitHub Actions**；推送到 `main` 或在 Actions 页面手动运行 `Deploy GitHub Pages` 工作流后，站点将发布到 `https://<用户名>.github.io/<仓库名>/`。工作流会重新运行构建脚本与两项检查，再上传 `site/`。
2. **其他静态托管**：将发布目录设置为 `site/`，或把 `site/` 的内容复制到托管服务的发布目录/分支。
3. 站内资源、图片与页面链接均使用相对路径，可部署在域名根路径或子路径下。
4. 修改 `docs/` 或 `scripts/` 后，重新运行构建脚本并提交更新后的 `site/`（GitHub Actions 也会在部署时重新构建）。
5. 搜索功能依赖 `search-index.json` 通过 HTTP 加载，部署后请确认该文件可访问。

### 质量检查

```bash
python3 scripts/check_translation.py
python3 scripts/check_links.py
```

- `check_translation.py`：检查 12 本手册的元数据、已发布手册的 front matter、章节结构、代码围栏、图片文件、未翻译英文段落，以及根目录源文件是否保留。加 `--strict` 可将警告视为错误。
- `check_links.py`：检查 `README.md` 与 `docs/` 中 Markdown 相对链接与图片，以及 `site/` 中所有本地链接、锚点、图片和搜索索引 URL。

当前检查结果：0 个错误、0 个警告（`help-tools` 有 1 条“无 B4X 代码块”提示，属内容本身特性）。已发布 12/12 本手册，`1155/1155` 页。

### 重新整理《B4X 语言》试点

```bash
python3 scripts/extract_docx.py
```

脚本读取根目录的 `B4X语言V2.5_简体.docx`（并用 `B4X语言V2.5_简体.pdf` 对照），输出 `docs/zh-CN/b4x-language/index.md` 与裁剪后的 `images/`。后续 11 本手册的 PDF 提取脚本将在对应阶段补充。

## 目录结构

```text
.
├── .github/workflows/pages.yml # GitHub Pages 构建与部署工作流
├── B4X语言V2.5_简体.docx      # 保留：现有完整中文译稿（试点来源）
├── B4X语言V2.5_简体.pdf       # 保留：现有译稿 PDF
├── LICENSE                    # 保留：仓库 CC0 许可
├── README.md                  # 本文件
├── docs/
│   ├── index.md               # 站点首页文案（构建时插入手册卡片）
│   ├── glossary.md            # 共享术语表
│   ├── style-guide.md         # 翻译与排版风格指南
│   ├── sources.yml            # 12 本手册元数据与进度
│   ├── assets/
│   │   ├── css/style.css      # 站点样式（响应式、打印样式）
│   │   ├── js/site.js         # 导航、目录高亮、复制代码、图片放大、搜索
│   │   └── favicon.svg        # 站点图标
│   └── zh-CN/
│       └── b4x-language/
│           ├── index.md       # 《B4X 语言》Markdown
│           └── images/        # 原始截图/示意图（EMF 已转 PNG 并裁白边）
├── scripts/
│   ├── extract_docx.py        # DOCX → Markdown + 图片提取
│   ├── build_site.py          # 静态站点构建器
│   ├── check_translation.py   # 译文与元数据检查
│   └── check_links.py         # 链接、锚点、图片与搜索索引检查
└── site/                      # 构建产物（含 .nojekyll，可部署到任意静态托管）
```

## 翻译规范

翻译前请阅读：

- [术语表](docs/glossary.md)：核心术语、界面标签与不翻译项。
- [翻译与排版风格指南](docs/style-guide.md)：标题层级、代码块、界面标签（`项目 (Project) > 新建 (New)`）、图片、表格、链接与质检项。

要点：

1. 正文、标题、表格、图注与替代文本译为简体中文；B4X 代码、关键字、API、路径、URL、字符串字面量保持原样。
2. 原始截图与示意图不重绘、不替换，仅翻译图注与 alt 文本。
3. 代码块使用 ```` ```b4x ````；代码注释译为中文，不改变代码结构。
4. 每本手册一个 `#` 书名标题，章节从 `##` 开始并保留原书编号。
5. 新术语先加入术语表，再在译文中使用。

### 新增或更新一本手册

1. 对照 [docs/sources.yml](docs/sources.yml) 中的英文名、版本、页数与官方链接，准备该手册的 Markdown 与 `images/`。
2. 按 [风格指南](docs/style-guide.md) 第 9 节填写 YAML front matter，并在 `sources.yml` 中把状态改为 `published`、补充 `path`。
3. 运行构建与两项检查，确认 `site/` 已生成对应页面、搜索索引包含新章节。
4. 提交 `docs/`、必要的 `scripts/` 更新以及重新生成的 `site/`。

## 来源与版权

- 英文原文与手册压缩包由 [Anywhere Software](https://www.b4x.com/) 提供：
  - 文档列表：<https://www.b4x.com/android/documentation.html>
  - 手册与源码归档：<https://www.b4x.com/android/files/Booklets.zip>
- 《B4X 语言》主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）；其余手册作者与贡献者见各手册首页。
- 中文译文基于官方手册翻译整理；代码、API 名称、截图与示意图版权归原作者所有。
- 本项目仓库代码与中文整理内容遵循 [LICENSE](LICENSE)（CC0 1.0 Universal）；原文版权与商标归 Anywhere Software 及其作者所有。本项目与 Anywhere Software 无隶属关系。
