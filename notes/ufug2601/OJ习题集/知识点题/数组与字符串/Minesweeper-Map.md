---
layout: default
title: Minesweeper Map
nav_exclude: true
---

# Minesweeper Map

难度：中等
知识点：数组与字符串；二维数组；方向枚举

## 题意

给定若干张扫雷地图，每格是 `0`（无雷）或 `1`（有雷）。对每张地图输出：

1. 结果地图：有雷的格输出 `-1`；无雷的格输出它周围八个相邻格中的雷数（越界位置忽略）；
2. 再输出一行：周围雷数为 0 的无雷格个数（雷格不计入）。

多个测试用例之间不输出空行。

## 输入

第一行一个整数 `N`，表示测试用例数。

每个用例第一行 `n m`，接下来 `n` 行、每行 `m` 个 `0/1`。

约束：`1 ≤ N ≤ 20`，`1 ≤ n, m ≤ 100`。

## 输出

每个用例输出 `n` 行结果地图，每行 `m` 个整数；再输出一行「零邻居无雷格数」。

## 样例

输入：

```
1
3 3
0 1 0
0 0 0
1 0 0
```

输出：

```
1 -1 1
2 2 1
-1 1 0
1
```

## 思路

- 用二维数组存地图；
- 遍历每格，如果是雷，结果为 `-1`；
- 否则枚举八个方向 `(-1..1, -1..1)`（跳过 `(0,0)`），越界忽略，统计 `1` 的个数；
- 统计邻居为 0 的无雷格数量。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    int cases;
    std::cin >> cases;

    while (cases--) {
        int n, m;
        std::cin >> n >> m;

        std::vector<std::vector<int>> grid(n, std::vector<int>(m));
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < m; ++j)
                std::cin >> grid[i][j];

        int zero_neighbors = 0;
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < m; ++j) {
                if (j > 0) std::cout << ' ';

                if (grid[i][j] == 1) {
                    std::cout << -1;
                    continue;
                }

                int count = 0;
                for (int di = -1; di <= 1; ++di) {
                    for (int dj = -1; dj <= 1; ++dj) {
                        if (di == 0 && dj == 0) continue;
                        int ni = i + di, nj = j + dj;
                        if (ni >= 0 && ni < n && nj >= 0 && nj < m) {
                            count += grid[ni][nj];
                        }
                    }
                }
                std::cout << count;
                if (count == 0) ++zero_neighbors;
            }
            std::cout << '\n';
        }
        std::cout << zero_neighbors << '\n';
    }
    return 0;
}
```

## 复杂度

- 每个用例时间 `O(nm)`，每个格最多检查 8 个邻居；
- 空间 `O(nm)`。

## 易错点

- 把雷格也计入「零邻居」；
- 方向枚举时漏掉对角线或越界；
- 行末多输出空格；
- 多个用例之间多输出空行。