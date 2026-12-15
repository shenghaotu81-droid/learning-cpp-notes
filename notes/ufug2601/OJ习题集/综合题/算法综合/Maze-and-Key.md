---
layout: default
title: Maze and Key
nav_exclude: true
---

# Maze and Key

难度：中等
知识点：算法综合；BFS；状态搜索

## 题意

一个 `N × M` 迷宫，格子类型：

- `S`：起点；
- `E`：终点；
- `.`：空地；
- `#`：墙，不能进入；
- `K`：钥匙，至多一个；进入后永久获得钥匙；
- `D`：门，可能有多个；有钥匙才能进入，钥匙不会被消耗。

每次上下左右走一格，不能越界。可以重复经过格子。求从 `S` 到 `E` 的最少步数；无法到达输出 `-1`。

## 输入

第一行 `N M`。

接下来 `N` 行，每行 `M` 个字符。

约束：`1 ≤ N, M ≤ 100`，`N × M ≥ 2`，只含上述六种字符。

## 输出

最少步数，或 `-1`。

## 样例

输入：

```
3 5
S.D.E
.####
.K###
```

输出：

```
10
```

## 思路

状态除了位置，还要记录「是否拿到钥匙」，所以 `dist[r][c][hasKey]`。

从起点 `(sr, sc, 0)` 做 BFS：

- 遇到 `#` 跳过；
- 遇到 `D` 且没有钥匙跳过；
- 遇到 `K`，进入后 `hasKey = 1`；
- 到 `E` 直接返回当前距离。

每个状态最多入队一次，`O(NM)`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <queue>
#include <string>
#include <vector>

struct State {
    int r, c, key, dist;
};

int main() {
    int n, m;
    std::cin >> n >> m;

    std::vector<std::string> grid(n);
    for (int i = 0; i < n; ++i) std::cin >> grid[i];

    int sr = 0, sc = 0;
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            if (grid[i][j] == 'S') { sr = i; sc = j; }
        }
    }

    std::vector<std::vector<std::vector<int>>> dist(
        n, std::vector<std::vector<int>>(m, std::vector<int>(2, -1)));

    std::queue<State> q;
    q.push({sr, sc, 0, 0});
    dist[sr][sc][0] = 0;

    int dr[4] = {-1, 1, 0, 0};
    int dc[4] = {0, 0, -1, 1};

    while (!q.empty()) {
        State cur = q.front();
        q.pop();

        if (grid[cur.r][cur.c] == 'E') {
            std::cout << cur.dist << '\n';
            return 0;
        }

        for (int d = 0; d < 4; ++d) {
            int nr = cur.r + dr[d];
            int nc = cur.c + dc[d];

            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == '#') continue;
            if (grid[nr][nc] == 'D' && cur.key == 0) continue;

            int nk = cur.key || (grid[nr][nc] == 'K');
            if (dist[nr][nc][nk] != -1) continue;

            dist[nr][nc][nk] = cur.dist + 1;
            q.push({nr, nc, nk, cur.dist + 1});
        }
    }

    std::cout << -1 << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(NM)`；
- 空间复杂度：`O(NM)`。

## 易错点

- 状态只记位置，不记钥匙，导致重复/错误；
- 有钥匙后没有更新 `hasKey`；
- 把 `D` 当成永远不能进；
- 起点/终点判断时机不对；
- BFS 入队前不检查 `dist`，状态爆炸。