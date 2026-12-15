---
layout: default
title: Festival Budget Choices
nav_exclude: true
---

# Festival Budget Choices

难度：中等
知识点：递归与回溯；子集枚举

## 题意

有 `N` 个可选的报价，每个报价会使总成本变化一个整数。每个报价最多选一次，问有多少种选择方案的总变化恰好为 `T`。

选择顺序不重要；不同位置的报价视为不同，即使金额相同。空选择的总变化为 0。要求用递归实现。

## 输入

第一行两个整数 `N` 和 `T`（`0 ≤ N ≤ 20`）。

如果 `N > 0`，第二行包含 `N` 个整数，表示各报价的金额。

## 输出

一个整数：总变化恰好为 `T` 的选择方案数。

## 样例

输入：

```
4 0
3 -3 0 3
```

输出：

```
6
```

## 思路

对第 `i` 个报价做决策：

- 不选：递归到 `i + 1`，总和不交；
- 选：递归到 `i + 1`，总和加上该报价。

递归终点是处理完所有报价，判断总和是否等于 `T`。

`N ≤ 20`，最多约 `2^20` 种方案，可以接受。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

long long count_ways(const std::vector<int>& offers, int index, long long sum, long long target) {
    if (index == static_cast<int>(offers.size())) {
        return sum == target ? 1 : 0;
    }

    long long skip = count_ways(offers, index + 1, sum, target);
    long long take = count_ways(offers, index + 1, sum + offers[index], target);
    return skip + take;
}

int main() {
    int n;
    long long target;
    std::cin >> n >> target;

    std::vector<int> offers(n);
    for (int i = 0; i < n; ++i) std::cin >> offers[i];

    std::cout << count_ways(offers, 0, 0, target) << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(2^N)`；
- 空间复杂度：`O(N)`（递归栈）。

## 易错点

- `N = 0` 时仍然读第二行；
- 把“选/不选”写成循环组合，导致重复计数；
- 用 `int` 存方案数；虽然 `2^20` 在 `int` 内，但用 `long long` 更稳；
- 金额和 `T` 可能很大，累加用 `long long`。