---
layout: default
title: Grade Calculator
nav_exclude: true
---

# Grade Calculator

难度：简单
知识点：分支与条件；函数

## 题意

读入一个整数分数 `score`，输出对应的等级字符。要求实现函数 `char get_grade(int score)`，在 `main` 中调用。

| 分数 | 等级 |
| --- | --- |
| 90–100 | `A` |
| 80–89 | `B` |
| 70–79 | `C` |
| 60–69 | `D` |
| 0–59 | `F` |
| 其他 | `X` |

## 输入

一个整数 `score`。

## 输出

一个字符：等级，或 `X`。

## 样例

输入：

```
85
```

输出：

```
B
```

## 思路

先处理越界分数，再按从高到低的区间判断。顺序不能乱：如果先写 `score >= 60`，90 分也会被归到 `D`。

## 标准答案（C++17）

```cpp
#include <iostream>

char get_grade(int score) {
    if (score < 0 || score > 100) return 'X';
    if (score >= 90) return 'A';
    if (score >= 80) return 'B';
    if (score >= 70) return 'C';
    if (score >= 60) return 'D';
    return 'F';
}

int main() {
    int score;
    std::cin >> score;
    std::cout << get_grade(score) << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 区间顺序写反，导致高分落入低档；
- 漏掉越界返回 `X`；
- 把字符 `'A'` 写成字符串 `"A"`。