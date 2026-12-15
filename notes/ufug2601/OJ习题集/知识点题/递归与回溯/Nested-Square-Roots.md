---
layout: default
title: Nested Square Roots
nav_exclude: true
---

# Nested Square Roots

难度：简单
知识点：递归与回溯；迭代；浮点格式化

## 题意

给定实数 `x` 和正整数 `n`，按以下规则计算：

- 初始值 `value = sqrt(1 + x)`；
- 对 `i = 2, 3, ..., n`，依次执行 `value = sqrt(i + value)`。

当 `n = 1` 时，结果就是 `sqrt(1 + x)`。

## 输入

一行：实数 `x` 和正整数 `n`，以空格分隔。

约束：`1 ≤ x ≤ 10`，`1 ≤ n ≤ 10`。

## 输出

输出最终结果，保留两位小数。

## 样例

输入：

```
4.2 10
```

输出：

```
3.68
```

## 思路

用一个 `double` 保存当前值，先算 `sqrt(1 + x)`，再循环 `i = 2..n` 更新为 `sqrt(i + value)`。中间值保持双精度，最后才用 `fixed << setprecision(2)` 输出。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <cmath>
#include <iomanip>

int main() {
    double x;
    int n;
    std::cin >> x >> n;

    double value = std::sqrt(1.0 + x);
    for (int i = 2; i <= n; ++i) {
        value = std::sqrt(i + value);
    }

    std::cout << std::fixed << std::setprecision(2) << value << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n)`；
- 空间复杂度：`O(1)`。

## 易错点

- 循环从 1 开始，重复开方；
- 每步都四舍五入，误差累积；
- 忘记 `fixed`，输出格式不对；
- `sqrt` 的整数参数写成整数除法。