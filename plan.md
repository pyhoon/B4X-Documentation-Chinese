# Content Repair Plan

Comparing the 12 translated Markdown guides against the original PDF booklets (Edition 2.5/2.6), the following content gaps were identified. Each gap represents a section or element present in the PDF but missing from the Markdown translation.

## Overview

- **Total guides**: 12
- **Total PDF headings examined (first 20 pages each)**: ~6,800+
- **MD headings**: ~2,600+
- **Missing from MD**: ~4,200+ entries across all guides
- **Extra in MD (author-added content)**: ~300+ entries (supplementary notes, formatting, Chinese headings)

The backlog is substantial but mostly consists of expanding existing sections with the full PDF content, rather than fixing errors.

---

## Guide-by-Guide Repair Plan

### 1. Getting Started (241 pages)
**PDF headings (first 20 pages)**: 440 | **MD headings**: 287 | **Missing**: 153

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- B4R board selector steps (pin initialization, board type selection)
- B4i Bridge connection, certificates, B4i Bridge setup
- B4J first program walkthrough (detailed steps)
- B4A/Android SDK installation paths
- B4i/iOS setup (Paths, certificates)
- B4R pin initialization examples (button, LED, debounce, traffic light, dimmer, servo)
- B4XPages expansion details
- Getting Started first program code examples for all platforms
- Device connection steps (USB, wireless) for all platforms
- Additional library (Additional Libraries) settings detail

### 2. B4X Language (159 pages)
**PDF headings (first 20 pages)**: 828 | **MD headings**: ~500+ enhanced | **Missing**: ~150 (remaining PDF content not yet translated)

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 43% of PDF headings missing - extensive content gap
- CSBuilder methods and highlighted text formatting
- File location checks (B4A, B4i, B4J)
- Numeric formatting programs and type ranges
- String interpolation and formatting details
- FontAwesome/MaterialIcons usage
- Clickable text functionality
- B4A/B4i only conditional sections
- Code casting examples (`Cast the Object to Button`)
- Array creation examples
- Execution order examples (`(2 -2 -23) * 2`)
- B4X platform-specific constant references

### 3. B4X IDE (145 pages)
**PDF headings (first 20 pages)**: 678 | **MD headings**: 227 | **Missing**: 451

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- IDE Options section (Auto Save, Auto Backup, Font Picker, Themes)
- Process Timeout configuration
- Disable Implicit Auto Completion
- Warning configuration and lists
- Package name modification steps
- Build standalone package details
- Regions and custom build actions
- Packager properties (ExeName, IconFile, IncludedModules)
- Screenshot and video creation features
- Clean files folder and project cleanup

### 4. B4X Visual Designer (110 pages)
**PDF headings (first 20 pages)**: 512 | **MD headings**: 164 | **Missing**: 348

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- Full menu structure (File menu, Abstract Designer)
- Selection of screen size per platform (B4A, B4i, B4J)
- Zoom configuration
- Context menus (3.10.3.1 through 3.10.3.12)
- View selection (3.10.4)
- Example projects
- Horizontal/Vertical Anchor details (3.13.1, 3.13.2)
- AnchorChecker utility
- AutoScale formula and usage (3.15)
- UI Cloud service description
- Designer Script Extensions/DesignerUtils details

### 5. B4X Custom Views (76 pages)
**PDF headings (first 20 pages)**: 581 | **MD headings**: 91 | **Missing**: 490

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 84% of PDF headings missing - major gap
- DesignerProperty attributes (BooleanExample, ColorExample, DefaultColor, IntExample, StringExample, StringWithListExample)
- Event definitions (ExampleEvent, RaisesSynchronousEvents)
- Class module templates (Circle, Person, Square)
- Custom View initialization pattern
- Class module sections (General information, Class modules)
- Polymorphism, self-reference, activity object (B4A only)
- B4X Library generation and compilation
- Program startup (B4XPage_Created)
- AdditionalJar configuration
- Globals and startup procedures

### 6. B4XPages - Cross Platform (47 pages)
**PDF headings (first 20 pages)**: 567 | **MD headings**: 47 | **Missing**: 520

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 92% of PDF headings missing - very large gap
- B4XPage events (CloseRequest, Open, Appearing, Disappearing)
- B4XPage methods (SendToBack, BringToFront, Refresh)
- Page navigation between pages
- Building project zip files
- Project structure and adaptations (B4A, B4i, B4J)
- B4XMainPage and B4XPage1 code templates
- Conclusion section
- Ctrl+click export/sync functionality
- Close return values (True/False)
- Page-related events documentation

### 7. B4X Graphics (75 pages)
**PDF headings (first 20 pages)**: 633 | **MD headings**: 73 | **Missing**: 560

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 88% of PDF headings missing - very large gap
- BitmapCreator methods (drawing, copying, pixel access, async)
- Canvas initialization and XUI/B4A/B4i/B4J variants
- Drawing methods (lines, rectangles, circles, text, paths, polygons)
- BCBrush, BCPath usage
- Color handling and gradient drawing
- Platform-specific code sections
- Two-finger zoom and pan handling

### 8. B4X XUI (53 pages)
**PDF headings (first 20 pages)**: 685 | **MD headings**: 41 | **Missing**: 644

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 94% of PDF headings missing - extremely large gap
- B4XFont definitions and usage
- B4XPath operations
- B4XRect drawing
- B4XCanvas methods (beyond basic line/rect/circle)
- B4XPath clip, arc, triangle operations
- Ellipsize, marquee, singleLine settings
- If/ElseIf/EndIf blocks for all platforms
- PlistExtra configuration
- Draw operations for layers and bitmaps
- Initialize methods for background bitmaps

### 9. B4R Example Projects (110 pages)
**PDF headings (first 20 pages)**: 611 | **MD headings**: 123 | **Missing**: 488

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- B4R board selector steps (detailed)
- Power pin initialization
- Digital input/output pin examples
- Analog input pin examples
- DigitalRead, DigitalWrite, AnalogRead, AnalogWrite functions
- Initialize subroutine details
- Timer examples (TimerGreenRed, etc.)
- Button/LED debounce examples
- Traffic light and dimmer examples
- Servo control examples
- Bluetooth communication (ESP8266)
- Ultrasonic sensor examples
- Array/Type variable examples
- AvailableRAM and StackBufferUsage
- Delay, DelayMicroseconds, JoinBytes, JoinStrings, MapRange functions

### 10. B4X Help Tools (32 pages)
**PDF headings (first 20 pages)**: 304 | **MD headings**: 24 | **Missing**: 280

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- Forum sub-forums (Android, B4J, iOS examples/libraries/questions/tutorials)
- Search result formatting
- B4XPages search text filter
- Help documentation - B4A Object Browser
- Google search for forum
- Library Google Sheets reference
- Help tools version and download info
- Forum question/answer etiquette details

### 11. B4X SQLite Database (66 pages)
**PDF headings (first 20 pages)**: 761 | **MD headings**: 66 | **Missing**: 695

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 91% of PDF headings missing - by far the largest gap
- SQL CREATE TABLE statements
- INSERT INTO with values
- SELECT with aliases, column selection, rowid
- ResultSet and Cursor handling (B4A, B4i, B4J)
- PRAGMA operations (table info, schema)
- DELETE FROM, ALTER TABLE, DROP TABLE
- Date/time functions
- Additional JDBC jar configuration
- ResultSet column retrieval methods
- Cursor column count and type retrieval

### 12. B4X JavaObject-NativeObject (41 pages)
**PDF headings (first 20 pages)**: 523 | **MD headings**: 102 | **Missing**: 421

**Critical missing sections:**
- **Enhanced sections (beyond PDF)**: 4.10.4 智能字符串文字, 4.10.5 CSBuilder, 4.11 数字格式, 4.12 计时器, 4.13 文件, 4.14 列表, 4.15 地图, 5-9 查找对象/代码片段/异味/提示
- 80% of PDF headings missing - large gap
- Wraps method and RunMethod/SetField/GetField
- "END", "MARQUEE", "MIDDLE" constants
- Rotation and pivot point methods (set/get Rotation, PivotX, PivotY)
- Cursor visible/text selectable/selection methods
- Ellipsize and marquee repeat settings
- GetXYCursor method
- Platform-specific If/Else blocks
- B4A/B4i/B4J conditional sections

---

## Repair Strategy

### Phase 1: Critical Sections (estimated 2-3 weeks)
Focus on guides with the most impact on users:
1. **B4X IDE** - IDE configuration and build steps
2. **B4R Example Projects** - Hardware setup examples
3. **B4X Getting Started** - First program for all platforms

### Phase 2: Major Content Gaps (estimated 4-5 weeks)
4. **B4X Language** - Core language reference
5. **B4X Visual Designer** - Designer workflow
6. **B4X Graphics** - Drawing and BitmapCreator
7. **B4X XUI** - UI component reference

### Phase 3: Remaining Guides (estimated 3-4 weeks)
8. **B4XCustom Views** - Custom view development
9. **B4XPages** - Cross-platform pages
10. **B4X Help Tools** - Documentation and forum
11. **B4X SQLite Database** - Database operations
12. **B4X JavaObject-NativeObject** - Object bridging

### Repair Methods
- **PDF text extraction**: Use `pdftotext` to extract full page content, then translate missing sections
- **Source code preservation**: Keep all B4X code blocks, API names, and keywords in English
- **UI label formatting**: Show Chinese with English original in parentheses on first mention
- **Image handling**: Localize existing screenshots; add missing screenshots from PDF extraction
- **Style guide enforcement**: Follow `docs/style-guide.md` for all new content

### Success Criteria
- All PDF headings present in MD (or explicitly documented as not applicable)
- 0 broken links in `check_links.py`
- `check_translation.py` passes with 0 errors (1 warning about help-tools code blocks is acceptable)
- Static HTML site `site/` rebuilt and consistent
- All 1155+ pages covered with complete content