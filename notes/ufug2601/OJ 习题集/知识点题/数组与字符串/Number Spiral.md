---
layout: default
title: Number Spiral
nav_exclude: true
---

# Number Spiral

难度：中等
知识点：数组与字符串；二维数组；模拟

## 题意

用 `1` 到 `r × c` 填满一个 `r` 行 `c` 列的表，每个数恰好用一次。

从左上角开始填 `1`，先向右走；之后每次填连续的下一个数。如果下一步越界或已填过，就顺时针转向：右 → 下 → 左 → 上 → 右……直到填满。

## 输入

两个整数 `r`、`c`（`1 ≤ r, c ≤ 100`）。

## 输出

`r` 行，每行 `c` 个整数，以空格分隔，行末无多余空格。

## 样例

输入：

```
3 4
```

输出：

```
1 2 3 4
10 11 12 5
9 8 7 6
```

输入：

```
1 4
```

输出：

```
1 2 3 4
```

## 思路

按方向数组 `(0,1)`、`(1,0)`、`(0,-1)`、`(-1,0)` 模拟：

- 当前位置填当前数；
- 尝试沿当前方向走一步；
- 如果下一步越界或已填，方向 `(d + 1) % 4`，再走；
- 重复 `r * c` 次。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    int r, c;
    std::cin >> r >> c;

    std::vector<std::vector<int>> table(r, std::vector<int>(c, 0));
    int dr[4] = {0, 1, 0, -1};
    int dc[4] = {1, 0, -1, 0};

    int row = 0, col = 0, dir = 0;
    for (int value = 1; value <= r * c; ++value) {
        table[row][col] = value;

        int nr = row + dr[dir];
        int nc = col + dc[dir];
        if (nr < 0 || nr >= r || nc < 0 || nc >= c || table[nr][nc] != 0) {
            dir = (dir + 1) % 4;
            nr = row + dr[dir];
            nc = col + dc[dir];
        }
        row = nr;
        col = nc;
    }

    for (int i = 0; i < r; ++i) {
        for (int j = 0; j < c; ++j) {
            if (j > 0) std::cout << ' ';
            std::cout << table[i][j];
        }
        std::cout << '\n';
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(rc)`；
- 空间复杂度：`O(rc)`。

## 易错点

- 方向更新写成逆时针；
- 只检查越界、不检查已填，导致覆盖；
- 只有一行或一列时转向逻辑失效；
- 行末多输出空格。