---
layout: default
title: Base-10 to Base-n
nav_exclude: true
---

# Base-10 to Base-n

难度：简单
知识点：循环与枚举；进制转换

## 题意

给定一个十进制正整数和一个进制 `n`（`1 < n < 10`），把它转换成 `n` 进制并输出。

## 输入

第一行一个正整数，范围 `1` 到 `9,999,999,999`。

第二行一个整数 `n`，满足 `1 < n < 10`。

## 输出

输出该数在 `n` 进制下的表示，不带前导零。

## 样例

输入：

```
255
2
```

输出：

```
11111111
```

输入：

```
95
9
```

输出：

```
115
```

## 思路

十进制转任意进制用「除基取余、逆序排列」：

1. 反复用 `value % n` 取当前最低位；
2. `value /= n`；
3. 余数依次压栈/存入数组；
4. 逆序输出。

输入最大约 `10^10`，超过 `int` 范围，必须用 `long long`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    long long value;
    int base;
    std::cin >> value >> base;

    std::vector<int> digits;
    while (value > 0) {
        digits.push_back(static_cast<int>(value % base));
        value /= base;
    }

    for (int i = static_cast<int>(digits.size()) - 1; i >= 0; --i) {
        std::cout << digits[i];
    }
    std::cout << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(log_n value)`；
- 空间复杂度：`O(log_n value)` 存各位数字。

## 易错点

- 用 `int` 读入，超过 `2^31` 的值会溢出；
- 输出顺序没有反转；
- `value` 为 0 时循环不执行；本题输入为正整数，但如果要处理 0 应单独输出 `0`；
- `n < 10` 所以不需要字母数字，直接输出 `0–9`。