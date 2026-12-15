---
layout: default
title: Lec07 Detailed Notes
parent: Lec07
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

## UFUG2601 Lec07 — Class (Part 2)：移动语义与多文件工程

### Detailed Notes / Learning Record

> **用途**：本讲有两半，前半「对象怎么搬」，后半「代码怎么变成程序」。两半是同一个工程母题的两面——**避免无谓的复制**：运行时避免拷贝对象，构建时避免重编文件。
> 
> 
> **主线**：lvalue/rvalue → `std::move` → 移动构造 → `emplace_back` → 编译四段 → 多文件工程 → Makefile/CMake
> 
> **标记**：`[Course Core]` 课程核心｜`[Preview]` 后续才正式学｜`[Supplement]` 课程材料外补充
> 

---

## 1. 一个类周围为什么要多两个「移动」函数？

六个特殊成员函数排成一列：`Constructor`、`Copy Constructor`、`Assignment Operator`、**`Move Constructor`**、**`Move Assignment Operator`**、`Destructor`。前三个在「类」那一讲已经认识，这讲补的是中间两个。

移动语义是右值引用最重要的应用——通过定义移动构造函数和移动赋值运算符，可以把资源（如动态内存）从一个**右值（或即将销毁的左值）**「移动」到新对象，避免不必要的深拷贝，极大提升性能。

拆开看，这句话里有三个前提：一是存在「资源」（堆内存、字符串缓冲区这类需要额外申请的东西）；二是存在「即将消失的对象」（反正要销毁，资源白送）；三是**搬比复制便宜**。只有三者同时成立，移动才有价值。这也解释了为什么课程材料后面的例子分两类：`Product`（含 `std::string`）用来展示真实收益，`Point`（只有两个 `int`）只用来数构造次数。

## 2. 什么算右值？一条判据就够

左值与右值的判据是三条：左值**能取地址**、在内存里**持久存在**、**可以修改**；右值则是产生**临时对象**的表达式，**即将消失**。例子是 `int a;` 与 `a + b`、`Point(3, 5)`。

三条里最好用的是第一条。`&a` 合法、`&(a + b)` 编译不过——这一条就能把绝大多数情况分清，不用去想「生命周期」这种抽象标准。对照表把判据补齐：

| 特性 | 左值 (Lvalue) | 右值 (Rvalue) |
| --- | --- | --- |
| 核心定义 | 有持久身份 / 内存位置的对象 | 临时的、短暂存在的值 |
| 生命周期 | 超出当前表达式（由作用域决定） | 通常在当前表达式结束后结束 |
| 可否取地址 | 可以（`&x`） | 不可以（`&5` 非法） |
| 常见示例 | 变量名、返回左值引用的函数、字符串字面量 | 字面量（`42`）、临时对象、表达式结果（`a + b`） |
| 可绑定引用 | 左值引用 `T&` | 右值引用 `T&&` |
| 主要用途 | 提供可修改的持久数据 | 初始化、赋值、实现移动语义 |

最后还有一句容易被忽略的话：**用右值引用（`&&`）可以延长它的生命周期**。把临时对象绑到 `T&&` 上，它的寿命被拉到引用的作用域——这是「`const T&` 也能延长临时对象寿命」的移动版，也是移动构造能安全接管临时对象资源的底层理由。

> **Mental Model**：**左值 = 有名字有地址的东西，右值 = 一阵风。** 判据只问一句：「这个表达式我能给它拍张固定照片（取地址）吗？」能，就是左值。
> 

## 3. `std::move` 为什么什么都不搬？

`std::move` 的第一条要点是 `It's sort of a converter from lvalue to rvalue`，第二条紧接着就是 `std::move() doesn't move anything`。老师备注用一句英文把它讲活了：「Hey, you can plunder anything from me!」——你可以随便抢我。

`std::move` 只做**类型转换**：把左值转成右值（严格说是 xvalue），让重载决议去挑 `T&&` 那个版本。看这三行就明白它的全部作用：

```
foo(3 * 5); // 显然调用 foo(int &&a)
int a = 3 * 5;
foo(a); // 选 foo(int&) 或 foo(int)
foo(std::move(a)); // 选 foo(int&&)：告诉 foo「a 的资源可以抢」
```

`std::move()` 不会实际搬任何东西；**搬东西的是接手方的移动构造**，不是 `std::move`。

> **Important**：`std::move` 不产生任何机器指令（编译器视角它只是一个 `static_cast&lt;T&amp;&amp;&gt;`）。它不改变对象、不搬内存、不清空源对象——**它只是把「可抢」这个许可交出去**。抢不抢、怎么抢，全看接收方的移动构造怎么写。
> 

---

## 4. 移动构造怎么写？逐成员「标价」

```cpp
class Product {
public:
    Product(string name, int id) : name(name), id(id) {}
    Product(const Product& other) : name(other.name), id(other.id) {}
    Product(Product&& other) : name(std::move(other.name)), id(other.id) {}
    void print() { cout << name << ", " << id << endl; }
private:
    std::string name;
    int id;
};

int main() {
    Product a("A", 1);
    Product b = a;              // 拷贝构造
    a.print();  b.print();      // A, 1   /  A, 1
    Product c = std::move(b);   // 移动构造
    b.print();  c.print();      // , 1    /  A, 1
}
```

`b.print()` 变成 `, 1`：**`b` 对象本身还在、地址合法，但 `b.name` 里的 "A" 已经被 `c.name` 抢走**。

`std::move` 触发 `std::string` 的移动构造，它把新对象内部指针直接指向原来那块堆内存，源对象指针置空或置成空串。于是 `b.name` 处于 **「有效但未指定」（valid but unspecified）** 状态——对 `std::string` 通常表现为空串。

> **Rule**：尝试对每个成员先标成可抢（`std::move`），再调用它自己的移动构造。
> 

但要判断成员是否真的「可抢」：

- `name` 是 `std::string`，有移动构造 → 走掠夺；
- `id` 是 `int`，没有移动构造 → 只能值拷贝，**不要**写 `std::move`；
- 某个成员拷贝也很便宜时，直接拷贝即可。

真实收益要在「自己管资源」的类上才看得见：

```cpp
class Example {
public:
    Example() { data = new int[10]; }
    ~Example() { delete data; }

    Example(Example&& other) : data(other.data) {
        other.data = nullptr;      // 必须置空，否则源对象析构会重复 delete
    }

    Example(const Example& other) {
        data = new int[10];
        for (int i = 0; i < 10; ++i) data[i] = other.data[i];
    }
private:
    int* data;
};
```

拷贝 = 新开内存 + 循环复制 + 两个对象各自负责析构；移动 = 交指针 + 源指针置 `nullptr`。那个 `other.data = nullptr` 不是可选优化——不置空，源对象析构时会把这块内存 `delete` 掉，接手方手里就是野指针。

| 特性 | 移动构造函数 | 拷贝构造函数 |
| --- | --- | --- |
| 核心目标 | 转移资源所有权 | 复制资源 |
| 参数类型 | 右值引用 `T&&` | 常亮左值引用 `const T&` |
| 性能 | 通常 O(1) | 通常 O(n) |
| 原对象状态 | 资源被移走，有效但未指定 | 保持不变 |
| 适用场景 | 临时对象，或 `std::move` 显式转换的对象 | 需要独立副本的持久对象 |

补充移动赋值（写法与移动构造同构，但要处理自赋值）：

```cpp
Product& operator=(Product&& other) noexcept {
    if (this != &other) {
        name = std::move(other.name);
        id = other.id;
    }
    return *this;
}
```

## 5. `emplace_back` 到底省了哪一次构造？

```cpp
class Point {
public:
    Point(int x = 0, int y = 0) : x(x), y(y) { cout << "Construct!\n"; }
    Point(const Point& o) : x(o.x), y(o.y) { cout << "Copy!\n"; }
    Point(Point&& o) : x(o.x), y(o.y) { cout << "Move!\n"; }
private:
    int x, y;
};
```

```
vec.reserve(10);
vec.push_back(1, 2);        // error
vec.push_back({1, 2});      // con + move
vec.push_back(Point{1, 2}); // con + move
vec.push_back(Point(1, 2)); // con + move
vec.emplace_back(1, 2);     // con
vec.push_back(1);           // con + move
vec.emplace_back(1);        // con
```

| 语句 | 能编过吗 | 发生了什么 |
| --- | --- | --- |
| `vec.reserve(10)` | 能 | 预留容量：capacity 变 10、size 仍 0、不构造元素 |
| `vec.push_back(1, 2)` | 不能 | `push_back` 只接收一个参数 |
| `vec.push_back({1, 2})` | 能 | 构造临时 + 移动进容器 |
| `vec.push_back(Point{1, 2})` | 能 | 显式建临时对象，再移动进容器 |
| `vec.push_back(Point(1, 2))` | 能 | 与上一行语义基本等价 |
| `vec.emplace_back(1, 2)` | 能 | 直接在容器内部目标位置构造，不产生临时对象 |
| `vec.push_back(1)` | 能（有默认参数时） | 隐式转换出临时 Point 再移动；构造是 explicit 则失败 |
| `vec.emplace_back(1)` | 能（同上） | 直接在容器里构造；缺 `Point(int)` 时失败 |

`push_back(1, 2)` 错的根源不是类型，而是**参数个数**：`push_back` 不负责接收 `Point` 的构造参数，它只收一个已经存在的 `Point`。

## 6. 明明有移动构造，`vector` 扩容为什么还是 `Copy!`？

`vector` 有两个量：**size = 当前元素个数；capacity = 不重新分配就能容纳的元素总数**。不 `reserve` 时容量按 0 → 1 → 2 → 4 → 8 → 16 翻倍增长，每次扩容都要新开更大内存、把旧元素搬过去。

扩容时的搬运分两种：

- **插入新元素那一步 → Move**：`push_back` 有 `push_back(Point&&)` 重载，临时对象是右值，调用移动构造；
- **扩容搬旧元素那一步 → Copy**：跟 `push_back` 无关，是 `vector` 内部重新分配时对**存量元素**的操作，Copy 个数等于扩容前已有元素个数。

为什么旧元素不移动？因为 `vector` 扩容要提供强异常保证：搬到一半抛异常，原容器必须完好。移动是**破坏性**的，失败无法回滚；拷贝失败时原对象没被碰，可以安全放弃新内存。所以标准规定只有确认移动**不抛**（`noexcept`），才敢移动，否则退回复制（`move_if_noexcept`）。

> **Rule**：`noexcept` 不是可选的装饰。要写移动构造，就写成 `X(X&amp;&amp; other) noexcept`。写了移动构造却没标 `noexcept`，比不写还差。
> 

补充：不写移动构造时，编译器可能生成隐式移动构造；但一旦用户声明了拷贝构造、拷贝赋值、移动赋值或析构函数，它就不再生成。这解释了 Rule of Five 的现实理由。

---

## 7. `#include` 到底是什么？从源码到可执行的四段

| 步骤 | 定义 | 产物 |
| --- | --- | --- |
| **Preprocessing** | 处理头文件（`#include`）和宏（`#define`），生成「纯」C++ 代码 | 展开后的单个文件 |
| **Compilation** | C++ → 特定处理器的汇编代码（含语法检查） | `.s` 汇编 |
| **Assembler** | 汇编 → 机器码（目标文件） | `.o` |
| **Linking** | 链接多个目标文件，**把未定义符号的引用换成正确地址** | 可执行文件 |

链接那行是整段的核心：**链接器干的事就是「把未定义符号的引用换成正确地址」**。所以「声明了但没定义」这类错误编译阶段看不见——编译单个 `.cpp` 时对上**声明**就够了，谁提供**定义**是链接器才管的事。

课件用三个开关让流水线停在某一步之后：`g++ -E`（预处理）、`g++ -S`（编译，产出 `.s`）、`g++ -c`（汇编，产出 `.o`），最后 `g++ a.o b.o -o exe` 链接。

- **`g++ -E`**：输出带行标记（`# 0 "test.cpp"`），记录内容来自哪个文件的第几行；宏被文本替换，`#include <iostream>` 会把整个头文件粘进来。
- **`g++ -S`**：汇编里有 `.globl main`（声明 main 为全局符号，链接器可见）等；不同平台/处理器的汇编不同。
- **`g++ -c`**：目标文件里未定义符号标记为 `U`，这些就是链接器要填地址的东西。

> **OJ Warning**：看到 `undefined reference` 不要去改那一行代码的语法。那是链接期错误，查两件事：那个符号的定义写了没有；定义所在的 `.cpp`（`.o`）有没有加进链接命令。
> 

## 8. 为什么要拆文件，头文件里到底该放什么？

拆分的硬成本收益：**只重编改过的文件**，而不是整个程序；另外两条是多人分文件并行、代码过长必须模块化。

| 头文件 `product.h` | 源文件 `product.cpp` |
| --- | --- |
| 常量的定义 | 成员函数的定义 |
| 类的定义 | 非成员函数的定义 |
| 非成员函数的声明 | 全局变量的定义 |
| 全局变量的声明 |  |

记法一句：**头文件放「声明」和「类/常量的定义」，源文件放「函数与全局变量的定义」**。类定义能放头文件是因为它本身不产生代码；函数只能声明，因为一旦在头文件里写定义，每个 `#include` 它的 `.cpp` 都得到一份实体，链接时撞成 `multiple definition`。

## 9. 为什么头文件必须有 include guard？

`#include` 是文本粘贴。`a.h` 被 `b.h` 包含、`b.h` 又被 `main.cpp` 包含时，`a.h` 的内容就粘进 `main.cpp` 两次 → 类被定义两次 → 编译错误。

解法是让头文件「只生效一次」：

```cpp
#ifndef PRODUCT_H
#define PRODUCT_H
...   // 正文
#endif
```

第一次进入 `PRODUCT_H` 未定义 → 走入 → 定义它 → 正文生效；第二次再来，已定义 → 整段跳过。

更短的替代：

```cpp
#pragma once
```

课程材料说它 **`non-standard but widely supported`**——非标准，但被广泛支持。问「标准写法」时答案是 `#ifndef/#define/#endif`。

两条工程约定：

- **源文件包含自己的头文件**（`#include "Product.h"`）：保证声明和定义一致；
- **源文件不含 `main`**：`main` 只放在程序入口那个文件，类才可复用。

```
g++ -c Product.cpp              // produce Product.o
g++ -c main.cpp                 // produce main.o
g++ main.o Product.o -o main    // produce main
```

拆成「`-c` 各自编译 + 统一链接」，才能做到「只重编改过的文件」。

## 10. `make` 凭什么只重编一个文件？

```makefile
all: main

main: main.o Product.o
	g++ main.o Product.o -o main

main.o: main.cpp
	g++ -c main.cpp

Product.o: Product.cpp
	g++ -c Product.cpp

clean:
	rm *.o
	rm main
```

机制只有一个：**按修改时间比较**。`make` 对每个 target 检查「有没有 prerequisite 比 target 新」，是才执行 recipe，否则跳过。

> **OJ Warning**：这份 Makefile 没把 `Product.h` 写进依赖。改头文件时「源文件都没变」，make 不重编任何 `.o`，旧 `.o` 与新头文件不匹配。正确写法：`main.o: main.cpp Product.h`。
> 

> **Rule**：recipe 的缩进必须是 TAB（空格会报 `missing separator`）；头文件也要写进 prerequisites。
> 

## 11. CMake 与 include 顺序

CMake 不自己编译，只负责**生成** Makefile（或 VS 工程、Ninja 文件），把「用哪个编译器、哪些源文件、什么选项」写成与平台无关的声明。

```
cmake_minimum_required(VERSION 3.27)
project(Demo)
set(CMAKE_CXX_STANDARD 17)
include_directories(include)
add_definitions(-O3 -std=c++17)
add_executable(hello src/main.cpp)
```

用法两步：`cmake -B build` 生成，再 `cmake --build build` 编译。

include 顺序的建议：

| 顺序 | 类别 | 例子 |
| --- | --- | --- |
| 1 | related header（本文件对应的头） | `#include "product.h"` |
| 2 | system headers | — |
| 3 | standard libraries | `#include <string>`、`#include <vector>` |
| 4 | others（项目内其它头） | `#include "util.h"` |

关键在于第一层。`product.cpp` 第一行就包含自己的头，此时还没包含任何东西——若 `product.h` 自身缺 `#include`（用了 `std::string` 却没包含 `<string>`），编译立刻报错，你马上知道是这个头文件的锅。反过来先包含 `<string>` 再包含它，`product.h` 会「蹭」到别人提供的声明而通过编译，**它就成了不能独立使用的头文件**。

## 12. 考场速查与考试信息

小结四项 = 本讲四个考点方向：lvalue & rvalue（判据）、移动构造与移动赋值（参数 `T&&`、逐成员、`noexcept`）、`emplace_back()`（就地构造）、编译流程（预处理 / 编译 / 汇编 / 链接）。

| 主题 | 考法 | 陷阱 |
| --- | --- | --- |
| 左值/右值 | 判断表达式是左值还是右值、能绑到哪种引用 | 「能取地址」一条判据最快；字符串字面量是左值 |
| `std::move` | 问它做了什么 / 输出题 | 它**只做类型转换**，不搬任何东西；不改变源对象 |
| 移动构造 | 写 `T&&` 版本、数构造次数 | 忘记 `noexcept` → `vector` 扩容退化成拷贝；`: data(other.data)` 后必须 `other.data = nullptr` |
| 逐成员处理 | 判断某成员该 `std::move` 还是直接拷贝 | `int`/`double` 没有移动构造，`std::move` 无意义 |
| 移动赋值 | 与移动构造的区别 | 要防自赋值；要先释放自身资源 |
| `emplace_back` | 数构造/拷贝/移动次数 | 参数必须能凑成合法构造调用；`push_back(1, 2)` 是参数个数错 |
| `vector` 扩容 | size/capacity 变化、何时重分配 | 容量按 2 倍增长；`reserve` 不改 `size`、不构造元素 |
| `noexcept` | 为什么移动构造要标它 | `vector`/`string` 扩容只在 `noexcept` 时才移动 |
| 编译四段 | 每个 `g++` 开关停在哪、产出什么 | `-E` 文本、`-S` 汇编、`-c` 目标文件；`undefined reference` 是链接期 |
| 多文件工程 | 头文件/源文件各放什么、include guard | 头文件写函数定义 → `multiple definition`；`#pragma once` 非标准 |
| Makefile | 依赖与 recipe、增量重编 | recipe 必须 TAB；头文件漏写依赖 → 改头文件不重编 |
| include 顺序 | 四层顺序及理由 | 自己的头放第一是为了让它自给自足 |