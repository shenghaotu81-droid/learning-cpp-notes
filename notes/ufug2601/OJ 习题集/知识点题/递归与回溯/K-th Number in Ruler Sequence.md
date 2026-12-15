---
layout: default
title: K-th Number in Ruler Sequence
nav_exclude: true
---

# K-th Number in Ruler Sequence

难度：中等
知识点：递归与回溯；分治；位运算

## 题意

序列 `R(n)` 递归定义：

```
R(1) = 1
R(n) = R(n-1), n, R(n-1)   (n > 1)
```

给定 `n` 和 `k`（位置从 1 开始），输出 `R(n)` 的第 `k` 个数。

## 输入

一行两个整数 `n`、`k`。

约束：`1 ≤ n ≤ 60`，`1 ≤ k ≤ 2^n - 1`。

## 输出

一个整数：`R(n)` 的第 `k` 项。

## 样例

输入：

```
3 4
```

输出：

```
3
```

输入：

```
4 6
```

输出：

```
2
```

## 思路

`R(n)` 由「左半 `R(n-1)`、中间 `n`、右半 `R(n-1)`」组成，长度是 `2^n - 1`。

设 `mid = 2^(n-1)`：

- `k == mid` → 答案就是 `n`；
- `k < mid` → 答案在左半，递归求 `R(n-1)` 的第 `k` 项；
- `k > mid` → 答案在右半，递归求 `R(n-1)` 的第 `k - mid` 项。

`n = 1` 时直接返回 1。

## 标准答案（C++17）

```cpp
#include <iostream>

long long kth(int n, long long k) {
    if (n == 1) return 1;

    long long mid = 1LL << (n - 1);
    if (k == mid) return n;
    if (k < mid) return kth(n - 1, k);
    return kth(n - 1, k - mid);
}

int main() {
    int n;
    long long k;
    std::cin >> n >> k;
    std::cout << kth(n, k) << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`；
- 空间复杂度：`O(n)`（递归栈）。

## 易错点

- `2^(n-1)` 用 `int` 计算，`n = 60` 时溢出；用 `1LL << (n - 1)`；
- 右半的 `k` 忘记减 `mid`；
- 把 `mid` 当成 `2^(n-1) - 1`；
- `n = 60` 时递归深度 60，安全。