---
layout: default
title: Sharing Snack Bags
nav_exclude: true
---

# Sharing Snack Bags

难度：中等
知识点：数组与字符串；哈希计数；同余

## 题意

有 `n` 袋糖果，第 `i` 袋有 `a_i` 颗。选择两袋**不同**的糖果，把它们全部糖果平均分给 `k` 个人，要求每人所得相同且无剩余。

这等价于：两袋糖果总数是 `k` 的倍数。问有多少种不同的选法（两袋互换只算一种）。

## 输入

第一行两个整数 `n`、`k`。

第二行 `n` 个整数 `a_i`。

约束：`2 ≤ n ≤ 50000`，`1 ≤ k ≤ 10^9`，`0 ≤ a_i ≤ 10^9`。

## 输出

一个整数：满足条件的无序对数量。

## 样例

输入：

```
4 3
1 2 3 6
```

输出：

```
2
```

## 思路

两袋之和是 `k` 的倍数，等价于它们的余数之和是 `k` 的倍数。

遍历数组，维护每个余数已经出现的次数：

- 当前余数 `r = a_i % k`；
- 需要的配对余数是 `(k - r) % k`；
- 把该余数的已出现次数累加到答案；
- 再把当前余数计数加一。

`k` 可能很大，不能用数组，用 `unordered_map<long long, long long>`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <unordered_map>

int main() {
    int n;
    long long k;
    std::cin >> n >> k;

    std::unordered_map<long long, long long> count;
    long long answer = 0;

    for (int i = 0; i < n; ++i) {
        long long a;
        std::cin >> a;
        long long r = a % k;
        long long need = (k - r) % k;
        answer += count[need];
        ++count[r];
    }

    std::cout << answer << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：平均 `O(n)`；
- 空间复杂度：`O(n)`。

## 易错点

- 双重循环枚举所有对，`n = 50000` 时超时；
- 用数组存余数，`k` 可达 `10^9`，内存不够；
- 把有序对当无序对，答案翻倍；
- 两袋相同时没有排除（代码按先查询后插入，天然只统计不同袋）。