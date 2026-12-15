---
layout: default
title: Lec01 Quick Notes
parent: Lec01
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

# UFUG2601 Lec01 — 导论与第一个 C++ 程序｜Quick Review

## UFUG2601 Lec01 — 导论与第一个 C++ 程序

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：为什么学 → 程序怎么跑 → C++ 是什么 → 环境 → Hello World → 调试 → 一个完整例子。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点 / OJ 高频点。
> 

---

## 1. 一页地图

```
课程导论
├── 
├── 为什么学（AI 时代）
│   ├── vibe coding ≠ AI-assisted programming
│   ├── 「能跑」≠「正确」
│   └── Specify / Read / Reason / Verify / Improve
├── 程序怎么跑
│   ├── CPU + 内存 + I/O（系统总线）
│   ├── 冯·诺依曼：存储程序
│   ├── Fetch → Decode → Execute → Store
│   └── 编译型 vs 解释型
├── C++ 是什么
│   ├── C → C++：模块化更强
│   ├── OOP：封装 / 组合 / 继承 / 多态
│   └── 模板 / 异常 / 命名空间 / 系统级能力
├── 开发环境
│   ├── 编辑器 + 编译器 vs IDE
│   └── 写 → 编译 → 运行
├── Hello World
│   ├── #include <iostream>
│   ├── int main() / return 0
│   └── std::cout << "..."
└── 调试
    ├── 整数除法：1 / (1 + 1) = 0
    ├── Reproduce → Diagnosis → Repair → Reflect
    └── 声明 vs 定义
```

---

## 2. 为什么在 AI 时代还要学编程

AI 可以：根据自然语言生成程序、解释陌生代码、找 bug、快速搭原型。
但 AI **不能替你定义「正确」**，也不能替你负责。

> **Mental Model**：AI 让「写代码」变便宜，但「判断代码是否正确」仍然昂贵。
> 

```cpp
int maxTemperature = 0;
for (int i = 0; i < n; i++) {
    int t;
    cin >> t;
    if (t > maxTemperature) maxTemperature = t;
}
cout << maxTemperature;
```

输入全是负数时输出 `0`——程序能跑，但结果是错的。

> **Rule**：Never submit code that you cannot explain.
> 

---

## 3. 程序怎么跑起来

### 3.1 计算机模型

- **CPU**：控制单元 + ALU + 寄存器/缓存；
- **内存**：存放指令和数据；
- **I/O**：输入/输出设备；
- 三者由**系统总线**连接。

**冯·诺依曼架构**：程序指令和数据存在同一套内存里（stored program）。

```
Fetch → Decode → Execute → Store
```

### 3.2 编译 vs 解释

|  | 编译型（C/C++） | 解释型（Python/JS） |
| --- | --- | --- |
| 执行 | 先编译成可执行文件 | 解释器逐行执行 |
| 性能 | 快 | 慢 |
| 平台 | 依赖目标平台 | 通常跨平台 |

```
hello.cpp → g++ → hello（可执行文件）→ 运行
```

> **Important**：编译通过 ≠ 逻辑正确。
> 

---

## 4. C++ 的关键特性

### 4.1 从 C 到 C++

C 有函数、头文件、分离编译，但大型项目里模块边界靠约定；C++ 用**类与清晰接口**让组件可复用、可扩展、可组合，同时保留系统级效率。

### 4.2 OOP 四件事

| 特性 | 含义 |
| --- | --- |
| 封装 | 外部接口与内部实现分离 |
| 组合 | 对象由其他对象组成 |
| 继承 | 在基类上扩展子类型 |
| 多态 | 同一接口，不同实现 |

```cpp
void moveAndDraw(Figure& f, int x, int y) {
    f.move(x, y);
    f.draw();
}
```

### 4.3 其他

- 运算符重载、模板、异常处理、命名空间；
- 系统级：按位操作、引用传参、自定义内存管理、重载 `new/delete`。

---

## 5. 开发环境

两种方式：

1. **编辑器 + 编译器**（VS Code + g++/clang++）：灵活，要自己配；
2. **IDE**（Visual Studio / CLion / Xcode）：开箱即用，体积大。

最小流程：

```
写源码 → 编译（g++ hello.cpp -o hello）→ 运行（./hello）
```

---

## 6. Hello World 逐行

```cpp
// my first program in C++
#include <iostream>

int main() {
    std::cout << "Hello World!";
    return 0;
}
```

| 部分 | 作用 |
| --- | --- |
| `#include <iostream>` | 引入输入/输出库的声明 |
| `int main()` | 程序入口，返回 `int` |
| `return 0;` | 正常结束，状态码 0 |
| `std::cout` | 标准输出对象 |
| `<<` | 输出运算符 |
| `;` | 语句结束 |

> **OJ Warning**：标点必须半角；全角分号/括号/引号会直接编译失败。
> 

---

## 7. 调试：整数除法

```cpp
std::cout << 1 / (1 + 1);    // 0
std::cout << 1.0 / (1 + 1);  // 0.5
```

`int / int` 是整数除法，小数部分被截断。

### 调试四步

```
Reproduce（最小复现） → Diagnosis（假设+实验） → Repair（修改） → Reflect（总结）
```

### 声明 vs 定义

```cpp
extern int a;                          // 声明
struct tagExample { int a; int b; };   // 声明类型
int myFunc(int a, int b);              // 声明函数

int a;                                 // 定义
int myFunc(int a, int b) { return a + b; }  // 定义
```

- 声明：告诉编译器名字和类型；
- 定义：真正分配存储/给出实现。

---

## 8. 更完整的例子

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

结构：定义变量 → 输入（`cin >>`）→ 计算 → 输出（`cout <<`）→ 返回。

---

## 9. 高频易错速查

| 问题 | 正确做法 |
| --- | --- |
| 全角标点 | 一律半角 |
| `1/2` 想要 0.5 | 写成 `1.0/2` 或 `double` |
| 最大值初值 | 不要无脑设 0，考虑全负数 |
| 编译通过就交 | 还要构造边界用例 |
| 输出格式不符 | OJ 逐字比对，空格/换行都算 |
| 声明当定义 | `extern` 不分配存储 |
| 不会解释代码 | 先读懂，再提交 |