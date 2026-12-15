---
layout: default
title: Falling Blocks
nav_exclude: true
---

# Falling Blocks

难度：中等
知识点：模拟与实现；二维数组；重力模拟

## 题意

一个 `r` 行 `c` 列的棋盘，每格是：

- `.`：空；
- `o`：可移动方块；
- `#`：固定隔板。

方块受重力垂直下落，直到碰到棋盘底部、隔板或另一个方块。方块不能横向移动，也不能穿过隔板。输出稳定后的棋盘。

## 输入

第一行两个整数 `r`、`c`。

接下来 `r` 行，每行 `c` 个字符，表示棋盘（从上到下）。

约束：`1 ≤ r, c ≤ 200`。

## 输出

`r` 行，每行 `c` 个字符，表示最终棋盘，不加空格。

## 样例

输入：

```
5 4
o..#
.o..
.#o.
o..o
..#.
```

输出：

```
...#
.o..
.#..
o.o.
o.#o
```

## 思路

按列独立处理：

- 从下往上扫描，把隔板之间的每一段格子看作一个「容器」；
- 统计这一段里的方块数，从段底部向上依次放回；
- 隔板位置保持不变；
- 这样方块只会往下落到当前段底部或已有方块上。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>
#include <string>

int main() {
    int r, c;
    std::cin >> r >> c;

    std::vector<std::string> grid(r);
    for (int i = 0; i < r; ++i) std::cin >> grid[i];

    std::vector<std::string> result(r, std::string(c, '.'));

    for (int col = 0; col < c; ++col) {
        int shelf = r;   // 当前段的下边界（不含）

        for (int row = r - 1; row >= -1; --row) {
            if (row == -1 || grid[row][col] == '#') {
                int write = shelf - 1;
                for (int j = shelf - 1; j > row; --j) {
                    if (grid[j][col] == 'o') {
                        result[write][col] = 'o';
                        --write;
                    }
                }
                if (row >= 0) result[row][col] = '#';
                shelf = row;
            }
        }
    }

    for (const std::string& line : result) {
        std::cout << line << '\n';
    }
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(r × c)`；
- 空间复杂度：`O(r × c)`。

## 易错点

- 逐行下落模拟，效率低且容易覆盖；应按列处理；
- 把隔板也当成方块移动；
- 多段隔板之间的方块混在一起；
- 忘记处理最上面一段（用 `row == -1` 作为边界）。