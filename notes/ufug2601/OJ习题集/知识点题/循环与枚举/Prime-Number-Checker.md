---
layout: default
title: Prime Number Checker
nav_exclude: true
---

# Prime Number Checker

难度：简单
知识点：循环与枚举；函数

## 题意

读入一个正整数 `n`，判断它是否为质数。要求实现函数 `bool is_prime(int n)`，在 `main` 中调用它。

质数是大于 1、且只能被 1 和自身整除的整数。

## 输入

一个正整数 `n`。

## 输出

如果 `n` 是质数，输出 `Yes`；否则输出 `No`。

## 样例

输入：

```
17
```

输出：

```
Yes
```

输入：

```
1
```

输出：

```
No
```

## 思路

- `n ≤ 1` 不是质数；
- 从 `2` 枚举到 `⌊√n⌋`，只要有一个数能整除 `n`，就不是质数；
- 用 `i * i <= n` 作为循环条件，避免浮点误差，也避免多枚举。

## 标准答案（C++17）

```cpp
#include <iostream>

bool is_prime(int n) {
    if (n <= 1) return false;
    for (int i = 2; i * i <= n; ++i) {
        if (n % i == 0) return false;
    }
    return true;
}

int main() {
    int n;
    std::cin >> n;
    std::cout << (is_prime(n) ? "Yes" : "No") << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(√n)`；
- 空间复杂度：`O(1)`。

## 易错点

- 忘记处理 `n ≤ 1`；
- 循环从 `1` 或 `0` 开始，导致误判；
- 用 `i < n` 枚举到 `n - 1`，可以做但慢；
- 用 `sqrt(n)` 时浮点误差可能漏掉边界，`i * i <= n` 更稳。