---
layout: default
title: The Square Garden
nav_exclude: true
---

# The Square Garden

难度：简单
知识点：输入输出；整数运算

## 题意

给定正方形的边长 `N`，计算并输出它的面积。

## 输入

一个整数 `N`，表示边长。

约束：`1 ≤ N ≤ 1000`。

## 输出

输出一个整数，表示面积 `N × N`。

## 样例

输入：

```
5
```

输出：

```
25
```

## 思路

正方形面积是边长的平方，直接计算 `N * N` 并输出。

## 标准答案（C++17）

```cpp
#include <iostream>

int main() {
    int n;
    std::cin >> n;
    std::cout << n * n << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 把面积写成 `2 * N`；
- 输出多余的单位或说明文字；
- `N ≤ 1000` 时 `N * N ≤ 10^6`，`int` 足够。