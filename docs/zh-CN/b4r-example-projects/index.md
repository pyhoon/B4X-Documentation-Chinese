---
title: "B4R 示例项目"
description: "B4R 示例项目（B4X 手册简体中文版）"
source_title: "B4R Example Projects"
source_edition: "2.5"
source_updated: "2024-01-05"
source_url: "https://www.b4x.com/guides/B4RExampleProjects.html"
source_pdf: "https://www.b4x.com/android/files/Booklets.zip"
translation_status: "published"
---

# B4R 示例项目

> **B4X 手册 · 简体中文版**
>
> 原文版本：Edition 2.5 · 最后更新：2024-01-05  
> 适用版本：B4R 4.00  
> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  
> 版权：© 2024 Anywhere Software  
> 英文原版：[B4R Example Projects](https://www.b4x.com/guides/B4RExampleProjects.html)

本中文版基于官方英文原版整理，保留原文截图与代码。代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。

> 说明：本章为 Phase 2 初稿。B4R 示例项目手册以电路图、接线说明和完整示例代码为主；本稿覆盖主要章节结构与代表性示例，原书中的逐步接线图、完整项目代码与细节将在后续校订中继续补齐。

## 1 入门

B4R 是开发原生、强大的 Arduino 程序的最简单方式。

B4R 遵循其他 B4X 工具（B4A、B4i、B4J）相同的理念，提供简单而强大的开发工具。编译后的程序可运行在兼容 Arduino 的开发板上。

基础知识请参考：

- B4X Getting Started
- B4X Language
- B4X IDE

### 1.1 有用链接

- Arduino UNO 官方信息：<https://www.arduino.cc/en/Main/ArduinoBoardUno>
- Arduino 语言参考：<https://www.arduino.cc/reference/en/>

## 2 Arduino UNO 开发板

本章介绍 Arduino UNO 的基本功能。

### 2.1 电源

Arduino UNO 可通过 USB 或外部电源供电（具体电压范围见官方文档）。

### 2.2 引脚

#### 2.2.1 电源引脚

包括 `VIN`、`5V`、`3.3V`、`GND` 等。

#### 2.2.2 数字输入/输出引脚

数字引脚可配置为输入或输出。

#### 2.2.3 模拟输入引脚

模拟引脚用于读取模拟电压（ADC）。

### 2.3 输入模式 INPUT / INPUT_PULLUP

```b4x
Pin.Mode = Pin.MODE_INPUT
' 或
Pin.Mode = Pin.MODE_INPUT_PULLUP
```

### 2.4 基本 Pin 函数

#### 2.4.1 Initialize

```b4x
Private Pin13 As Pin
Pin13.Initialize(13, Pin13.MODE_OUTPUT)
```

#### 2.4.2 DigitalRead

```b4x
Dim State As Boolean = Pin2.DigitalRead
```

#### 2.4.3 DigitalWrite

```b4x
Pin13.DigitalWrite(True)
```

#### 2.4.4 AnalogRead

```b4x
Dim Value As UInt = PinA0.AnalogRead
```

#### 2.4.5 AnalogWrite

```b4x
Pin9.AnalogWrite(128) ' PWM
```

### 2.5 RunNative 内联 C

B4R 支持通过 `RunNative` 调用内联 C 代码，用于访问底层功能。

```b4x
RunNative("MyNative", Null)

#if C
void MyNative(B4R::Object* o) {
   // C code
}
#end if
```

## 3 B4R 与 B4A/B4J/B4i 的差异

### 3.1 无用户界面

B4R 程序运行在微控制器上，通常没有屏幕 UI。

### 3.2 内存

RAM 非常有限（例如 Arduino UNO 仅 2KB SRAM），必须注意对象大小和字符串使用。

### 3.3 栈缓冲区（Stack Buffer）

B4R 使用栈缓冲区管理内存，减少堆分配。

### 3.4 ByteConverter

`ByteConverter` 用于字节数组、字符串和数值之间的转换。

### 3.5 拼接

字节/字符串拼接方式与桌面/移动平台不同，需要注意内存。

### 3.6 字符串方法

字符串功能受限，应优先使用字节数组处理数据。

### 3.7 编码

注意 ASCII/UTF8 等编码与字节长度。

### 3.8 变量

变量类型和作用域需要更谨慎管理。

### 3.9 新关键字

#### 3.9.1 AddLooper

用于添加循环轮询逻辑。

#### 3.9.2 AvailableRAM

返回可用 RAM。

#### 3.9.3 CallSubPlus

延时调用子程序。

#### 3.9.4 Delay

```b4x
Delay(1000) ' ms
```

#### 3.9.5 DelayMicroseconds

微秒级延时。

#### 3.9.6 JoinBytes

连接字节数组。

#### 3.9.7 JoinStrings

连接字符串。

#### 3.9.8 MapRange

将一个范围映射到另一个范围。

#### 3.9.9 Micros / 3.9.10 Millis

获取运行时间。

#### 3.9.11 StackBufferUsage

查看栈缓冲区使用情况。

### 3.10 变量类型

B4R 常用类型包括 `Byte`、`Int`、`UInt`、`ULong`、`Double`、`Boolean`、`Pin` 等。

#### 3.10.1 数组变量
#### 3.10.2 对象数组
#### 3.10.3 Type 变量

### 3.11 类型转换（Casting）

在 B4R 中经常需要显式类型转换以避免溢出或类型不匹配。

## 4 第一个示例程序

### 4.1 Button.b4r

使用按钮控制 Arduino UNO 板载 LED（Pin 13）。按钮接 A5，使用内部上拉。

#### 4.1.1 接线图

见本页附录截图/原书示意图（按钮一端接 GND，另一端接 A5）。

#### 4.1.2 代码

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton As Pin          'pin for the button
   Private pinLED13 As Pin           'pin for LED 13 on the Arduino
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   Log("AppStart")

   pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP)
   'Using the internal pull up resistor to prevent the pin from floating.
   pinButton.AddListener("pinButton_StateChanged")

   pinLED13.Initialize(13, pinLED13.MODE_OUTPUT)
End Sub

Sub pinButton_StateChanged (State As Boolean)
   Log("State: ", State)
   'state will be False when the button is clicked because of the PULLUP mode.
   pinLED13.DigitalWrite(Not(State))
End Sub
```

### 4.2 LedGreen.b4r

在 Button 示例基础上增加外接绿色 LED。LED 阳极接数字引脚（示例为 7），阴极经 220Ω 电阻接 GND；按钮仍使用上拉输入。

### 4.3 LedGreenNoSwitchBounce.b4r

机械按键会产生抖动（bouncing）。可通过时间窗口过滤抖动：

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton As Pin
   Private pinLEDGreen As Pin
   Private LightOn = False As Boolean
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP)
   pinButton.AddListener("pinButton_StateChanged")
   pinLEDGreen.Initialize(7, pinLEDGreen.MODE_OUTPUT)
End Sub

Private Sub pinButton_StateChanged (State As Boolean)
   If State = False Then 'remember, False means button pressed.
      If Millis - BounceTime < BounceDelay Then
         Return            'Return, bouncing
      Else
         LightOn = Not(LightOn)
         pinLEDGreen.DigitalWrite(LightOn)
         BounceTime = Millis   'reset BounceTime to current time
      End If
   End If
End Sub
```

## 5 更高级的 Arduino UNO 程序

本章包含多个硬件示例项目：

### 5.1 TrafficLight.b4r

交通灯控制（红/黄/绿 LED 时序），使用两个 Timer 控制绿/红切换与黄灯时间。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton As Pin
   Private pinLEDGreen, pinLEDYellow, pinLEDRed As Pin
   Private TimerGreenRed, TimerYellow As Timer
   Private LightOn = False As Boolean
   Private LightGreen = False As Boolean
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   TimerGreenRed.Initialize("TimerGreenRed_Tick", 2000)
   TimerYellow.Initialize("TimerYellow_Tick", 500)
   pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP)
   pinButton.AddListener("pinButton_StateChanged")
   pinLEDGreen.Initialize(7, pinLEDGreen.MODE_OUTPUT)
   pinLEDYellow.Initialize(8, pinLEDYellow.MODE_OUTPUT)
   pinLEDRed.Initialize(9, pinLEDRed.MODE_OUTPUT)
End Sub
```

```b4x
Private Sub TimerGreenRed_Tick
   If LightGreen = True Then
      TimerYellow.Enabled = True
      pinLEDGreen.DigitalWrite(False)
      pinLEDYellow.DigitalWrite(True)
      LightGreen = False
   Else
      pinLEDRed.DigitalWrite(False)
      pinLEDGreen.DigitalWrite(True)
      LightGreen = True
   End If
End Sub

Private Sub TimerYellow_Tick
   pinLEDYellow.DigitalWrite(False)
   pinLEDRed.DigitalWrite(True)
   TimerYellow.Enabled = False
End Sub
```

按钮按下后启停交通灯定时器；黄灯由 `TimerYellow` 控制短暂亮起后切换到红灯。

### 5.2 LightDimmer.b4r

用按钮开关调光状态，用电位器读取模拟值并通过 PWM 调节 LED 亮度。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton, pinPot, pinLedBlue As Pin
   Private Reading = False As Boolean
   Private Timer1 As Timer
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP)
   pinButton.AddListener("pinButton_StateChanged")
   pinLedBlue.Initialize(10, pinLedBlue.MODE_OUTPUT)
   pinPot.Initialize(pinPot.A1, pinPot.MODE_INPUT)
   Timer1.Initialize("Timer1_Tick", 200)
End Sub

Private Sub Timer1_Tick
   Dim Value As UInt = pinPot.AnalogRead
   pinLedBlue.AnalogWrite(Value / 4) ' 0..1023 -> 0..255
End Sub
```

说明：模拟输入最大 1023（10 位），模拟输出（PWM）最大 255（8 位），因此需要除以 4。

### 5.3 DCMotor.b4r

基于 LightDimmer 思路：按钮开关电机，电位器通过 PWM 调速。电机由 9V 电池供电，MOSFET（如 IRF520）作为开关，二极管（如 1N4007）保护。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton, pinPot, pinMotor As Pin
   Private Reading = False As Boolean
   Private Timer1 As Timer
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP)
   pinButton.AddListener("pinButton_StateChanged")
   pinMotor.Initialize(10, pinMotor.MODE_OUTPUT)
   Timer1.Initialize("Timer1_Tick", 200)
   pinPot.Initialize(pinPot.A1, pinPot.MODE_INPUT)
End Sub

Private Sub Timer1_Tick
   Dim Value As UInt = pinPot.AnalogRead
   pinMotor.AnalogWrite(Value / 4)
End Sub
```

注意：Arduino GND 与外部电源 GND 必须共地。

### 5.4 DCMotorHBridge.b4r

使用 H 桥（L293D）控制直流电机方向与速度：
- 右侧按钮：电机开/关
- 左侧按钮：方向切换
- 电位器：速度（PWM）

关键引脚（示例）：
- 控制方向：`pinMotorControl1`/`pinMotorControl2`（如 D2/D3）
- 速度 PWM：`pinMotorSpeed`（如 D9/~10，按接线）
- 按钮：A5（开关）、A3（方向）
- 电位器：A1

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private MotorON = False As Boolean
   Private MotorDirection = False As Boolean
   Private MotorSpeed = 0 As UInt
   Private TimerMotor As Timer
   Private pinSwitchMotorONOFF, pinSwitchMotorDirection, pinMotorSpeed, pinMotorControl1, pinMotorControl2, pinPot As Pin
End Sub
```

方向控制逻辑：两控制脚一个 HIGH 一个 LOW；同为 LOW/HIGH 时停止（按 L293D 逻辑）。

### 5.5 ServoMotor.b4r

使用电位器控制舵机角度（示例中将模拟输入映射到较稳定的 PWM 范围）。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton, pinPot, pinMotor As Pin
   Private Reading = False As Boolean
   Private Timer1 As Timer
   Private Angle = 0 As UInt
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub

Private Sub Timer1_Tick
   Private Value As UInt
   Value = pinPot.AnalogRead
   Angle = MapRange(Value, 0, 1023, 40, 225)
   pinMotor.AnalogWrite(Angle)
End Sub
```

说明：原书指出不同舵机有效范围可能不同，示例中 40..225 比 0..180/0..255 更稳定。

### 5.6 PulseWidthModulation.b4r

脉宽调制（PWM 原理演示）：周期固定，脉宽随电位器变化。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton, pinPot, pinLED As Pin
   Private StateON_OFF = False As Boolean
   Private TimerPulsePeriod As Timer
   Private PulseWidth As ULong
   Private PulsePeriod = 500 As ULong
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP)
   pinButton.AddListener("pinButton_StateChanged")
   pinLED.Initialize(10, pinLED.MODE_OUTPUT)
   pinPot.Initialize(pinPot.A2, pinPot.MODE_INPUT)
   TimerPulsePeriod.Initialize("TimerPulsePeriod_Tick", PulsePeriod)
End Sub

Private Sub TimerPulsePeriod_Tick
   PulseWidth = MapRange(pinPot.AnalogRead, 0, 1023, 0, PulsePeriod)
   If PulseWidth = PulsePeriod Then
      pinLED.DigitalWrite(True)
   Else If PulseWidth = 0 Then
      pinLED.DigitalWrite(False)
   Else
      pinLED.DigitalWrite(True)
      CallSubPlus("EndPulse", PulseWidth, 0)
   End If
End Sub

Private Sub EndPulse(Tag As Byte)
   pinLED.DigitalWrite(False)
End Sub
```

### 5.7 PulsePeriodModulation.b4r

脉冲周期调制：脉宽固定，周期随电位器变化（可用于低速电机控制）。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton, pinPot, pinLED As Pin
   Private StateON_OFF = False As Boolean
   Private MaxPulsePeriod = 2000 As ULong
   Private PulseWidth = 200 As ULong
   Private PulsePeriod As ULong
   Private BounceTime As ULong
   Private BounceDelay = 10 As ULong
End Sub
```

核心思路：在 `NextPulse` 中用 `MapRange` 计算 `PulsePeriod`，点亮 LED 后用 `CallSubPlus("EndPulse", PulseWidth, 0)` 关灯，并用 `CallSubPlus("NextPulse", PulsePeriod, 0)` 安排下一次脉冲。

### 5.8 DCMotor slow motion

结合 DCMotorHBridge 与 PulsePeriodModulation：按钮控制开关/方向，电位器通过脉冲周期调制实现极慢速运动。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private MotorON = False As Boolean
   Private MotorDirection = False As Boolean
   Private MaxPulsePeriod = 500 As ULong
   Private PulseWidth = 20 As ULong
   Private PulsePeriod As ULong
   Private pinSwitchMotorONOFF, pinSwitchMotorDirection, pinMotorSpeed, pinMotorControl1, pinMotorControl2, pinPot As Pin
End Sub
```

核心差异：用 `NextPulse` / `EndPulse`（`CallSubPlus`）替代固定定时器调速，适合慢速场景。

### 5.9 LCDDisplay.b4r

在 TrafficLight 基础上增加 LCD 显示状态（使用 `rLiquidCrystal`）。

常用方法：
- `LCD.Initialize(RS, RW, Enable, DataPins())`
- `LCD.Begin(NumberOfColumns, NumberOfRows)`（示例 16x2）
- `LCD.Clear` / `LCD.SetCursor(col, row)` / `LCD.Write(msg)`

典型接线（示例）：
- RS -> D12，RW -> GND，E -> D11
- D4~D7 -> D5/D4/D3/D2
- Vo 接电位器滑动端调对比度

### 5.10 PulseWidthMeter

复用 LCDDisplay 电路测量按钮按下时长（毫秒）并显示在 LCD 上。

```b4x
Private Sub pinButton_StateChanged (State As Boolean)
   If State = False Then
      TimeBegin = Millis
   Else
      PulseWidth = Millis - TimeBegin
      lcdDisplay.SetCursor(0, 1)
      lcdDisplay.Write("          ")
      lcdDisplay.SetCursor(0, 1)
      lcdDisplay.Write(PulseWidth)
   End If
End Sub
```

### 5.11 ObjectArrays.b4r

使用对象数组管理多个按钮和 LED。

```b4x
Public NbLEDs = 4 As Int
Public pinLEDs(4) As Pin
Public NbButtons = 2 As Int
Public pinButtons(2) As Pin

For i = 0 To NbButtons - 1
   pinButtons(i).Initialize(i + 18, pinButtons(i).MODE_INPUT_PULLUP) 'A4/A5
   pinButtons(i).AddListener("pinButtons_StateChanged")
Next
For i = 0 To NbLEDs - 1
   pinLEDs(i).Initialize(i + 7, pinLEDs(i).MODE_OUTPUT)
Next
```

注意：B4R 中数组维度必须是数字字面量，不能用变量。

## 6 HC-05 蓝牙

HC-05 模块用于 Arduino 与 Android（B4A）之间的蓝牙串口通信。项目通常包含两部分：B4R（Arduino 端）和 B4A（Android 端）。

### 6.1 HC05LedOnOff.b4r

通过 Android 设备经 HC-05 控制 LED 开关；Arduino 端每秒回传运行时间消息。

#### 6.1.1 接线要点

- UNO 5V -> HC-05 VIN，UNO GND -> HC-05 GND
- UNO D11 -> HC-05 TXD（直连）
- UNO D12 -> HC-05 RXD（需分压到 3.3V）
- D5/D9 等数字引脚控制 LED（按原书接线）

> 注意：HC-05 RX 侧是 3.3V 逻辑，Arduino TX 的 5V 需分压。

#### 6.1.2 B4R 代码（Arduino UNO）

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private SoftwareSerial1 As SoftwareSerial
   Private astream As AsyncStreams
   Private YellowLED As Pin
   Private Timer1 As Timer
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   YellowLED.Initialize(5, YellowLED.MODE_OUTPUT)
   SoftwareSerial1.Initialize(9600, 11, 12) 'RX, TX
   astream.Initialize(SoftwareSerial1.Stream, "astream_NewData", Null)
   Timer1.Initialize("timer1_Tick", 1000)
   Timer1.Enabled = True
End Sub

Sub Timer1_Tick
   astream.Write("Millis here: ".GetBytes)
   astream.Write(NumberFormat(Millis, 0, 0).GetBytes)
   astream.Write(Array As Byte(10)) 'end of line
End Sub

Sub AStream_NewData (Buffer() As Byte)
   Dim value As Boolean = Buffer(0) = 1
   YellowLED.DigitalWrite(value)
End Sub
```

#### 6.1.3 B4A 代码（Android）

Android 端使用 Serial/AsyncStreams 与 HC-05 配对连接（首次配对常用 PIN `1234`），发送开关命令并显示 Arduino 回传消息。

```b4x
Public Sub SetState
   tbtLED.Enabled = Starter.connected
   btnConnect.Enabled = Not(Starter.connected)
   ProgressBar1.Visible = Starter.connecting
End Sub

Public Sub MessageFromDevice(msg As String)
   lblMessage.Text = msg
End Sub

Sub tbtLED_CheckedChange(Checked As Boolean)
   Dim b As Byte
   If Checked = True Then b = 1 Else b = 0
   CallSub2(Starter, "SendMessage", Array As Byte(b))
End Sub
```

### 6.2 HC05LightDimmer

在 LED 开关基础上增加 PWM 调光控制（通过蓝牙发送亮度值）。

### 6.3 HC05DataLogger.b4r

通过蓝牙将 Arduino 端电位器数据发送到 Android 端（示例每 100ms 发送一次）。

#### B4R 端

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private SoftwareSerial1 As SoftwareSerial
   Private astream As AsyncStreams
   Private Timer1 As Timer
   Private pinData, pinLED As Pin
   Private Send As Boolean
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   SoftwareSerial1.Initialize(9600, 11, 12)
   astream.Initialize(SoftwareSerial1.Stream, "astream_NewData", Null)
   pinData.Initialize(pinData.A1, pinData.MODE_INPUT)
   pinLED.Initialize(5, pinLED.MODE_OUTPUT)
   Timer1.Initialize("Timer1_Tick", 100)
End Sub

Private Sub Timer1_Tick
   astream.Write(NumberFormat(pinData.AnalogRead, 0, 0).GetBytes)
   astream.Write(Array As Byte(10))
End Sub

Private Sub AStream_NewData (Buffer() As Byte)
   Send = Buffer(0) = 1
   pinLED.DigitalWrite(Send)
   Timer1.Enabled = Send
End Sub
```

#### B4A 端（关键逻辑）

```b4x
Public Sub MessageFromDevice(msg As String)
   Dim Val As Double = msg
   Value = 5 * Val / 1024
   lblMessage.Text = NumberFormat(Value, 0, 2)
   DrawValue
End Sub

Sub tbtLED_CheckedChange(Checked As Boolean)
   Dim b As Byte
   If Checked = True Then b = 1 Else b = 0
   CallSub2(Starter, "SendMessage", Array As Byte(b))
End Sub
```

Android 端接收 Arduino 发送的数值字符串，换算为电压并绘制曲线。

### 6.4 HC-05 DCMotor

通过 Android（B4A）经 HC-05 控制直流电机（L293D）：开关、方向、速度。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private SoftwareSerial1 As SoftwareSerial
   Private astream As AsyncStreams
   Private MotorDirection1, MotorDirection2, MotorSpeed As Pin
   Private Speed As UInt
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   MotorDirection1.Initialize(4, MotorDirection1.MODE_OUTPUT)
   MotorDirection2.Initialize(5, MotorDirection2.MODE_OUTPUT)
   MotorSpeed.Initialize(3, MotorSpeed.MODE_OUTPUT)
   SoftwareSerial1.Initialize(9600, 11, 12)
   astream.Initialize(SoftwareSerial1.Stream, "astream_NewData", Null)
End Sub
```

通信协议（2 字节：索引 + 值）：

```b4x
Sub AStream_NewData (Buffer() As Byte)
   Select Buffer(0)
      Case 0 'motor On / Off
         If Buffer(1) = 0 Then
            MotorSpeed.DigitalWrite(False)
         Else
            MotorSpeed.DigitalWrite(True)
         End If
      Case 1 'motor direction
         If Buffer(1) = 0 Then
            MotorDirection1.DigitalWrite(True)
            MotorDirection2.DigitalWrite(False)
         Else
            MotorDirection1.DigitalWrite(False)
            MotorDirection2.DigitalWrite(True)
         End If
      Case 2 'motor speed
         Speed = Buffer(1)
         MotorSpeed.AnalogWrite(Speed)
   End Select
End Sub
```

B4A 端发送示例：

```b4x
CallSub2(Starter, "SendMessage", Array As Byte(MsgMotorOnOff, b))
```

## 7 HC-SR04 超声波测距传感器

### 7.1 HC-SR04 简单演示项目

通过触发/回波引脚测量距离。

典型接线（UNO）：
- HC-SR04 `Vcc` -> 5V，`GND` -> GND
- UNO `D4` -> `Trig`
- UNO `D5` -> `Echo`
- UNO `D8` -> LED（经 220Ω 到 GND）
- UNO `A5` -> 按钮（另一端接 GND，用于开始/停止测量）

代码思路：向 Trig 发送短脉冲，读取 Echo 高电平持续时间并换算为距离（cm）。

```b4x
' 典型思路：Trig 发脉冲，测 Echo 高电平时间，再换算距离
```

## 8 ESP8266 / WeMos D1 R2

ESP8266（如 WeMos D1 R2）是带 WiFi 的微控制器板，适合 IoT 项目。WeMos D1 R2 采用 Arduino UNO 外形，很多 UNO 接线思路可复用，但**引脚映射不同**。

相关库/类型（按原文）：
- `rESP8266`：包含 `ESP8266`（如重启板卡）和 `D1Pins`（WeMos 引脚映射）。
- `rESP8266WiFi`：`ESP8266WiFi`、`WiFiSocket`、`WiFiServerSocket`、`WiFiUDP`（用法与 Ethernet 类似）。

### 8.1 引脚分配差异（Arduino Uno -> WeMos）

使用 WeMos/ESP8266 时必须按实际板卡引脚映射接线与配置（不要直接套用 UNO 的 Dn 编号假设）。

### 8.2 配置

- 在 Arduino/B4R 环境中安装 ESP8266 板卡支持包。
- 在 B4R 中选择正确的开发板（WeMos D1 R2 / ESP8266 对应项）与串口。
- 连接 USB 后编译下载。

### 8.3 ESD_LEDGreen.b4r

ESP8266 板上的 LED 控制示例（验证板卡、引脚与下载配置）。注意 WeMos 为 3.3V，LED 限流电阻取值与 UNO 示例不同（原书示例使用 150Ω）。

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private pinButton As Pin
   Private pinLEDGreen As Pin
   Private LightOn = False As Boolean
   Private ESPins As D1Pins
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   pinButton.Initialize(ESPins.D4, pinButton.MODE_INPUT_PULLUP)
   pinButton.AddListener("pinButton_StateChanged")
   pinLEDGreen.Initialize(ESPins.D5, pinLEDGreen.MODE_OUTPUT)
End Sub

Private Sub pinButton_StateChanged (State As Boolean)
   If State = False Then
      LightOn = Not(LightOn)
      pinLEDGreen.DigitalWrite(LightOn)
   End If
End Sub
```

### 8.4 WiFi 远程配置

原书该小节在当前版本中为空（`Empty.`），可结合 `rESP8266WiFi` 示例实现远程配置。

## 9 FAQ

### 9.1 “Please save project first” 消息
先保存项目再编译/运行。

### 9.2 “Are you missing a library reference” 消息
检查 Libraries Manager 中是否勾选了所需库。

### 9.3 如何加载/更新库
下载库后放入附加库文件夹，并在 IDE 中刷新/勾选。

### 9.4 如何将长行拆分为多行

在行尾使用空格 + 下划线 `_`：

```b4x
pinButton.Initialize(pinButton.A5, pinButton.MODE_INPUT_PULLUP) _
'Using the internal pull up resistor to prevent the pin from floating.
```

### 9.5 “Process has timeout” 消息

可在 `Tools > IDE Options > Configure Process Timeout` 中调整超时时间；同时检查端口、驱动和开发板连接。

### 9.6 如何向 Sub 传递数组

可传递数组（包括多维数组），需在参数中指定维度：

```b4x
Private one(1), two(1,2), three(1,2,3) As String

Sub Test(a() As String, b(,) As String, c(,,) As String) As String(,)
   ' ...
End Sub
```

### 9.7 Select True / Case 技巧

```b4x
i = 10
Select True
   Case (i < 9)
      Log("False")
   Case (i = 10)
      Log("True")
End Select
```

## 10 术语表

### 10.1 电学基础

电压、电流、电阻、接地、VCC/GND 等基本概念。

### 10.2 PWM（脉宽调制）

PWM 通过改变高电平占空比来模拟不同输出功率，常用于调光和电机调速。


## 附录：原文截图（按页补充）
以下为原书对应页面截图，供对照阅读（后续校订可逐步移动到对应章节）。

### 第 1 页
![第 1 页截图](images/img-001-000.png)

### 第 7 页
![第 7 页截图](images/img-007-002.png)
![第 7 页截图](images/img-007-004.png)
![第 7 页截图](images/img-007-006.png)
![第 7 页截图](images/img-007-007.png)
![第 7 页截图](images/img-007-009.png)
![第 7 页截图](images/img-007-011.png)
![第 7 页截图](images/img-007-013.png)
![第 7 页截图](images/img-007-015.png)
![第 7 页截图](images/img-007-017.png)

### 第 23 页
![第 23 页截图](images/img-023-019.png)

### 第 24 页
![第 24 页截图](images/img-024-020.png)

### 第 28 页
![第 28 页截图](images/img-028-021.png)

### 第 29 页
![第 29 页截图](images/img-029-022.png)

### 第 30 页
![第 30 页截图](images/img-030-023.png)

### 第 32 页
![第 32 页截图](images/img-032-024.png)

### 第 33 页
![第 33 页截图](images/img-033-025.png)

### 第 35 页
![第 35 页截图](images/img-035-026.png)

### 第 38 页
![第 38 页截图](images/img-038-027.png)

### 第 41 页
![第 41 页截图](images/img-041-028.png)

### 第 45 页
![第 45 页截图](images/img-045-029.png)

### 第 48 页
![第 48 页截图](images/img-048-030.png)

### 第 51 页
![第 51 页截图](images/img-051-031.png)
![第 51 页截图](images/img-051-033.png)
![第 51 页截图](images/img-051-037.png)

### 第 52 页
![第 52 页截图](images/img-052-039.png)

### 第 55 页
![第 55 页截图](images/img-055-040.png)
![第 55 页截图](images/img-055-042.png)
![第 55 页截图](images/img-055-044.png)

### 第 56 页
![第 56 页截图](images/img-056-048.png)

### 第 59 页
![第 59 页截图](images/img-059-049.png)

### 第 63 页
![第 63 页截图](images/img-063-050.png)
![第 63 页截图](images/img-063-051.png)

### 第 65 页
![第 65 页截图](images/img-065-052.png)
![第 65 页截图](images/img-065-053.png)

### 第 66 页
![第 66 页截图](images/img-066-054.png)

### 第 67 页
![第 67 页截图](images/img-067-055.png)
![第 67 页截图](images/img-067-056.png)

### 第 69 页
![第 69 页截图](images/img-069-057.png)

### 第 71 页
![第 71 页截图](images/img-071-058.png)

### 第 72 页
![第 72 页截图](images/img-072-059.png)

### 第 77 页
![第 77 页截图](images/img-077-060.png)

### 第 78 页
![第 78 页截图](images/img-078-061.png)
![第 78 页截图](images/img-078-062.png)
![第 78 页截图](images/img-078-063.png)

### 第 79 页
![第 79 页截图](images/img-079-064.png)
![第 79 页截图](images/img-079-070.png)
![第 79 页截图](images/img-079-076.png)

### 第 83 页
![第 83 页截图](images/img-083-077.png)

### 第 84 页
![第 84 页截图](images/img-084-078.png)

### 第 86 页
![第 86 页截图](images/img-086-079.png)

### 第 87 页
![第 87 页截图](images/img-087-080.png)

### 第 91 页
![第 91 页截图](images/img-091-081.png)
![第 91 页截图](images/img-091-082.png)

### 第 92 页
![第 92 页截图](images/img-092-083.png)

### 第 95 页
![第 95 页截图](images/img-095-084.png)

### 第 96 页
![第 96 页截图](images/img-096-085.png)

### 第 98 页
![第 98 页截图](images/img-098-086.png)
![第 98 页截图](images/img-098-087.png)
![第 98 页截图](images/img-098-089.png)
![第 98 页截图](images/img-098-091.png)
![第 98 页截图](images/img-098-093.png)
![第 98 页截图](images/img-098-095.png)

### 第 99 页
![第 99 页截图](images/img-099-099.png)
![第 99 页截图](images/img-099-100.png)
![第 99 页截图](images/img-099-101.png)
![第 99 页截图](images/img-099-102.png)
![第 99 页截图](images/img-099-103.png)
![第 99 页截图](images/img-099-104.png)

### 第 100 页
![第 100 页截图](images/img-100-105.png)
![第 100 页截图](images/img-100-106.png)

### 第 101 页
![第 101 页截图](images/img-101-108.png)
![第 101 页截图](images/img-101-109.png)
![第 101 页截图](images/img-101-110.png)

### 第 103 页
![第 103 页截图](images/img-103-111.png)

### 第 106 页
![第 106 页截图](images/img-106-112.png)
![第 106 页截图](images/img-106-113.png)
![第 106 页截图](images/img-106-114.png)

### 第 107 页
![第 107 页截图](images/img-107-115.png)

### 第 108 页
![第 108 页截图](images/img-108-116.png)
![第 108 页截图](images/img-108-117.png)

### 第 110 页
![第 110 页截图](images/img-110-118.png)

