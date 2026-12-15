---
layout: default
title: Month to Season
nav_exclude: true
---

# Month to Season

难度：简单
知识点：分支与条件；分类讨论

## 题意

给定月份编号 `m`（1–12），输出它对应的北半球季节：

- 12、1、2：`Winter`
- 3、4、5：`Spring`
- 6、7、8：`Summer`
- 9、10、11：`Autumn`

如果 `m` 不在 1–12 范围内，输出 `Invalid month`。

## 输入

一个整数 `m`。

## 输出

对应季节名，或 `Invalid month`。

## 样例

输入：

```
10
```

输出：

```
Autumn
```

输入：

```
30
```

输出：

```
Invalid month
```

## 思路

先判断非法范围，再按区间分类。注意 `12` 属于冬季，不能简单用 `m / 3` 分组。

## 标准答案（C++17）

```cpp
#include <iostream>

int main() {
    int m;
    std::cin >> m;

    if (m < 1 || m > 12) {
        std::cout << "Invalid month\n";
    } else if (m == 12 || m == 1 || m == 2) {
        std::cout << "Winter\n";
    } else if (m <= 5) {
        std::cout << "Spring\n";
    } else if (m <= 8) {
        std::cout << "Summer\n";
    } else {
        std::cout << "Autumn\n";
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(1)`；
- 空间复杂度：`O(1)`。

## 易错点

- 忘记 `12` 属于冬季；
- 先分类再判非法，导致 `30` 落入某个季节；
- 输出大小写或拼写不一致。