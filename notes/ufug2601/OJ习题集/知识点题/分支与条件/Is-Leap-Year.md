---
layout: default
title: Is Leap Year
nav_exclude: true
---

# Is Leap Year

难度：简单
知识点：分支与条件；取模运算

## 题意

给定一个非负整数年份，判断它是否为闰年。闰年满足以下任一条件：

1. 能被 400 整除；
2. 能被 4 整除，但不能被 100 整除。

## 输入

一个非负整数 `year`。

## 输出

闰年输出 `Leap`，否则输出 `Not`。

## 样例

输入：

```
1980
```

输出：

```
Leap
```

输入：

```
1999
```

输出：

```
Not
```

## 思路

条件直接翻译成表达式：

```
(year % 400 == 0) || (year % 4 == 0 && year % 100 != 0)
```

年份 0 也能被 400 整除，按定义输出 `Leap`。

## 标准答案（C++17）

```cpp
#include <iostream>

int main() {
    int year;
    std::cin >> year;

    bool leap = (year % 400 == 0) ||
                (year % 4 == 0 && year % 100 != 0);
    std::cout << (leap ? "Leap" : "Not") << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 只判断 `year % 4 == 0`，把 1900 这类整百年误判为闰年；
- 忘记 400 的优先级；
- 输出写成 `Yes` / `No` 或大小写不一致。