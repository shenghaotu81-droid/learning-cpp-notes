---
layout: default
title: Reverse an Array
nav_exclude: true
---

# Reverse an Array

难度：简单
知识点：指针与引用；数组

## 题意

给定 `n` 个整数组成的数组，要求**原地**反转元素的顺序。

需要实现两个函数：

```cpp
void swap_by_reference(int& a, int& b);
void reverse_array(int* arr, int n);
```

要求：

1. `swap_by_reference` 使用**引用参数**交换两个整数的值；
2. `reverse_array` 通过**指针参数**反转数组；
3. `reverse_array` 内部必须调用 `swap_by_reference` 完成元素交换；
4. 不得创建额外数组，不得使用 `std::reverse` 或 `std::swap`。

## 输入

第一行一个整数 `n`（`n ≥ 1`）。

第二行 `n` 个整数，表示数组元素，以空格分隔。

## 输出

一行 `n` 个整数，表示反转后的数组，以空格分隔。

## 样例

输入：

```
5
1 2 3 4 5
```

输出：

```
5 4 3 2 1
```

## 思路

反转数组只需要把第 `i` 个元素与第 `n - 1 - i` 个元素交换，`i` 从 `0` 走到中间位置即可。

- 交换次数是 `n / 2`（向下取整）；
- 循环条件可以写成 `i < n / 2`，也可以写成 `i < (n + 1) / 2`；
- 每次交换调用 `swap_by_reference`，不引入额外数组；
- 数组用指针 `arr` 传入，`arr[i]` 等价于 `*(arr + i)`。

## 标准答案（C++17）

```cpp
#include <iostream>

void swap_by_reference(int& a, int& b) {
    int temp = a;
    a = b;
    b = temp;
}

void reverse_array(int* arr, int n) {
    for (int i = 0; i < n / 2; ++i) {
        swap_by_reference(arr[i], arr[n - 1 - i]);
    }
}

int main() {
    int n;
    std::cin >> n;

    int* arr = new int[n];
    for (int i = 0; i < n; ++i) {
        std::cin >> arr[i];
    }

    reverse_array(arr, n);

    for (int i = 0; i < n; ++i) {
        if (i > 0) std::cout << ' ';
        std::cout << arr[i];
    }
    std::cout << '\n';

    delete[] arr;
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`，每个元素最多参与一次交换；
- 空间复杂度：`O(1)`，只使用临时变量，没有额外数组。

## 易错点

- 循环上界写成 `i < n`：会把数组再反转回去，等于没变；
- 写成 `i <= n / 2`：`n` 为偶数时中间两个元素会被重复交换；
- `n` 为奇数时，中间元素不需要交换，`i < n / 2` 正好跳过它；
- 交换时忘记调用 `swap_by_reference`，直接写 `arr[i] = arr[n - 1 - i]`，会丢失一个值；
- 使用 `std::swap` 或 `std::reverse` 会违反题目限制。