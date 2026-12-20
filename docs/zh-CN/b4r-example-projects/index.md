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

读取按钮状态并控制 LED/日志输出。

#### 4.1.1 接线图

（见原书示意图/源码项目。）

#### 4.1.2 代码

```b4x
Sub Process_Globals
   Public Serial1 As Serial
   Private btn As Pin
   Private led As Pin
   Private btnState As Boolean
End Sub

Private Sub AppStart
   Serial1.Initialize(115200)
   Log("AppStart")
   btn.Initialize(btn.A0, btn.MODE_INPUT_PULLUP)
   led.Initialize(13, led.MODE_OUTPUT)
   AddLooper("CheckButton")
End Sub

Private Sub CheckButton
   Dim s As Boolean = Not(btn.DigitalRead) ' pullup
   If s <> btnState Then
      btnState = s
      led.DigitalWrite(btnState)
      Log("State: ", btnState)
   End If
   Delay(50)
End Sub
```

（示例代码按原书项目结构整理；具体引脚以实际接线为准。）

### 4.2 LedGreen.b4r

控制绿色 LED 点亮/熄灭。

### 4.3 LedGreenNoSwitchBounce.b4r

处理按钮抖动（debounce），避免一次按键触发多次。

## 5 更高级的 Arduino UNO 程序

本章包含多个硬件示例项目：

### 5.1 TrafficLight.b4r
交通灯控制（红/黄/绿 LED 时序）。

### 5.2 LightDimmer.b4r
使用 PWM 调节亮度。

### 5.3 DCMotor.b4r
直流电机基本控制。

### 5.4 DCMotorHBridge.b4r
使用 H 桥控制电机方向与速度。

### 5.5 ServoMotor.b4r
舵机控制。

### 5.6 PulseWidthModulation.b4r
PWM 脉宽调制示例。

### 5.7 PulsePeriodModulation.b4r
脉冲周期调制示例。

### 5.8 DCMotor slow motion
电机慢动作/细步控制。

### 5.9 LCDDisplay.b4r
LCD 显示示例。

### 5.10 PulseWidthMeter
脉宽测量。

### 5.11 ObjectArrays.b4r
对象数组示例。

## 6 HC-05 蓝牙

HC-05 模块用于 Arduino 与 Android（B4A）之间的蓝牙串口通信。

### 6.1 HC05LedOnOff.b4r
通过蓝牙控制 LED 开关。

#### 6.1.2 代码
- B4R（Arduino）端：接收命令并控制引脚
- B4A（Android）端：发送命令

### 6.2 HC05LightDimmer
通过蓝牙调节亮度（PWM）。

### 6.3 HC05DataLogger.b4r
通过蓝牙传输/记录数据。

### 6.4 HC-05 DCMotor
通过蓝牙控制直流电机。

## 7 HC-SR04 超声波测距传感器

### 7.1 HC-SR04 简单演示项目

通过触发/回波引脚测量距离。

```b4x
' 典型思路：Trig 发脉冲，测 Echo 高电平时间，再换算距离
```

## 8 ESP8266 / WeMos D1 R2

### 8.1 引脚分配差异（Arduino Uno -> WeMos）

WeMos D1 R2 的引脚编号与 Arduino UNO 不完全一致，需要按开发板映射。

### 8.2 配置

在 B4R 中选择正确的开发板与端口，安装 ESP8266 支持包。

### 8.3 ESD_LEDGreen.b4r

ESP8266 板上的 LED 控制示例。

### 8.4 WiFi 远程配置

可通过 WiFi 进行远程控制/配置（按示例项目实现）。

## 9 FAQ

### 9.1 “Please save project first” 消息
先保存项目再编译/运行。

### 9.2 “Are you missing a library reference” 消息
检查 Libraries Manager 中是否勾选了所需库。

### 9.3 如何加载/更新库
下载库后放入附加库文件夹，并在 IDE 中刷新/勾选。

### 9.4 如何将长行拆分为多行
使用 B4X 续行语法（按 B4X 语言规则）。

### 9.5 “Process has timeout” 消息
检查端口、驱动、开发板选择和连接。

### 9.6 如何向 Sub 传递数组
按 B4R/B4X 语法传递数组参数（注意类型）。

### 9.7 Select True / Case 技巧

```b4x
Select True
   Case x = 1
      '...
   Case x = 2
      '...
End Select
```

## 10 术语表

### 10.1 电学基础

电压、电流、电阻、接地、VCC/GND 等基本概念。

### 10.2 PWM（脉宽调制）

PWM 通过改变高电平占空比来模拟不同输出功率，常用于调光和电机调速。
