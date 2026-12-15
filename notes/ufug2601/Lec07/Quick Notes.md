---
layout: default
title: Lec07 Quick Notes
parent: Lec07
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

## UFUG2601 Lec07 — Class (Part 2)：移动语义与多文件工程

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed Notes。
**主线**：lvalue/rvalue → `std::move` → 移动构造（+`noexcept`）→ `emplace_back` → 编译四段 → 多文件 → Makefile/CMake。
**保留**：知识骨架、关键机制、易混点、考试高频。
> 

---

## 1. 一页地图

```
Lec07 Class (Part 2)
├─ 运行时：少复制
│   ├─ lvalue / rvalue（判据：能不能取地址）
│   ├─ std::move：只做类型转换，不搬东西
│   ├─ 移动构造：参数 T&&，逐成员处理，源对象变成「有效但未指定」
│   ├─ noexcept：决定 vector 扩容移动还是拷贝
│   └─ emplace_back：在容器里就地构造，少一次「临时+移动」
└─ 构建时：少重编
    ├─ 四段：预处理 → 编译 → 汇编 → 链接
    ├─ 多文件：头文件放声明/类定义，源文件放函数/变量定义
    ├─ include guard：让头文件只生效一次
    ├─ Makefile：target : prerequisites + recipe，按修改时间重建
    └─ CMake：生成 Makefile 的跨平台工具
```

---

## 2. 左右值与 `std::move`

`int a;` 是左值（能取地址、持久、可改）；`a + b`、`Point(3,5)` 是右值（临时、即将消失、不可取地址）。**判据只用一条：能不能 `&`**。右值绑到 `T&&` 上还能延长临时对象的寿命。

`std::move` 是转换器（lvalue → rvalue），**不是搬运工**：

```
foo(3 * 5);        // 调 foo(int&&)
foo(a);            // 调 foo(int&) 或 foo(int)
foo(std::move(a)); // 调 foo(int&&)：告诉它「可抢」
```

> **Important**：搬东西发生在**接手方的移动构造**里，不在 `std::move`。它在机器码层面什么也不做，也不清空源对象。
> 

---

## 3. 移动构造三句话

1. 参数是 `T&&`；
2. 逐成员：能移动的用 `std::move`，`int` 这类直接拷贝；
3. 移动后源对象「有效但未指定」，不要再依赖它的值。

---

## 4. `noexcept` 与 `vector` 扩容（整讲最反直觉的地方）

`vector` 扩容时会把旧元素搬到新内存。搬法有两种，**结果不同**：

- 插入**新元素** → **Move**（`push_back(Point&&)` 接住右值）；
- 扩容搬**旧元素** → 若移动构造没标 `noexcept` → **Copy**。

原因：`vector` 要强异常保证，移动是破坏性的、失败无法回滚；拷贝失败时原对象没被碰。标准只在移动 `noexcept` 时才敢用移动（`move_if_noexcept`）。

> **Rule**：写移动构造就写 `X(X&amp;&amp; other) noexcept`。**写了移动构造却没标 `noexcept`，比不写还差**——不写时隐式移动构造对 `int` 成员反而是 `noexcept` 的。
> 

补充：只写析构 / 拷贝构造 / 拷贝赋值 / 移动赋值，隐式移动构造就没了，`std::move` 静默退化成拷贝；只有 `int` 成员的类，移动和拷贝本来等价。

---

## 5. `emplace_back`：少一次「临时 + 移动」

| 语句 | 结果 |
| --- | --- |
| `push_back(1, 2)` | **编译错**：`push_back` 只收一个参数 |
| `push_back({1, 2})` | 构造临时 + 移动 |
| `push_back(Point{1, 2})` / `push_back(Point(1, 2))` | 显式临时 + 移动 |
| `emplace_back(1, 2)` | **就地构造**，只有构造 |
| `push_back(1)` | 隐式转换出临时 + 移动（`explicit` 会挡住） |
| `emplace_back(1)` | 就地构造 |

`emplace_back` 直接在容器内部的目标位置构造对象；`reserve(10)` 只改 capacity、不改 size、不构造元素；不 reserve 时容量 0→1→2→4→8→16 翻倍。

---

## 6. 编译四段与四个开关

```
源码 --预处理--> 纯 C++ --编译--> 汇编 --汇编--> .o --链接(+库)--> 可执行
```

| 命令 | 停在哪 | 产物 |
| --- | --- | --- |
| `g++ -E` | 预处理后 | 纯 C++ 文本（stdout） |
| `g++ -S` | 编译后 | `.s` 汇编 |
| `g++ -c` | 汇编后 | `.o` 目标文件 |
| `g++ *.o -o exe` | 链接后 | 可执行文件 |

两个必须记住的事实：**`#include` 是文本粘贴**（宏被替换）；**链接器负责把未定义符号的引用换成地址**（`nm` 里的 `U` 就是待填项）。

> **OJ Warning**：`undefined reference` 是**链接期**错误，不是语法错误。查：定义写了没；定义所在的 `.o` 有没有进链接命令。
> 

---

## 7. 多文件与 include guard

- 头文件：常量定义、**类定义**、非成员函数**声明**、全局变量**声明**；
- 源文件：成员函数定义、非成员函数定义、全局变量定义；
- 源文件**包含自己的头文件**（保证声明与定义一致），且**不含 `main`**；
- include guard：`#ifndef PRODUCT_H / #define PRODUCT_H / #endif`；`#pragma once` **非标准但广泛支持**（问「标准写法」答前者）；
- 编译：`g++ -c Product.cpp` → `g++ -c main.cpp` → `g++ main.o Product.o -o main`。拆两步才可能「只重编改过的」。

头文件里写函数定义 → `multiple definition`；写 `int count = 0;` → 同样，应为 `extern` 声明 + 某 `.cpp` 定义。

---

## 8. Makefile 与 CMake

```makefile
all: main
main: main.o Product.o
	g++ main.o Product.o -o main
main.o: main.cpp Product.h
	g++ -c main.cpp
clean:
	rm *.o
	rm main
```

- 机制：**比较 target 与 prerequisites 的修改时间**，新的才重建；
- recipe 缩进**必须 TAB**；`all` 在首位即默认目标；`clean` 是清理目标；
- 坑：头文件没写进依赖 → 改头文件不重编；应加 `.PHONY: clean`。

CMake 不编译，只**生成** Makefile（或 VS 工程、Ninja）：`cmake_minimum_required` / `project` / `set(CMAKE_CXX_STANDARD 17)` / `include_directories` / `add_executable`。

include 顺序：**自己的头 → system headers → 标准库 → 项目其它头**。第一层放自己的头，是为了让这个头文件「自给自足」——缺什么立刻报错。

---

## 9. 高频易错速查

| 主题 | 易错点 | 正确认知 |
| --- | --- | --- |
| `std::move` | 以为它会搬东西 / 源对象变空 | 只做类型转换；源对象「有效但未指定」 |
| 移动构造 | 漏 `noexcept` | 漏了 → `vector` 扩容退化成拷贝 |
| 移动构造 | 忘记 `other.p = nullptr` | 源对象析构会释放已交出的内存 |
| 逐成员 | 对 `int` 也写 `std::move` | 没有移动构造的成员直接拷贝 |
| 移动赋值 | 忘记防自赋值 | `if (this != &other)` |
| `push_back(1, 2)` | 以为是类型错 | 是**参数个数**错，`push_back` 只收一个对象 |
| 扩容 Copy | 以为移动构造没被调用 | 新元素是 Move，**旧元素**是 Copy |
| `reserve` | 以为会构造元素 | 只改 capacity，不构造、不改 size |
| 编译 | 把链接错误当语法错误改 | `undefined reference` 去查定义与 `.o` |
| 头文件 | 在里面写函数定义 | `multiple definition` |
| guard | 以为 `#pragma once` 是标准 | 非标准但广泛支持 |
| Makefile | 用空格缩进 recipe | 必须 TAB |
| Makefile | 忘把 `.h` 写进依赖 | 改头文件不触发重编 |

---