---
layout: default
title: Lec02 Detailed Notes
parent: Lec02
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

## UFUG2601 Lec02 — C++ Basics

### Detailed Notes / Learning Record

> **用途**：把「语法骨架、类型系统、变量、运算符」四块讲透；以后写代码/看报错/做 OJ 时能回来查「为什么」。
> 
> 
> **主线**：语法骨架 → 类型系统 → 类型转换 → 变量与常量 → 运算符 → 易错点。
> 
> **标记**：`[Course Core]` 本讲正式内容；`[Preview]` 后续展开；`[Supplement]` 为理解补充。
> 

---

## 1. 怎样读一段 C++ 程序的语法骨架？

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

### 1.1 函数定义由哪几部分组成？

一个函数定义可以拆成：

```
返回类型  函数名  (参数列表)  { 函数体 }
std::string hello  ()        { ... }
int         main   ()        { ... }
```

- **返回类型**：函数返回值的类型；`main` 的返回类型是 `int`；
- **函数名**：调用时使用的名字；
- **参数列表**：函数接收的输入，空列表表示不接收参数；
- **函数体**：一对 `{}` 包起来的语句序列。

### 1.2 语句与分号

函数体里由一条条**语句**组成，每条语句以分号 `;` 结束：

```cpp
std::cout << hello() << std::endl;   // 一条语句
return 0;                            // 一条语句
```

一行里可以写多条语句，一条语句也可以跨行；编译器看的是分号，不是换行。

### 1.3 一条语句里的多次函数调用

```cpp
std::cout << hello() << std::endl;
```

这一行按顺序做了三次「调用」：

1. 调用 `hello()`，得到返回值 `"Hello, World!"`；
2. 调用 `<<`，把该字符串写入 `std::cout`；
3. 再调用 `<<`，把 `std::endl` 写入 `std::cout`（换行并刷新）。

`main` 是程序的**入口函数**：操作系统加载程序后从 `main` 开始执行。每个可运行程序都必须有一个 `main`。

### 1.4 `#include` 与 `using`

- `#include <iostream>`：引入输入/输出相关的声明；
- `#include <string>`：引入 `std::string` 的声明。

命名空间有两种写法：

```cpp
using namespace std;   // 不推荐：把整个 std 暴露出来，容易名字冲突
using std::cout;       // 推荐：只引入需要的名字
```

课程风格是**显式写 `std::`**，或者只 `using` 具体名字。

> **Rule**：能局部就不要全局；`using namespace std;` 在大型项目里是隐患。
> 

---

## 2. C++ 的类型系统

### 2.1 静态类型意味着什么？

C++ 是**静态类型语言**：每个变量的类型在**编译期**就确定，运行期间不会变成另一种类型。

```cpp
int x = 10;
x = 3.14;      // 不是把 x 变成 double，而是把 3.14 转成 int 再存
```

对比 Python 这类动态类型语言：变量可以在运行期指向不同类型的对象，类型错误往往到运行时才暴露。C++ 在编译期就检查类型，能更早发现错误，也更容易做优化。

C++ 的类型大致分四层：

| 类别 | 例子 |
| --- | --- |
| 基本类型 | `int`、`long long`、`float`、`double`、`char`、`bool` |
| 派生类型 | 数组、指针、引用、函数指针 |
| 用户定义类型 | `class`/`struct`、`enum`、`union`、`using` 别名 |
| 模板/泛型 | `vector<T>`、函数模板 |

### 2.2 整数类型与范围

C++ 标准只规定**最小范围**，不规定每种整数一定是多少位；常见平台上：

| 类型 | 常见大小 | 常见范围 |
| --- | --- | --- |
| `short` | 16 位 | −32,768 ~ 32,767 |
| `int` | 32 位 | −2,147,483,648 ~ 2,147,483,647 |
| `unsigned int` | 32 位 | 0 ~ 4,294,967,295 |
| `long long` | 64 位 | −2^63 ~ 2^63−1 |
| `unsigned long long` | 64 位 | 0 ~ 2^64−1 |

需要固定宽度时用 `<cstdint>` 的 `int32_t`、`uint64_t` 等。

```cpp
#include <iostream>
#include <limits>

int main() {
    std::cout << std::numeric_limits<int>::min() << " "
              << std::numeric_limits<int>::max() << "\n";
    std::cout << sizeof(int) << " bytes\n";
    return 0;
}
```

`sizeof` 返回**字节数**（1 byte = 8 bits），是运算符而不是函数。

### 2.3 溢出：中间结果也会溢出

```cpp
int a = 999999, b = 999999;
long long c = a * b;                 // 先按 int 计算 a*b，可能已经溢出
std::cout << c;                      // 结果不是 999998000001

long long d = static_cast<long long>(a) * b;  // 先转成 long long 再乘
```

> **Important**：赋值目标的类型**不会保护中间计算**。`a * b` 先按 `int` 算，溢出已经发生，再赋给 `long long` 也救不回来。
> 

### 2.4 浮点数

- `float` 通常是 32 位；
- `double` 至少和 `float` 一样精确，通常是 64 位；
- 大多数场景直接用 `double`。

浮点数的「精度」指可靠的有效数字位数，不是小数点后几位。`float` 大约 6–7 位有效数字，`double` 大约 15–16 位。

```cpp
float f = 0.1f;
double d = 0.1;
std::cout << (f == d);   // 通常 false：二进制表示不同
```

浮点数不能直接用 `==` 判断相等，应该用容差（epsilon）：

```cpp
#include <cmath>
bool close(double a, double b) {
    return std::fabs(a - b) < 1e-9;
}
```

### 2.5 字符与 ASCII

`char` 是 8 位整数，保存的是字符编码（通常是 ASCII）：

```cpp
char ch = 'A';   // 65
char a = 'a';    // 97
char zero = '0'; // 48
char nul = '\0'; // 0
```

必须区分：

```
0     整数零
'0'   字符 '0'，ASCII 48
'\0'  空字符，ASCII 0
' '   空格，ASCII 32
```

常见转义序列：`\n` 换行、`\t` 制表、`\0` 空字符、`\b` 退格、`\\` 反斜杠、`\"` 双引号。

大小写转换可以用 ASCII 差值：

```cpp
char ch = 'B';
char lower1 = ch + 32;            // 'b'
char lower2 = ch - 'A' + 'a';     // 'b'
char lower3 = ch ^ 0x20;          // 'b'，利用大小写只差一个 bit
```

### 2.6 `std::string`

```cpp
#include <string>
std::string s = "Hello World";
std::cout << s.size();   // 11
```

字符串是字符序列，用双引号包围；引号本身不属于字符串内容。更细的接口（查找、替换、拼接、输入）后续再讲。

### 2.7 `enum`

```cpp
enum Weekday {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY
};
```

不指定值时，枚举从 0 开始递增：`MONDAY=0, TUESDAY=1, … SUNDAY=6`。

```cpp
Weekday lab_day = FRIDAY;
Weekday kfc_day = THURSDAY;
if (lab_day != kfc_day) std::cout << "VME50";
```

枚举值本质上是整数常量；直接 `cout << MONDAY` 会输出 `0`，而不是 `"MONDAY"`。不要依赖枚举的数值做算术。

### 2.8 `bool`、`void`、空指针

- `bool`：只有 `true`/`false`；`true` 转整数是 1，`false` 是 0；整数 0 视为 `false`，非 0 视为 `true`；
- `void`：表示「没有类型」，常见于不返回值的函数；
- 空指针类型：`nullptr`，指针部分再展开 `[Preview]`。

---

## 3. 类型转换：隐式、显式与 `static_cast`

### 3.1 隐式转换

C++ 允许一些自动转换：

```cpp
int x = 10;
double y = x;              // int → double，安全
std::string s = x;         // 错误：int 不会自动变成 string
std::string s2 = std::to_string(x);   // 显式转换
```

### 3.2 显式转换

```cpp
char a = 'A';
int b = a;                      // 隐式
int c = (int)a;                 // C 风格
int d = static_cast<int>(a);    // C++ 风格（推荐）
```

推荐 `static_cast`：

- 编译器能做更多检查；
- 意图明确、容易搜索；
- 维护时更容易看出「这里为什么转」。

### 3.3 常见转换规则

| 转换 | 规则 |
| --- | --- |
| 字符 ↔ 整数 | 按 ASCII 编码 |
| 整数 → 浮点 | 可能损失精度（大整数） |
| 浮点 → 整数 | **向零截断**（`3.9→3`，`-3.9→-3`） |
| 整数 → `bool` | 0 为 `false`，非 0 为 `true` |
| `bool` → 整数 | `false→0`，`true→1` |

> **OJ Warning**：`3.9` 转 `int` 得 `3`，不是四舍五入；需要四舍五入用 `std::round`。
> 

---

## 4. 变量、赋值与常量

### 4.1 变量命名

- 只能使用字母、数字、下划线；
- 不能以数字开头；
- 避免以下划线开头（尤其 `_` + 大写字母，属于实现保留）；
- 不能是关键字；
- 区分大小写；
- 推荐 `camelCase` 或 `snake_case`。

### 4.2 声明与初始化

```cpp
int a;             // 未初始化：局部变量是垃圾值
int b = 0;         // 初始化
int c{0};          // 列表初始化（推荐，防止窄化）
```

全局变量的未初始化值有定义（整数为 0、字符串为空），但**不要依赖**这个规则；局部变量未初始化就是未定义行为。

> **Rule**：声明时尽量初始化；用 `{}` 初始化可以避免隐式窄化。
> 

### 4.3 赋值是覆盖

```cpp
int x = 2;
int y = x;     // 把 x 的值复制给 y
x = 5;         // 改 x，不影响 y
```

赋值 `=` 是「把右边表达式的值写到左边变量」，是**覆盖**，不是绑定。

### 4.4 交换两个变量

错误写法：

```cpp
int i = 2, j = 3;
j = i;   // j 变成 2，原来的 3 丢了
i = j;   // i 还是 2
```

正确写法（借助临时变量）：

```cpp
int temp = i;
i = j;
j = temp;
```

或者用标准库：

```cpp
#include <utility>
std::swap(i, j);
```

### 4.5 常量：`const` 与 `constexpr`

```cpp
const double PI = 3.141592653589793;       // 运行期只读
constexpr double PI2 = 3.141592653589793;  // 编译期常量
```

- `const`：变量只读，但值可以在运行时确定；
- `constexpr`：值必须在编译期确定，隐含 `const`；
- 宏 `#define PI 3.14` 只是文本替换，没有类型、没有作用域，不推荐。

| 特性 | `const` | `constexpr` | 宏 |
| --- | --- | --- | --- |
| 求值时机 | 运行期（可优化） | 编译期 | 预处理文本替换 |
| 类型安全 | 有 | 有 | 无 |
| 作用域 | 遵守 C++ 规则 | 遵守 C++ 规则 | 无作用域 |
| 调试可见 | 是 | 是 | 否 |

```cpp
int x = 2;
std::cin >> x;
const int y = 2 * x;        // 合法：运行期确定
constexpr int z = 2 * x;    // 错误：x 不是常量表达式
```

> **Rule**：能 `constexpr` 就 `constexpr`，否则 `const`；避免用宏定义常量。
> 

---

## 5. 运算符

### 5.1 算术运算符

```cpp
+  -  *  /  %
```

- `%` 只能用于整数；
- 两个整数相除，结果还是整数，余数被丢弃；
- 只要有一个操作数是浮点数，结果就是浮点数。

```cpp
std::cout << 7 / 2;      // 3
std::cout << 7.0 / 2;    // 3.5
std::cout << 7 % 2;      // 1
```

负数取模：C++ 的 `%` 结果符号与被除数一致：

```cpp
std::cout << -7 % 3;    // -1
std::cout << 7 % -3;    // 1
```

### 5.2 复合赋值

| 写法 | 等价于 |
| --- | --- |
| `y += x;` | `y = y + x;` |
| `x -= 5;` | `x = x - 5;` |
| `x /= y;` | `x = x / y;` |
| `price *= units + 1;` | `price = price * (units + 1);` |

注意最后一行：右侧整体先算，再乘。

### 5.3 自增与自减

```cpp
int i = 1;
int j = i++;   // j=1, i=2（后缀：先返回旧值）
int k = ++i;   // i=3, k=3（前缀：先加再返回）
```

> **Rule**：不需要旧值时一律用前缀 `++i`；语义更直接，也不会产生临时值。
> 

### 5.4 未定义行为（UB）

```cpp
int i = 23;
std::cout << i << ' ' << i++ << ' ' << ++i;
```

同一个表达式里多次读/写同一个变量，且没有明确顺序，属于未定义行为（C++17 前）；C++17 起部分顺序被规定，但**不要在复杂表达式里同时修改同一个变量**。

> **OJ Warning**：UB 不是「结果不确定」这么简单，编译器可以假设它不会发生，进而做出意想不到的优化。
> 

### 5.5 关系与逻辑运算符

```cpp
==  !=  >  <  >=  <=
!   &&  ||
```

- `&&` 短路：左边为 `false` 时不再计算右边；
- `||` 短路：左边为 `true` 时不再计算右边。

```cpp
if (p != nullptr && p->value > 0) { ... }   // 依赖短路避免空指针解引用
```

### 5.6 位运算

```cpp
int a = 5;   // 0101
int b = 3;   // 0011

a & b;       // 0001 = 1
a | b;       // 0111 = 7
a ^ b;       // 0110 = 6
~a;          // ...11111010 = -6
a << 2;      // 10100 = 20（左移补 0，相当于乘 4）
a >> 1;      // 0010 = 2（右移补符号位，正数相当于除 2）
```

- `&`、`|`、`^`、`~` 是位级操作；
- `<<` 左移补 0，`>>` 右移对无符号补 0、对有符号通常补符号位；
- 位运算优先级低于算术，高于逻辑；不确定就加括号。

### 5.7 优先级与结合性

优先级决定「编译器怎样分组表达式」，不决定运行顺序。粗略记忆：

```
一元 > 乘除模 > 加减 > 移位 > 关系 > 相等 > 位与 > 位异或 > 位或 > 逻辑与 > 逻辑或 > 赋值
```

```cpp
2 + 3 * 4      // 14，不是 20
(2 + 3) * 4    // 20
!a && b        // 先 !a，再 &&
```

> **Rule**：不确定就加括号；括号既保证语义，也让读者少查表。
> 

### 5.8 浮点运算的舍入误差

浮点数用二进制表示，很多十进制小数无法精确存储：

```cpp
double third = 1.0 / 3.0;      // 0.333333...
double back = third * 3.0;     // 0.999999...，不是 1.0
```

误差会累积；更隐蔽的是「大数吃小数」：

```cpp
double big = 1e16;
double small = 1.0;
std::cout << (big + small == big);   // true：small 被舍入掉了
```

应对方式：

- 不要直接用 `==` 比较浮点数，用容差：

```cpp
#include <cmath>
bool nearly_equal(double a, double b) {
    return std::fabs(a - b) < 1e-9;
}
```

- 尽量让数量级相近的数一起运算，避免大数先「吃掉」小数；
- 需要精确十进制（如金额）时，考虑整数分或专用库，而不是 `double`。

### 5.9 综合练习：数硬币

输入三种硬币的数量，输出总金额：

```cpp
#include <iostream>

int main() {
    constexpr double PENNY = 0.01;
    constexpr double DIME = 0.10;
    constexpr double QUARTER = 0.25;

    int n_penny, n_dime, n_quarter;
    std::cin >> n_penny >> n_dime >> n_quarter;

    double total = n_penny * PENNY + n_dime * DIME + n_quarter * QUARTER;
    std::cout << total << std::endl;
    return 0;
}
```

这段代码把「输入 → 计算 → 输出」串起来，也演示了 `constexpr` 的典型用法：把有名字的常量集中定义，避免 `0.01`、`0.25` 这类 magic number 散落在代码里。

> **OJ Warning**：金额输出经常要求固定小数位（如 `1.00`），需要 `&lt;iomanip&gt;` 的 `std::fixed` 与 `std::setprecision`；直接 `cout` 可能输出 `1` 而不是 `1.00`。
> 

---

## 6. 常见错误与考场速查

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| 整数范围 | 给类型判溢出 | `int * int` 先溢出再赋值 |
| 整数除法 | 手算表达式 | `7/2=3`，`7.0/2=3.5` |
| 取模符号 | 负数取模 | 结果符号随被除数 |
| 浮点比较 | 判断相等 | 不要用 `==`，用 epsilon |
| 类型转换 | 判断结果 | 浮点转整数向零截断 |
| 自增自减 | 求变量值 | `i++` 返回旧值，`++i` 返回新值 |
| 赋值 | 判断变量变化 | 赋值是覆盖，不是引用 |
| 常量 | 判断能否编译 | `constexpr` 要求编译期可求值 |
| 优先级 | 手算表达式 | 不确定就加括号 |
| 位运算 | 手算二进制 | 负数用补码理解 |

### 术语表

| 英文 | 中文 |
| --- | --- |
| statically typed | 静态类型 |
| overflow | 溢出 |
| precision | 精度 |
| implicit conversion | 隐式转换 |
| explicit conversion | 显式转换 |
| cast | 类型转换 |
| constant expression | 常量表达式 |
| assignment | 赋值 |
| precedence | 优先级 |
| associativity | 结合性 |
| undefined behavior | 未定义行为 |
| short-circuit | 短路求值 |

> **下一讲**：Control Flow —— if-else、switch、loop、function。
>