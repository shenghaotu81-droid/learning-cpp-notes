---
layout: default
title: Voucher Combination Count
nav_exclude: true
---

# Voucher Combination Count

难度：中等
知识点：算法综合；完全背包；计数 DP

## 题意

给定代金券面额 `n` 和若干种菜品的价格（不同价格、均为正整数），每种菜可以点任意多次。求总价恰好为 `n` 的点菜方案数。

两种方案只要每种菜的数量相同就视为相同，顺序不同不算新方案。

## 输入

第一行一个正整数 `n`。

第二行若干正整数，表示菜品价格，按升序给出。

## 输出

一个整数：总价恰好为 `n` 的方案数。

## 样例

输入：

```
5
1 2 5
```

输出：

```
4
```

方案：`1+1+1+1+1`、`1+1+1+2`、`1+2+2`、`5`。

输入：

```
7
2 3 6
```

输出：

```
1
```

方案：`2+2+3`。

## 思路

这是「完全背包求方案数」：

- `dp[s]` 表示总价为 `s` 的方案数，`dp[0] = 1`；
- 对每种价格 `p`，按 `s = p..n` 正向更新 `dp[s] += dp[s-p]`；
- 外层枚举菜品、内层枚举金额，保证每种组合只算一次（与顺序无关）。

如果方案数很大，用 `long long`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>
#include <sstream>
#include <string>

int main() {
    int n;
    std::cin >> n;
    std::cin.ignore();

    std::string line;
    std::getline(std::cin, line);

    std::vector<int> prices;
    std::istringstream iss(line);
    int price;
    while (iss >> price) prices.push_back(price);

    std::vector<long long> dp(n + 1, 0);
    dp[0] = 1;

    for (int p : prices) {
        for (int s = p; s <= n; ++s) {
            dp[s] += dp[s - p];
        }
    }

    std::cout << dp[n] << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(m × n)`，`m` 为菜品数；
- 空间复杂度：`O(n)`。

## 易错点

- 外层金额、内层菜品，变成计顺序的排列数；
- `dp[0]` 没有初始化为 1；
- 用 `int` 存方案数，可能溢出；
- 读价格时只读了一个数，没读到整行。