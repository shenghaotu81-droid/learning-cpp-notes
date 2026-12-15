---
layout: default
title: Quadratic Equation Solver
nav_exclude: true
---

# Quadratic Equation Solver

难度：简单
知识点：分支与条件；数学公式；浮点误差

## 题意

给定一元二次方程 `a x² + b x + c = 0` 的三个系数 `a`、`b`、`c`（`a ≠ 0`），求实根。

判别式 `D = b² - 4ac`：

- `D ≥ 0`：按公式输出两个根 `x1`、`x2`，四舍五入到最近整数，以空格分隔；
- `D < 0`：输出 `No real solution`。

根的计算公式为：

```
x1 = (-b + sqrt(D)) / (2a)
x2 = (-b - sqrt(D)) / (2a)
```

## 输入

一行三个实数 `a`、`b`、`c`。

## 输出

`D ≥ 0` 时输出 `x1 x2`；否则输出 `No real solution`。

## 样例

输入：

```
3 -7 4
```

输出：

```
1 1
```

输入：

```
1 0.1 1
```

输出：

```
No real solution
```

## 思路

1. 用 `double` 读入三个系数；
2. 计算 `D`；
3. `D < 0` 直接输出无实根；
4. 否则用 `sqrt(D)` 算两个根，用 `std::round` 四舍五入后转成整数输出。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <cmath>

int main() {
    double a, b, c;
    std::cin >> a >> b >> c;

    double d = b * b - 4 * a * c;
    if (d < 0) {
        std::cout << "No real solution\n";
    } else {
        double x1 = (-b + std::sqrt(d)) / (2 * a);
        double x2 = (-b - std::sqrt(d)) / (2 * a);
        long long r1 = static_cast<long long>(std::round(x1));
        long long r2 = static_cast<long long>(std::round(x2));
        std::cout << r1 << ' ' << r2 << '\n';
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 把 `D < 0` 写成 `D <= 0`，漏掉重根；
- 忘记 `2 * a` 的括号；
- 用 `int` 截断根，而不是四舍五入；
- `a` 为负数时，`x1` 和 `x2` 的大小关系会反转，但题目要求按公式顺序输出。