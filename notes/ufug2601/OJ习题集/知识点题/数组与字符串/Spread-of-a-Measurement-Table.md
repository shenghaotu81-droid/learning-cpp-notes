---
layout: default
title: Spread of a Measurement Table
nav_exclude: true
---

# Spread of a Measurement Table

难度：中等
知识点：数组与字符串；二维数组；列统计

## 题意

一个气象网络把读数存在 `r` 行 `c` 列的表格中：每行是一个站点，每列是一个小时。

对每一列（小时），计算该列所有站点读数的最大值减最小值，称为这一小时的 **spread**。

要求：

1. 按小时顺序输出所有 spread；
2. 找出 spread 最大的小时；并列时选更早的小时；
3. 在这个小时中，找出读数最大的站点；并列时选更靠上（编号更小）的站点。

小时和站点都从 1 开始编号，表格不要求是方阵。

## 输入

第一行两个整数 `r`、`c`（`1 ≤ r, c ≤ 20`）。

接下来 `r` 行，每行 `c` 个整数，表示从站点 1 到 `r` 的读数；每个读数在 `-1000` 到 `1000` 之间。

## 输出

第一行：`c` 个 spread，以空格分隔；

第二行：`HOUR h`；

第三行：`STATION s`。

## 样例

输入：

```
2 3
1 2 3
4 5 6
```

输出：

```
3 3 3
HOUR 1
STATION 2
```

输入：

```
3 4
5 9 -2 7
8 9 4 1
5 3 4 7
```

输出：

```
3 6 6 6
HOUR 2
STATION 1
```

## 思路

- 读入二维数组；
- 对每列同时求最小值和最大值，得到 spread；
- 用 `>` 而不是 `>=` 更新最大 spread，并列时自然保留更早的小时；
- 在选中的小时里，从上到下扫描，用 `>` 更新最大读数，并列时保留更靠上的站点。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    int r, c;
    std::cin >> r >> c;

    std::vector<std::vector<int>> table(r, std::vector<int>(c));
    for (int i = 0; i < r; ++i) {
        for (int j = 0; j < c; ++j) {
            std::cin >> table[i][j];
        }
    }

    std::vector<int> spread(c, 0);
    int bestHour = 0;
    int bestSpread = -1;

    for (int j = 0; j < c; ++j) {
        int low = table[0][j];
        int high = table[0][j];
        for (int i = 1; i < r; ++i) {
            if (table[i][j] < low) low = table[i][j];
            if (table[i][j] > high) high = table[i][j];
        }
        spread[j] = high - low;
        if (spread[j] > bestSpread) {
            bestSpread = spread[j];
            bestHour = j;
        }
    }

    int bestStation = 0;
    for (int i = 1; i < r; ++i) {
        if (table[i][bestHour] > table[bestStation][bestHour]) {
            bestStation = i;
        }
    }

    for (int j = 0; j < c; ++j) {
        if (j > 0) std::cout << ' ';
        std::cout << spread[j];
    }
    std::cout << '\n';
    std::cout << "HOUR " << bestHour + 1 << '\n';
    std::cout << "STATION " << bestStation + 1 << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(r × c)`；
- 空间复杂度：`O(r × c)`。

## 易错点

- 把行当成小时、列当成站点；
- 并列最大 spread 时选了后面的小时；
- 并列最大读数时选了下面的站点；
- 输出编号忘记加 1；
- 行末多输出空格。