---
layout: default
title: Lec02 Quick Notes
parent: Lec02
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

## UFUG2601 Lec02 — C++ Basics

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：语法骨架 → 类型系统 → 类型转换 → 变量与常量 → 运算符。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点 / OJ 高频点。
> 

---

## 1. 一页地图

```
C++ Basics
├── 语法骨架
│   ├── 函数 = 返回类型 + 名字 + 参数 + 函数体
│   ├── 语句以 ; 结束
│   ├── main 是入口
│   └── 一行多次调用：cout << hello() << endl
├── 类型系统
│   ├── 静态类型：编译期确定
│   ├── 整数：int 32 / long long 64（常见）
│   ├── 溢出：中间结果先按原类型算
│   ├── 浮点：float 32 / double 64；精度 ≠ 小数位
│   ├── char：8 位，ASCII；'0'=48，'\0'=0
│   ├── string：字符序列，size()
│   ├── enum：从 0 递增；不要做算术
│   └── bool / void / nullptr
├── 类型转换
│   ├── 隐式：int→double；int→string 不行
│   ├── 显式：static_cast 优先
│   └── 规则：浮点→整数向零截断
├── 变量与常量
│   ├── 命名：字母/数字/下划线，不能数字开头
│   ├── 局部未初始化 = 垃圾值
│   ├── 赋值 = 覆盖
│   ├── swap：临时变量 / std::swap
│   ├── const：只读
│   ├── constexpr：编译期常量
│   └── 宏：文本替换，不推荐
└── 运算符
    ├── 算术 + - * / %（% 只用于整数）
    ├── 整数除法截断；取模符号随被除数
    ├── 复合赋值 += -= *= /=
    ├── 自增：++i 返回新值，i++ 返回旧值
    ├── UB：一个表达式里多次改同一变量
    ├── 关系 / 逻辑（&&、|| 短路）
    ├── 位运算：& | ^ ~ << >>
    └── 优先级：一元 > 乘除 > 加减 > 关系 > 逻辑 > 赋值
```

---

## 2. 语法骨架

```cpp
#include <iostream>
#include <string>

std::string hello() {
    return "Hello, World!";
}

int main() {
    std::cout << hello() << std::endl;
    return 0;
}
```

- 函数 = **返回类型 + 函数名 + 参数列表 + 函数体**；
- 每条语句以 `;` 结束；
- `main` 是程序入口；
- `cout << hello() << endl` 依次调用 `hello()`、`<<`、`<<`。

```cpp
using namespace std;   // 不推荐
using std::cout;       // 推荐
```

> **Rule**：能写 `std::` 就写 `std::`；`using namespace std;` 在大项目里容易撞名。
> 

---

## 3. 类型系统

### 3.1 整数与溢出

| 类型 | 常见大小 | 常见范围 |
| --- | --- | --- |
| `int` | 32 位 | ±21 亿 |
| `unsigned int` | 32 位 | 0 ~ 42 亿 |
| `long long` | 64 位 | ±9.2e18 |
| `short` | 16 位 | ±3.2 万 |

```cpp
int a = 999999, b = 999999;
long long c = a * b;                          // 先按 int 溢出
long long d = static_cast<long long>(a) * b;  // 正确
```

> **Important**：赋值目标的类型不保护中间计算。
> 

### 3.2 浮点与字符

- `float` 约 32 位，`double` 约 64 位；优先 `double`；
- 浮点比较不要用 `==`，用 `fabs(a-b) < 1e-9`；
- `char` 是 8 位整数：`'A'=65`、`'a'=97`、`'0'=48`、`'\0'=0`、`' '=32`；
- `'0'`（48）≠ `0`（整数零）≠ `'\0'`（0）。

```cpp
char ch = 'B';
char lower = ch + 32;          // 'b'
char lower2 = ch ^ 0x20;       // 'b'
```

### 3.3 其他类型

- `std::string`：字符序列，`s.size()` 返回长度；
- `enum`：`MONDAY=0 … SUNDAY=6`，不要依赖数值；
- `bool`：0 为 false，非 0 为 true；
- `void`：无返回值；
- `nullptr`：空指针（后续展开）。

---

## 4. 类型转换

```cpp
int x = 10;
double y = x;                 // 隐式
std::string s = x;            // 错误
std::string s2 = std::to_string(x);  // 显式

char a = 'A';
int b = a;                    // 隐式
int c = (int)a;               // C 风格
int d = static_cast<int>(a);  // C++ 风格（推荐）
```

| 转换 | 规则 |
| --- | --- |
| 浮点 → 整数 | 向零截断（3.9→3，−3.9→−3） |
| 整数 → bool | 0 false，其他 true |
| bool → 整数 | false 0，true 1 |
| char ↔ int | 按 ASCII |

---

## 5. 变量与常量

```cpp
int a;          // 局部未初始化 = 垃圾值
int b = 0;      // 初始化
int c{0};       // 列表初始化
```

- 命名：字母/数字/下划线，不能数字开头，区分大小写；
- 赋值 `=` 是**覆盖**，不是绑定；
- 交换：`int t=i; i=j; j=t;` 或 `std::swap(i,j)`。

```cpp
const double PI = 3.14159;       // 运行期只读
constexpr double PI2 = 3.14159;  // 编译期常量
```

|  | `const` | `constexpr` | 宏 |
| --- | --- | --- | --- |
| 求值 | 运行期 | 编译期 | 预处理替换 |
| 类型安全 | 有 | 有 | 无 |
| 作用域 | 有 | 有 | 无 |

> **Rule**：能 `constexpr` 就 `constexpr`，否则 `const`；别用宏。
> 

---

## 6. 运算符

### 6.1 算术与取模

```cpp
7 / 2      // 3（整数除法，截断）
7.0 / 2    // 3.5
7 % 2      // 1
-7 % 3     // -1（符号随被除数）
```

`%` 只能用于整数。

### 6.2 复合赋值与自增

| 写法 | 等价 |
| --- | --- |
| `y += x` | `y = y + x` |
| `x -= 5` | `x = x - 5` |
| `x /= y` | `x = x / y` |
| `price *= units + 1` | `price = price * (units + 1)` |

```cpp
int i = 1;
int j = i++;   // j=1, i=2
int k = ++i;   // i=3, k=3
```

> **Rule**：不需要旧值就用 `++i`。
> 

### 6.3 关系、逻辑与位运算

```cpp
==  !=  >  <  >=  <=
!   &&  ||
&   |   ^   ~   <<  >>
```

- `&&`、`||` 短路；
- `5 & 3 = 1`、`5 | 3 = 7`、`5 ^ 3 = 6`、`~5 = -6`、`5 << 2 = 20`、`5 >> 1 = 2`。

### 6.4 优先级

```
一元 > 乘除模 > 加减 > 移位 > 关系 > 相等 > 位运算 > 逻辑与 > 逻辑或 > 赋值
```

```cpp
2 + 3 * 4      // 14
(2 + 3) * 4    // 20
```

> **Rule**：不确定就加括号。
> 

### 6.5 未定义行为

```cpp
int i = 23;
std::cout << i << ' ' << i++ << ' ' << ++i;   // UB
```

不要在同一个表达式里多次读写同一个变量。

---

## 7. 高频易错速查

| 问题 | 正确理解 |
| --- | --- |
| `a*b` 赋给 `long long` | 先按 `int` 算，可能已溢出 |
| `7/2` | 得 3，不是 3.5 |
| `-7 % 3` | 得 −1，符号随被除数 |
| 浮点 `==` | 用 epsilon 比较 |
| `i++` / `++i` | 旧值 / 新值 |
| 赋值 | 覆盖，不是引用 |
| `constexpr` | 必须编译期可求值 |
| 宏 | 无类型、无作用域，不推荐 |
| 优先级 | 不确定就加括号 |
| 位运算 | 负数按补码理解 |