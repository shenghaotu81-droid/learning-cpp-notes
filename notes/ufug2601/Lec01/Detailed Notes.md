---
layout: default
title: Lec01 Detailed Notes
parent: Lec01
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

# UFUG2601 Lec01 — 导论与第一个 C++ 程序｜Detail Notes

## UFUG2601 Lec01 — 导论与第一个 C++ 程序

### Detailed Notes / Learning Record

> **用途**：把「为什么要学、程序怎么跑、C++ 是什么、第一个程序怎么写、出错怎么查」这条主线一次讲透；以后忘了可以回来恢复「为什么」。
> 
> 
> **主线**：AI 时代的编程 → 计算机与程序 → C++ 的语言特性 → 开发环境 → Hello World → 调试 → 一个更完整的例子。
> 
> **标记**：`[Course Core]` 本讲正式内容；`[Preview]` 老师提到、后续才展开；`[Supplement]` 为理解而补的背景。
> 

## 1. AI 已经会写代码了，为什么还要学编程？

这是本讲最核心的动机问题。老师的回答不是「AI 不行」，而是：**AI 能生成代码，但不能替你定义“正确”，也不能替你承担责任**。

### 1.1 Vibe coding 是什么

> Vibe coding 是一种主要通过自然语言与 AI 交互来创建软件的方式，编写者把注意力放在「我想要什么」，而不是生成出来的代码本身。
> 

它适合：快速探索想法、搭小原型、生成重复代码、学习陌生 API、做个人小工具。**但 AI-assisted programming 不等于 vibe coding**：你仍然可以借助 AI，同时认真读、改、验证代码。

### 1.2 「能跑」不等于「正确」

一个程序可以**语法正确、能编译、能运行，但结果是错的**。本讲给了一个很典型的例子：

```cpp
int maxTemperature = 0;
for (int i = 0; i < n; i++) {
    int temperature;
    cin >> temperature;
    if (temperature > maxTemperature)
        maxTemperature = temperature;
}
cout << maxTemperature;
```

如果输入全是负数，比如 `-5 -2 -8`，程序会输出 `0`——因为 `maxTemperature` 的初始值 0 已经比所有输入都大。程序没有崩溃，也没有编译错误，但它**错了**。

> **Mental Model**：程序是否正确，取决于「你对“正确”的定义」是否被写进了代码和测试；编译器只检查语法，不检查你的意图。
> 

### 1.3 学编程到底在学什么

在 AI 时代，编程知识仍然决定你能不能：

| 能力 | 具体表现 |
| --- | --- |
| **Specify** | 把「想要什么」表达成明确、可执行的要求 |
| **Read** | 读懂人写的或 AI 写的代码 |
| **Reason** | 预测程序会怎样运行、边界在哪里 |
| **Verify** | 设计测试，发现隐藏错误 |
| **Improve** | 让程序更快、更安全、更易维护 |

老师的底线是一句话：**Never submit code that you cannot explain.** 你不能解释的代码，不要交。

> **Rule**：Think first → Ask precisely → Inspect the code → Test it → Explain it → Improve it.
> 

## 2. 程序是怎样在计算机上跑起来的？

### 2.1 计算机的三个部分

从执行程序的角度看，计算机可以拆成三块：

- **CPU（处理器）**：真正执行指令的地方，内部有控制单元、ALU（算术逻辑单元）和寄存器/缓存；
- **内存**：存放程序指令和数据；
- **I/O 设备**：键盘、鼠标、麦克风、显示器、打印机、网络等。

三部分通过**系统总线**连接。一个程序要运行，必须先被装入内存，再由 CPU 取指执行。

### 2.2 冯·诺依曼模型：存储程序

现代计算机沿用**冯·诺依曼架构**，核心思想是「**存储程序**」：程序指令和数据都存在同一套内存里。

CPU 反复执行一个循环：

```
Fetch（取指） → Decode（译码） → Execute（执行） → Store（写回）
```

- **Fetch**：控制单元从内存取出下一条指令；
- **Decode**：解释这条指令要做什么；
- **Execute**：ALU 做算术/比较，或由控制单元协调其他部件；
- **Store**：把结果写回内存或送到输出设备。

这个循环每秒重复数十亿次。你写的 C++ 代码，最终会被翻译成这个循环能处理的机器指令。

### 2.3 编译型语言与解释型语言

|  | 编译型（C、C++） | 解释型（Python、JavaScript） |
| --- | --- | --- |
| 执行方式 | 先整体编译成目标机器的可执行文件，再运行 | 解释器逐行读取并执行 |
| 性能 | 通常更快 | 通常较慢 |
| 平台 | 与目标平台相关 | 通常跨平台 |
| 额外步骤 | 需要编译时间 | 不需要单独编译 |

C++ 的典型流程是：

```
源代码（.cpp）
   ↓ 编译器
目标机器的可执行文件
   ↓ 操作系统加载
运行
```

> **Important**：编译不是「检查一下语法」，而是把整份源代码翻译成机器能执行的指令；编译通过只说明语法和类型层面没问题，不说明逻辑正确。
> 

## 3. 为什么是 C++？

### 3.1 从 C 到 C++：更强的模块化

C 已经支持函数、头文件、分离编译，但很多模块边界仍要靠约定维护；项目规模变大后，复用和扩展会变难。C++ 在此基础上加入**类与清晰接口**，让组件可以独立开发、复用、扩展、组合，同时保留 C 的系统级效率。

### 3.2 面向对象：把「数据 + 行为」绑在一起

C++ 的 OOP 特性包括：

- **封装**：把外部接口（方法）与内部实现分开；
- **组合**：一个对象由其他对象组成，例如矩形由两个点、长、宽组成；
- **继承**：在共同基类上扩展出不同子类型，例如 Figure → Rectangle / Triangle / Circle；
- **多态**：同一接口，对不同类型执行不同行为。

```cpp
void moveAndDraw(Figure& f, int x, int y) {
    f.move(x, y);
    f.draw();
}
```

同一份 `moveAndDraw` 可以接收不同的图形对象；调用哪个 `move`/`draw` 由对象的实际类型决定。

### 3.3 其他重要特性

- **运算符重载**：让 `+` 等运算符对自定义类型有新的行为；
- **模板**：让函数/类对多种类型工作，例如 `vector<T>`；
- **异常处理**：结构化管理运行时错误；
- **命名空间**：给模块独立的命名空间，避免名字冲突。

### 3.4 系统级能力

C++ 还保留了对底层的控制：按位操作、按引用传参（零拷贝）、自定义内存管理、重载 `new/delete` 等。这使它在嵌入式、机器人、游戏引擎、高性能计算、浏览器/数据库/AI 基础设施中长期占有一席之地。

> **Mental Model**：C++ 的设计目标不是「更高级」，而是**在保留底层控制的同时，提供大规模软件需要的抽象**。
> 

### 3.5 编程语言的演进：为什么需要高级语言

最早的程序直接写成**机器语言**：一串二进制位，每一位都对应处理器的一条具体指令。它有几个硬伤：

- **冗长且易错**：一个 bit 写错，整条指令就变了；
- **依赖处理器**：x86、ARM、RISC-V 的指令集不同，机器码不能直接跨平台；
- **难以阅读**：人几乎无法从 0/1 里看出程序意图。

后来出现了**汇编语言**：用助记符和符号代替二进制编码，可读性提高，但仍然**与处理器绑定**，换架构就要重写。

再往后是**高级语言**：Fortran（1957）、C（1972）、C++（1983）、Haskell（1990）、Python（1991）、Java（1995）、PHP/JavaScript（1995）、C#（2000）等。高级语言的特点是：

- 更接近人的表达方式；
- **不依赖具体硬件**（由编译器/解释器负责翻译）；
- 同一份源代码可以在不同平台上重新编译运行。

```cpp
// C
printf("Hello, World!\n");

// C++
std::cout << "Hello, World!\n";

// Python
print("Hello, world!")
```

> **Mental Model**：语言越高级，人写起来越轻松，但「翻译成机器指令」的责任就从人转移给了编译器/解释器；理解这层翻译，才能理解性能与平台差异。
> 

## 4. 开发环境与「写—编—跑」

### 4.1 两种工作方式

1. **编辑器 + 编译器**（如 VS Code + g++/clang++）：
    - 优点：灵活、可定制；
    - 缺点：需要自己配置编译器和插件。
2. **集成开发环境（IDE）**（Visual Studio、CLion、Xcode）：
    - 优点：开箱即用，集编辑、编译、调试于一体；
    - 缺点：体积大、绑定语言/平台。

Windows 上推荐 VS Code + WSL2 或 Visual Studio；macOS 推荐 VS Code 或 CLion；Linux 推荐 VS Code。核心不是「用哪个编辑器」，而是**机器上要有可用的 C++ 编译器**。

### 4.2 编译器的安装

- Windows：安装 MinGW 并把 `bin` 加入 `PATH`，或安装 WSL 后在 Linux 里装 `g++`；
- macOS：`xcode-select --install`（实际是 clang），或 `brew install gcc`；
- Linux：`g++`/`clang++`。

### 4.3 最小工作流

```
1. 写源代码并保存（例如 hello.cpp）
2. 编译：g++ hello.cpp -o hello
3. 运行：./hello（Windows 下 hello.exe）
```

编辑器只负责「写」；编译器负责「翻译」；操作系统负责「加载并执行」。三者是分离的。

## 5. 第一个程序：Hello World 逐行拆

```cpp
// my first program in C++
#include <iostream>

int main() {
    std::cout << "Hello World!";
    return 0;
}
```

### 5.1 `#include <iostream>`

`#include` 是预处理指令：把 `iostream` 这个**头文件**的内容引入当前文件。`iostream` 是标准库中负责输入/输出的部分，`std::cout`、`std::cin`、`std::endl` 都来自这里。

头文件不是「运行代码」，而是把别人已经写好的**声明**带进来，让编译器知道这些名字存在。

### 5.2 `int main()`

`main` 是程序的**入口点**：操作系统加载程序后，从 `main` 开始执行。

- `int` 是返回类型：`main` 要返回一个整数给运行环境；
- `()` 是形参列表，这里为空；
- `{ ... }` 是函数体。

### 5.3 `return 0;`

`return 0;` 表示程序正常结束，并把状态码 `0` 返回给操作系统。非 0 通常表示异常退出。

### 5.4 `std::cout << "Hello World!";`

- `std::cout`：标准输出对象（通常是终端/控制台）；
- `<<`：输出运算符，把右边的值「插入」到输出流；
- `"Hello World!"`：字符串字面量（string literal）；
- 末尾 `;`：语句结束。

`std::` 表示 `cout` 属于标准库命名空间 `std`。课程代码优先显式写 `std::`，而不是 `using namespace std;`，这样名字来源清楚，也避免大型项目中的命名冲突。

### 5.5 常见编译/运行错误

| 现象 | 常见原因 |
| --- | --- |
| `undefined reference to main` | 没有 `main`，或拼错 |
| `iostream: No such file` | 环境/编译器没装好 |
| 中文标点导致编译错误 | 用了全角 `；`、`（`、`”` 等 |
| 输出不是预期 | 逻辑或输入格式问题，不是编译问题 |

> **OJ Warning**：代码里的标点必须是**半角**。全角分号、全角括号、中文引号在编译器看来都是非法字符。
> 

### 5.6 从源码到可执行文件（补充）

`[Supplement]` 这一段是为了解释「编译」到底做了什么；课程里只需要知道流程，不要求背每一步。

```
hello.cpp
  ↓ 预处理：展开 #include、处理宏
hello.i
  ↓ 编译：翻译成汇编
hello.s
  ↓ 汇编：翻译成机器指令（目标文件）
hello.o
  ↓ 链接：把标准库等目标文件拼起来
hello.exe / a.out
```

- **预处理**：`#include` 在这一步被替换成头文件内容；
- **编译**：C++ 代码 → 汇编；
- **汇编**：汇编 → 目标文件；
- **链接**：把 `main` 引用的 `std::cout` 等符号和标准库实现连接起来。

这解释了为什么「漏了 `#include <iostream>`」会在编译期报找不到 `std::cout`，以及为什么「函数只有声明没有定义」会在链接期报 `undefined reference`——它们发生在不同阶段。

## 6. 调试：从「能跑」到「知道为什么错」

### 6.1 一个整数除法的坑

```cpp
#include <iostream>
int main() {
    std::cout << 1 / (1 + 1) << std::endl;
    return 0;
}
```

输出是 `0`，不是 `0.5`。原因：`1` 和 `1 + 1` 都是 `int`，**整数除法会截断小数部分**。

```cpp
std::cout << 1.0 / (1 + 1);   // 0.5
```

把其中一个操作数变成 `double`，除法才会按浮点规则执行。

> **Rule**：C++ 的运算符根据**操作数类型**决定行为；`int / int` 永远是整数除法。
> 

### 6.2 调试的四步

1. **Reproduce**：构造一个最小、可重复的失败用例；
2. **Diagnosis**：提出假设，做实验，观察结果；
3. **Repair**：修改代码；
4. **Reflect**：总结为什么会犯这个错。

「最小复现」非常关键：把问题缩到不能再小，你才能确定是哪一个操作、哪一种类型导致的。

### 6.3 声明与定义

```cpp
extern int a;                          // 声明变量 a，不分配存储
struct tagExample { int a; int b; };   // 声明一个结构体类型
int myFunc(int a, int b);              // 声明函数

int a;                                 // 定义变量
int b = 0;                             // 定义并初始化
int myFunc(int a, int b) { return a + b; }  // 定义函数
struct tagExample example;             // 定义结构体对象
```

- **声明**：告诉编译器「这个名字存在，类型是什么」；
- **定义**：真正分配存储、给出实现。

`#include <iostream>` 引入的是标准库的声明；链接时再去找到对应的定义。

### 6.4 常见编译错误与警告

| 报错/警告 | 含义 | 处理 |
| --- | --- | --- |
| `expected ';' before ...` | 上一条语句漏了分号 | 补 `;` |
| `'cout' was not declared` | 没包含 `<iostream>` 或没写 `std::` | 加头文件/命名空间 |
| `undefined reference to ...` | 只有声明，没有定义 | 补实现或链接对应库 |
| `'x' was not declared in this scope` | 变量作用域外使用/拼错 | 检查作用域与拼写 |
| `warning: comparison of integer expressions of different signedness` | 有符号/无符号混用 | 改类型或显式转换 |
| `stray '\357' in program` 之类 | 混入全角字符 | 改成半角 |

> **Rule**：编译错误从**第一条**开始看；后面的错误经常是第一条的连锁反应。警告不要忽略，它常常指向真正的边界 bug。
> 

## 7. 一个更完整的例子：输入、计算、输出

```cpp
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::cout << "Please input your name:" << std::endl;
    std::cin >> name;

    std::cout << "Please input two integers:" << std::endl;
    int a, b;
    std::cin >> a >> b;

    int c = a + b;
    std::cout << "Hi, " << name << ",";
    std::cout << "the sum of these two integers is: " << c << std::endl;
    return 0;
}
```

这段代码体现了程序的基本结构：

1. **定义变量**：`std::string name;`、`int a, b;`；
2. **输入**：`std::cin >> name;`、`std::cin >> a >> b;`；
3. **计算**：`int c = a + b;`；
4. **输出**：`std::cout << ...`；
5. **返回**：`return 0;`。

`>>` 是输入运算符，`<<` 是输出运算符；方向不同，含义也不同。`std::endl` 输出换行并刷新缓冲区。

### 7.1 运行时的输入输出

一次运行可能像这样：

```
Please input your name:
Alice
Please input two integers:
3 5
Hi, Alice,the sum of these two integers is: 8
```

注意几个细节：

- `std::cin >> name;` 读到空白字符就停，所以名字里带空格只会读入第一段；
- `std::cin >> a >> b;` 可以连续读两个整数，输入之间用空格或换行分隔都可以；
- 如果输入的不是整数（例如 `a`），`cin` 会进入失败状态，后续读取都会失败——这是后面要学的输入校验问题；
- 输出里没有自动空格，`"Hi, "` 和 `name` 之间的空格需要自己写。

> **Important**：程序 = 输入 → 处理 → 输出。在 OJ 上，**输出格式与输入边界**和算法同样重要。
> 

## 8. 考场速查

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| 程序结构 | 找出 `main`、头文件、语句 | 漏分号、全角标点 |
| 编译 vs 解释 | 判断语言类型/执行方式 | 把「编译通过」当成「逻辑正确」 |
| 整数除法 | 手算表达式结果 | `1/2` 得 0，不是 0.5 |
| 变量初始化 | 找 bug | 最大值初值 0 遇到全负数 |
| 声明 vs 定义 | 判断哪行是定义 | `extern` 只是声明 |
| 输入输出 | 读程序写输出 | `>>`/`<<` 方向、`endl` 作用 |
| 调试 | 设计最小复现 | 不构造边界用例 |

### 术语表

| 英文 | 中文 |
| --- | --- |
| source code | 源代码 |
| compile | 编译 |
| executable | 可执行文件 |
| interpreter | 解释器 |
| entry point | 入口点 |
| header file | 头文件 |
| namespace | 命名空间 |
| integer division | 整数除法 |
| declaration / definition | 声明 / 定义 |
| debug | 调试 |

> **下一讲**：C++ Basics —— Syntax、Data Types、Variables、Operators。
>