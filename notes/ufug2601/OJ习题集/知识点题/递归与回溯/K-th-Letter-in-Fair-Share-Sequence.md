---
layout: default
title: K-th Letter in Fair-Share Sequence
nav_exclude: true
---

# K-th Letter in Fair-Share Sequence

难度：中等
知识点：递归与回溯；分治；位运算

## 题意

序列 `T(n)` 递归定义：

```
T(0) = "A"
T(n) = T(n-1) + swap(T(n-1))   (n > 0)
```

其中 `swap` 把每个 `A` 换成 `B`、每个 `B` 换成 `A`。

给定 `n` 和 `k`，输出 `T(n)` 的第 `k` 个字符（从 1 开始）。

## 输入

一行两个整数 `n`、`k`。

约束：`0 ≤ n ≤ 60`，`1 ≤ k ≤ 2^n`。

## 输出

一个字符：`A` 或 `B`。

## 样例

输入：

```
2 3
```

输出：

```
B
```

输入：

```
3 7
```

输出：

```
A
```

## 思路

`T(n)` 长度是 `2^n`，前一半是 `T(n-1)`，后一半是 `swap(T(n-1))`。

设 `half = 2^(n-1)`：

- `k ≤ half`：答案在左半，递归求 `T(n-1)` 的第 `k` 个；
- `k > half`：答案在右半，递归求 `T(n-1)` 的第 `k - half` 个，并把结果翻转（`A↔B`）。

`n = 0` 时返回 `A`。

## 标准答案（C++17）

```cpp
#include <iostream>

char kth(int n, long long k) {
    if (n == 0) return 'A';

    long long half = 1LL << (n - 1);
    if (k <= half) {
        return kth(n - 1, k);
    }

    char ch = kth(n - 1, k - half);
    return ch == 'A' ? 'B' : 'A';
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
- 空间复杂度：`O(n)`。

## 易错点

- `2^(n-1)` 用 `int` 计算，`n = 60` 溢出；用 `1LL << (n-1)`；
- 右半递归时忘记减 `half`；
- 右半忘记翻转；
- `n = 0` 时访问 `1LL << -1`。