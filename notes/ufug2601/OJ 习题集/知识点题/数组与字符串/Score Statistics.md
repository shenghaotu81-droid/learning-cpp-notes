---
layout: default
title: Score Statistics
nav_exclude: true
---

# Score Statistics

难度：简单
知识点：数组与字符串；遍历；统计

## 题意

给定 `N` 个学生的分数，计算总分、最高分、及格人数。分数不低于 60 为及格。

## 输入

第一行一个整数 `N`。

第二行 `N` 个整数，表示分数。

## 输出

一行三个整数：总分、最高分、及格人数，以空格分隔。

## 样例

输入：

```
6
58 90 60 100 75 42
```

输出：

```
425 100 4
```

## 思路

一次遍历同时维护四个量：总和、最大值、及格人数。最大值初值用第一个分数，避免全为负分时出错（本题分数非负，但这是通用写法）。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;

    std::vector<int> scores(n);
    for (int i = 0; i < n; ++i) std::cin >> scores[i];

    int sum = 0;
    int maximum = scores[0];
    int passed = 0;

    for (int x : scores) {
        sum += x;
        if (x > maximum) maximum = x;
        if (x >= 60) ++passed;
    }

    std::cout << sum << ' ' << maximum << ' ' << passed << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`；
- 空间复杂度：`O(n)`（存分数）；也可以边读边算做到 `O(1)`。

## 易错点

- 及格判断写成 `> 60`，漏掉 60；
- 最大值初值设为 0，遇到全负分出错；
- 输出顺序写成“最高分、总分、人数”。