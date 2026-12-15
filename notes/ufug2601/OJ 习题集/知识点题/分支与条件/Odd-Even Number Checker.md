---
layout: default
title: Odd-Even Number Checker
nav_exclude: true
---

# Odd-Even Number Checker

难度：简单
知识点：分支与条件；函数

## 题意

读入一个整数 `n`，判断它是奇数还是偶数。要求把判断封装成函数 `bool is_even(int n)`，在 `main` 中调用它。

## 输入

一个整数 `n`。

## 输出

如果 `n` 是偶数，输出 `Even`；否则输出 `Odd`。

## 样例

输入：

```
6
```

输出：

```
Even
```

输入：

```
7
```

输出：

```
Odd
```

## 思路

整数对 2 取模：余数为 0 是偶数，否则是奇数。把这一步放进 `is_even`，`main` 只负责输入、调用和输出。

## 标准答案（C++17）

```cpp
#include <iostream>

bool is_even(int n) {
    return n % 2 == 0;
}

int main() {
    int n;
    std::cin >> n;
    std::cout << (is_even(n) ? "Even" : "Odd") << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 输出 `Odd` / `Even` 的大小写或拼写不一致；
- 把 `n % 2 == 0` 写成 `n % 2 = 0`；
- `n` 是负奇数时，`n % 2` 可能为 `-1`，判断 `== 0` 仍然正确。