---
layout: default
title: Array Sum and Maximum
nav_exclude: true
---

# Array Sum and Maximum

难度：简单
知识点：函数与参数；引用；指针；数组

## 题意

给定长度为 `n` 的整数数组，计算所有元素的和与最大值。要求实现函数：

```cpp
void find_sum_max(const int arr[], int n, int& sum, int* maximum);
```

- `sum` 用引用返回和；
- `maximum` 用指针返回最大值；
- 函数不修改输入数组。

## 输入

第一行一个整数 `n`（`n ≥ 1`）。

第二行 `n` 个整数，表示数组元素。

## 输出

一行两个整数：数组和、最大值，以空格分隔。

## 样例

输入：

```
5
3 8 1 7 4
```

输出：

```
23 8
```

## 思路

一次遍历同时维护两个结果：

- `sum` 累加每个元素；
- `maximum` 先设为 `arr[0]`，之后遇到更大值就更新。

题目保证和在 `int` 范围内。

## 标准答案（C++17）

```cpp
#include <iostream>

void find_sum_max(const int arr[], int n, int& sum, int* maximum) {
    sum = 0;
    *maximum = arr[0];
    for (int i = 0; i < n; ++i) {
        sum += arr[i];
        if (arr[i] > *maximum) {
            *maximum = arr[i];
        }
    }
}

int main() {
    int n;
    std::cin >> n;

    int* arr = new int[n];
    for (int i = 0; i < n; ++i) std::cin >> arr[i];

    int sum = 0;
    int maximum = 0;
    find_sum_max(arr, n, sum, &maximum);

    std::cout << sum << ' ' << maximum << '\n';
    delete[] arr;
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`；
- 空间复杂度：`O(1)`（不计输入数组）。

## 易错点

- 最大值初值设为 `0`，数组全为负数时得到错误结果；应从 `arr[0]` 开始；
- 把 `sum` 写成值传递，调用者拿不到结果；
- 把 `maximum` 写成引用来传 `int*`，类型不匹配。