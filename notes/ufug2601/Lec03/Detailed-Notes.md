---
layout: default
title: Lec03 Detailed Notes
parent: Lec03
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

## UFUG2601 Lec03 — Control Flow & Function

### Detailed Notes / Learning Record

> **用途**：把「程序怎样做决定、怎样重复、怎样拆成函数」讲透；以后写分支/循环/函数时能回来查「为什么这样写」。
> 
> 
> **主线**：if/else → switch → while → for → 跳转 → 函数 → 模块化与测试。
> 
> **标记**：`[Course Core]` 本讲正式内容；`[Preview]` 后续展开；`[Supplement]` 为理解补充。
> 

---

## 1. 从表达式到控制流

到上一讲为止，程序都是「从上到下顺序执行」。真实程序需要：

- **做决定**：条件成立才执行某段代码；
- **重复**：同一段代码执行多次；
- **复用**：把一段逻辑命名、参数化，供多处调用。

C++ 提供三类控制结构：

```
顺序（sequence）   ：默认，一条接一条
选择（selection）  ：if / switch
重复（iteration）  ：while / for / do-while
跳转（jump）       ：break / continue / goto
```

函数则是把这些结构打包成「黑盒」的机制。

---

## 2. if / else

### 2.1 三种形态

```cpp
if (condition) {
    // condition 为 true 时执行
}
```

```cpp
if (condition) {
    // true
} else {
    // false
}
```

```cpp
if (condition1) {
    // condition1 为 true
} else if (condition2) {
    // condition1 为 false 且 condition2 为 true
} else {
    // 都 false
}
```

条件表达式的结果会被转换成 `bool`：

- 数值：0 为 `false`，非 0 为 `true`；
- 字符：`'\0'` 为 `false`，其他字符为 `true`（注意 `'0'` 的 ASCII 是 48，为 `true`）；
- 指针：`nullptr` 为 `false`，其他为 `true`。

### 2.2 花括号与缩进

```cpp
if (area > 0) area *= 2;      // 单条语句可以省花括号，但不推荐

if (area > 0) {
    area *= 2;                // 推荐：始终加花括号
}
```

缩进只是给人看的，编译器忽略缩进。**不要靠缩进表达逻辑**，否则悬垂 `else` 会咬人。

### 2.3 常见错误一：链式比较

```cpp
int x = 10;
if (0 <= x <= 5) {           // 错误：等价于 (0 <= x) <= 5
    std::cout << "small";
}
```

`0 <= x` 得到 `true`（即 1），再判断 `1 <= 5`，永远为真。正确写法：

```cpp
if (0 <= x && x <= 5) { ... }
```

### 2.4 常见错误二：悬垂 else

```cpp
int num = 89;
if (num > 9)
    if (num > 99)
        std::cout << "Over 100";
    else
        std::cout << "Under 9";
```

`else` 永远属于**最近的、尚未匹配的 `if`**，所以它绑定到 `num > 99`，不是 `num > 9`。当 `num=89` 时，外层为真、内层为假，输出 `Under 9`，但按缩进看像是外层 else。

> **Rule**：**始终写花括号**，从根源上消灭悬垂 else。
> 

### 2.5 短路求值

`&&` 和 `||` 在结果确定后停止计算：

```cpp
if (p != nullptr && p->value > 0) { ... }   // p 为空时不会解引用
if (x == 0 || 10 / x > 2) { ... }           // x 为 0 时不会除零
```

副作用也会被跳过：

```cpp
int a = 0, b = 1, c = 1;
if (a++ && (c = b + a)) { ++b; }
// a=1, c 不变（&& 左侧为 false，右侧不执行）
```

> **OJ Warning**：不要把「必须执行的副作用」放在 `&&`/`||` 右边；短路可能让它永远不执行。
> 

### 2.6 浮点数不能直接比较相等

```cpp
double r = std::sqrt(2);
if (r * r == 2) { ... }     // 通常为 false
```

应使用容差：

```cpp
constexpr double EPS = 1e-9;
if (std::abs(r * r - 2) < EPS) { ... }
```

> **Important**：`sqrt(2) * sqrt(2)` 的结果可能是 `1.9999999999999998`；精确比较没有意义。
> 

### 2.7 练习：正方形边长

```cpp
#include <iostream>
#include <cmath>

int main() {
    double area = 0;
    std::cin >> area;
    if (area < 0) {
        std::cout << "Error: Negative area.";
    } else {
        std::cout << std::sqrt(area);
    }
    return 0;
}
```

输入校验要放在计算之前；负面积的平方根不是实数。

---

## 3. switch

### 3.1 基本形状

```cpp
switch (digit) {
case 0:
    digit_name = "zero";
    break;
case 1:
    digit_name = "one";
    break;
default:
    break;
}
```

`switch` 计算表达式的值，**跳转到匹配的 case**，遇到 `break` 才跳出去。

### 3.2 规则

- `case` 标签必须是**整型常量表达式**（编译期可求值）；变量、`const int y = 2*x` 不行；
- 每个分支通常以 `break` 结束；
- 缺少 `break` 会**贯穿（fall through）**到下一个分支，直到遇到 `break` 或 switch 结束；
- `default` 处理没有匹配的情况。

```cpp
switch (ch) {
case 'a':
case 'e':
case 'i':
case 'o':
case 'u':
    ++vowel_cnt;      // 多个标签共享同一段代码
    break;
default:
    break;
}
```

### 3.3 每个 case 不是独立作用域

```cpp
switch (x) {
case 0:
    std::string name = "zero";   // 错误：可能跳过初始化
    break;
default:
    break;
}
```

`case` 只是跳转标签，不创建作用域。如果 `x` 不是 0，执行会直接跳到 `default`，跳过 `name` 的初始化；但 `name` 属于整个 switch 作用域，C++ 不允许「跳进变量作用域却不初始化」。

解决：给 case 加花括号：

```cpp
case 0: {
    std::string name = "zero";
    break;
}
```

### 3.4 switch vs if-else

|  | `if / else if` | `switch` |
| --- | --- | --- |
| 条件 | 任意布尔表达式 | 整型/字符/枚举值 |
| 可读性 | 范围/复杂条件更好 | 多等值分支更清晰 |
| 编译优化 | 一般 | 可能生成跳转表 |

> **Rule**：等值分支多、值是整型或枚举时用 switch；范围判断用 if。
> 

---

## 4. while 循环

### 4.1 基本形状与三要素

```cpp
while (condition) {
    // 循环体
}
```

循环要正确，必须同时想清楚三件事：

1. **初始化**：循环变量从哪开始；
2. **条件**：什么时候继续；
3. **更新**：每轮怎样靠近终止。

```cpp
double balance = initial_balance;
int year = 0;
while (balance < 2 * initial_balance) {
    balance = balance * (1 + rate / 100);
    ++year;
}
```

### 4.2 off-by-one 错误

「差一」错误通常不是语法问题，而是**初始化、条件、计数**三者含义不一致：

- `year` 从 0 还是 1 开始？
- 条件用 `<` 还是 `<=`？
- 循环结束后 `year` 表示「已过年数」还是「第几年」？

> **Rule**：写循环前先用一句话定义每个变量的含义，再写代码。
> 

### 4.3 死循环

```cpp
while (balance < 2 * initial_balance) {
    double interest = balance * rate / 100;
    balance = balance + interest;
}   // 忘了更新 balance？不会死；忘了更新 year？不一定死
```

更常见的死循环是**忘记更新控制变量**：

```cpp
int year = 1;
while (year <= 20) {
    balance += balance * rate / 100;   // year 没变 → 永远 <= 20
}
```

Windows 下 `Ctrl+C` 强制终止。

### 4.4 哨兵值（sentinel）

读一串输入时，需要一个「结束信号」：

```cpp
double sum = 0, val = 0;
std::cin >> val;
while (val != -1) {
    sum += val;
    std::cin >> val;
}
```

- 哨兵值只在**输入有范围限制**时可靠（例如成绩不会等于 −1）；
- 另一种方式是读失败：`while (std::cin >> val) { ... }`，或 `Ctrl+Z`（Windows）/`Ctrl+D`（Unix）结束输入；
- 大多数 OJ 会先给数据个数，不需要处理 EOF。

### 4.5 do-while：至少执行一次

```cpp
int input;
do {
    std::cin >> input;
} while (input < 0);
```

`do-while` 先执行循环体，再判断条件，所以循环体**至少执行一次**。适合「先读入、再校验」的场景，例如要求用户必须输入正数。

与 `while` 的区别只在第一次判断的时机；能用 `while` 表达清楚时，优先 `while`。

### 4.6 循环练习

- **求和**：`1 + 2 + … + n`；
- **判断质数**：从 2 试除到 `i * i <= n`；
- **最大公约数**：`gcd(a, b) = gcd(b, a % b)`，直到 `b == 0`；
- **数字拆分**：反复 `n % 10` 取末位、`n /= 10` 去掉末位；
- **图形输出**：嵌套循环打印 `n` 行 `*`。

```cpp
int gcd(int a, int b) {
    while (b != 0) {
        int t = a % b;
        a = b;
        b = t;
    }
    return a;
}
```

> **Rule**：循环题先写「变量含义 + 终止条件」，再写循环体；最后用 0、1、边界值手算一遍。
> 

---

## 5. for 循环与跳转

### 5.1 执行顺序

```cpp
for (int i = start; i < end; ++i) {
    // 循环体
}
```

顺序是：

```
初始化 i=start
→ 判断 i<end
→ 执行循环体
→ ++i
→ 判断 i<end
→ …
```

`i` 是 for 语句作用域内的局部变量，循环结束就销毁。

### 5.2 等价改写

```cpp
int i = start;
while (i < end) {
    // 循环体
    ++i;
}
```

`for` 把「初始化、条件、更新」集中在一行，减少漏写更新的风险。

### 5.3 不推荐的写法

```cpp
for (cout << "Inputs: "; cin >> x; sum += x)   // 把无关表达式塞进 for
for (i = 0; i < s.length(); ++i) {
    if (s[i] == '#') ++i;                       // 循环体内修改索引，容易跳过元素
}
for (double rate = 5; rate != 10; rate += 0.1)  // 浮点累加永远可能到不了 10
```

> **Rule**：for 里只放「初始化、条件、更新」；不要在循环体里偷偷改索引；不要用 `!=` 判断浮点/数值范围终点。
> 

### 5.4 break / continue / goto

```cpp
for (int i = 0; i < 5; ++i) {
    if (i == 3) break;      // 结束整个循环
    std::cout << i;         // 012
}

for (int i = 0; i < 5; ++i) {
    if (i == 3) continue;   // 跳过本轮剩余部分
    std::cout << i;         // 0124
}
```

`goto` 可以跳到标签，但会破坏结构化控制流，**不要用**。

### 5.5 常见循环练习

- 1+2+…+100；
- 判断质数（试除到 √n）；
- 求最大公约数（欧几里得算法：`gcd(a,b) = gcd(b, a % b)`）；
- 打印 n 个 `|` 和 `=`。

---

## 6. 函数

### 6.1 函数是黑盒

```cpp
double abs(double x) {
    if (x >= 0) return x;
    return -x;
}
```

调用者只需要知道：

- 函数名；
- 参数类型与含义；
- 返回类型与含义。

不需要知道内部实现。参数和返回值都有类型：`sqrt("Harry")` 不合法，`std::string s = sqrt(5.5)` 也不合法。

### 6.2 定义与调用

```cpp
double future_value(double initial, double p, int n) {
    return initial * std::pow(1 + p / 100, n);
}
```

- 返回类型、函数名、参数列表（类型 + 名字）缺一不可；
- 函数体用 `{}` 包围；
- `return` 结束函数并返回值；
- 每个分支都要有返回值，否则编译器警告。

### 6.3 参数是拷贝

```cpp
void f(int x) {
    x = 100;      // 只改副本
}

int main() {
    int a = 1;
    f(a);
    // a 仍是 1
}
```

函数调用时，实参的值被**复制**到形参；修改形参不影响调用者。想要修改调用者，需要引用或指针（后续讲）。

> **Important**：参数求值顺序在 C++ 中未指定；不要写依赖求值顺序的代码。
> 

### 6.4 默认参数

```cpp
double future_value(double initial, double p, int n = 20) {
    return initial * std::pow(1 + p / 100, n);
}

future_value(1000, 10);       // n=20
future_value(1000, 10, 15);   // n=15
```

默认参数必须从右往左连续出现；不能写成 `f(int a = 0, int b)`。

### 6.5 返回值与 void

- `return expr;` 结束函数并返回 `expr`；
- `void` 函数没有返回值，可以写 `return;` 提前结束；
- 非 void 函数的所有分支都必须返回。

```cpp
double abs(double x) {
    if (x >= 0) return x;
    // 缺少 else 分支的 return → 警告/未定义
}
```

### 6.6 返回多个值

C++ 函数只能返回一个值，但可以：

- 修改全局变量（不推荐）；
- 用指针/引用（后续）；
- 返回结构体/`std::tuple`：

```cpp
#include <tuple>
std::tuple<int, int> divide(int a, int b) {
    return {a / b, a % b};
}
```

### 6.7 全局变量与局部变量

```cpp
int cnt = 0;            // 全局：所有函数可见

void click() { ++cnt; } // 修改全局

void set_val2(int val) {
    int cnt = val;      // 局部：遮蔽全局，函数结束即销毁
}
```

- 全局变量在函数外声明，所有函数可访问；
- 局部变量在块内声明，只在块内可见，离开块销毁；
- 同名局部变量会**遮蔽**全局变量；
- 全局变量带来隐式耦合，能不用就不用。

### 6.8 函数重载

同名、参数列表不同：

```cpp
int add(int a, int b);
long long add(long long a, long long b);
double add(double a, double b);
```

- 仅返回类型不同**不构成重载**；
- 调用时按「精确匹配 > 提升 > 转换」选择；
- 没有一个唯一最佳匹配时，调用有歧义（编译错误）。

```cpp
add(3, 5.0);   // int 版本和 double 版本都不完美 → 歧义
```

### 6.9 递归

```cpp
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}
```

递归 = 函数调用自身；必须有**终止条件**，否则栈溢出。适合「大问题能拆成同类子问题」的场景（阶乘、斐波那契、汉诺塔、树的遍历）。

---

## 7. 模块化、测试与调试

### 7.1 小函数，清晰职责

把大程序拆成小函数，每个函数只做一件明确的事：

- 接口清晰 → 可以独立测试；
- 可复用 → 换一个调用点不用重写；
- 易调试 → 出错范围小。

「硬编码」是反例：

```cpp
double future_value(double p) {
    return 1000 * std::pow(1 + p / 100, 10);   // 1000 和 10 写死
}
```

改成参数后，才能算不同本金、不同年限。

### 7.2 单元测试：assert

```cpp
#include <cassert>
assert(int_name(19) == "nineteen");
assert(int_name(1093) == "one thousand ninety three");
```

`assert(cond)`：条件为真时什么也不做；为假时终止程序并报错。

测试要覆盖：

- 正常路径；
- 边界值（0、负数、最大值）；
- 非法输入。

### 7.3 调试器

调试器可以：

- 单步执行（step over / step into）；
- 设置断点；
- 观察变量值；
- 查看调用栈。

比 `printf` 更高效的是「在关键位置停下来看状态」。

> **Rule**：先构造最小复现，再用调试器验证假设；不要盲目改代码。
> 

---

## 8. 考场速查

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| if 条件 | 判断真假 | 0/非 0、`'0'` 为真 |
| 链式比较 | 找 bug | `0<=x<=5` 恒真 |
| 悬垂 else | 判断归属 | else 属于最近 if |
| 短路 | 求副作用/输出 | 右侧可能不执行 |
| 浮点比较 | 判断相等 | 用 EPS，不用 `==` |
| switch | 判断输出 | 漏 break 贯穿；case 需常量 |
| switch 作用域 | 找编译错误 | case 内定义变量要加 `{}` |
| while | 数循环次数 | off-by-one、忘记更新 |
| 哨兵 | 读输入 | 哨兵值不能与合法数据冲突 |
| for | 执行顺序 | 初始化→条件→体→更新 |
| break/continue | 判断输出 | break 退出整个循环，continue 只跳本轮 |
| 函数参数 | 判断是否改变实参 | 值传递，改的是副本 |
| 默认参数 | 判断是否合法 | 必须从右往左连续 |
| 返回值 | 找缺失 return | 所有分支都要返回 |
| 重载 | 判断调用哪个 | 精确 > 提升 > 转换；歧义报错 |
| 递归 | 判断终止/结果 | 缺终止条件会栈溢出 |

### 术语表

| 英文 | 中文 |
| --- | --- |
| control flow | 控制流 |
| condition | 条件 |
| branch | 分支 |
| fall through | 贯穿 |
| sentinel | 哨兵值 |
| off-by-one | 差一错误 |
| iteration | 迭代 |
| infinite loop | 死循环 |
| jump statement | 跳转语句 |
| parameter / argument | 形参 / 实参 |
| return value | 返回值 |
| overload | 重载 |
| recursion | 递归 |
| modularization | 模块化 |
| unit test | 单元测试 |
| assertion | 断言 |

> **下一讲**：Vector、Array、Pointer、Reference。
>