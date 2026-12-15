---
layout: default
title: Little Apple
nav_exclude: true
---

# Little Apple

难度：中等
知识点：循环与枚举；模拟；线性筛除

## 题意

有 `n` 个苹果排成一行，编号 1–n。每天从最左边开始，取走第 1、4、7、…… 个苹果（即位置 `1, 4, 7, ...`），剩下的苹果按原顺序重新排成一行。

问多少天可以取完所有苹果。

## 输入

一个整数 `n`（`1 ≤ n ≤ 10^6`）。

## 输出

一个正整数：取完所需天数。

## 样例

输入：

```
8
```

输出：

```
5
```

## 思路

直接按天模拟，但不要在原数组上反复删除（那样是 `O(n²)`）。

每天新建一个数组，只保留那些**位置不是 1、4、7、…** 的苹果，然后进入下一天。

每天剩余数量约为原来的 `2/3`，总处理量是 `n + 2n/3 + 4n/9 + … = O(n)`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;

    std::vector<int> apples(n);
    for (int i = 0; i < n; ++i) apples[i] = i + 1;

    int days = 0;
    while (!apples.empty()) {
        std::vector<int> next;
        next.reserve(apples.size());

        for (int i = 0; i < static_cast<int>(apples.size()); ++i) {
            // 1-based 位置 i+1；取走位置 % 3 == 1 的苹果
            if ((i + 1) % 3 != 1) {
                next.push_back(apples[i]);
            }
        }

        apples.swap(next);
        ++days;
    }

    std::cout << days << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`（几何级数）；
- 空间复杂度：`O(n)`。

## 易错点

- 在原数组上 `erase`，每天都是 `O(n)`，总计 `O(n²)`；
- 位置从 0 开始算，导致取错苹果；
- 取走条件写成 `% 3 == 0`；
- 忘记每天重建数组后交换。