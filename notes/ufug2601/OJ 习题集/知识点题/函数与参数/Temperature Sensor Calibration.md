---
layout: default
title: Temperature Sensor Calibration
nav_exclude: true
---

# Temperature Sensor Calibration

难度：简单
知识点：函数与参数；动态数组；指针

## 题意

一次校准有 `n` 个步骤：

- 第 1 步目标温度为 `start`；
- 之后每一步温度变化 `step` 度（可正、可负、可为 0）。

要求实现函数：

```cpp
int* create_array(int n, int start, int step);
```

用 `new` 分配长度为 `n` 的数组，填入每一步的目标温度，返回首元素指针。第 `i` 个元素（`0 ≤ i < n`）为 `start + i * step`。

主程序读入 `n`、`start`、`step`，调用函数，输出温度序列，最后用 `delete[]` 释放。

## 输入

一行三个整数 `n`、`start`、`step`。

约束：`1 ≤ n ≤ 100`，`-100 ≤ start ≤ 200`，`-10 ≤ step ≤ 10`。

## 输出

一行 `n` 个目标温度，以空格分隔。

## 样例

输入：

```
5 10 2
```

输出：

```
10 12 14 16 18
```

## 思路

- `new int[n]` 分配数组；
- 循环 `i = 0..n-1`，第 `i` 个元素填 `start + i * step`；
- 返回数组指针；
- 主程序遍历输出，最后 `delete[]`。

## 标准答案（C++17）

```cpp
#include <iostream>

int* create_array(int n, int start, int step) {
    int* values = new int[n];
    for (int i = 0; i < n; ++i) {
        values[i] = start + i * step;
    }
    return values;
}

int main() {
    int n, start, step;
    std::cin >> n >> start >> step;

    int* values = create_array(n, start, step);
    for (int i = 0; i < n; ++i) {
        if (i > 0) std::cout << ' ';
        std::cout << values[i];
    }
    std::cout << '\n';

    delete[] values;
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`；
- 空间复杂度：`O(n)`。

## 易错点

- 用局部数组并返回，导致悬空指针；必须 `new`；
- 忘记 `delete[]`；
- 第 `i` 个元素写成 `start + (i - 1) * step`，差一；
- 返回类型写成 `int` 而不是 `int*`。