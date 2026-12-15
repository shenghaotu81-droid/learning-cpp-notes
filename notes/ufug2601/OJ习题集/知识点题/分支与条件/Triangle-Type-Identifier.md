---
layout: default
title: Triangle Type Identifier
nav_exclude: true
---

# Triangle Type Identifier

难度：简单
知识点：分支与条件；分类讨论

## 题意

给定三条边的长度 `a`、`b`、`c`，判断它们能否构成三角形，以及三角形的类型：

- 三边相等：`Equilateral`
- 恰有两边相等：`Isosceles`
- 三边互不相等：`Scalene`
- 不能构成三角形：`Not a triangle`

## 输入

一行三个整数 `a`、`b`、`c`，以空格分隔。

## 输出

输出三角形类型，或 `Not a triangle`。

## 样例

输入：

```
8 8 8
```

输出：

```
Equilateral
```

输入：

```
7 10 7
```

输出：

```
Isosceles
```

## 思路

先判断能否构成三角形：任意两边之和必须大于第三边。

构成三角形后，再按相等边数分类：三边相等 → 等边；恰有两边相等 → 等腰；否则 → 不等边。

## 标准答案（C++17）

```cpp
#include <iostream>

int main() {
    int a, b, c;
    std::cin >> a >> b >> c;

    if (a + b <= c || a + c <= b || b + c <= a) {
        std::cout << "Not a triangle\n";
    } else if (a == b && b == c) {
        std::cout << "Equilateral\n";
    } else if (a == b || b == c || a == c) {
        std::cout << "Isosceles\n";
    } else {
        std::cout << "Scalene\n";
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 只检查 `a + b > c`，漏掉另外两组；
- 等边也满足等腰条件，所以必须先判断等边；
- 边长为 0 或负数时，三角形不等式会自然排除，但题目若限定正整数要看清约束。