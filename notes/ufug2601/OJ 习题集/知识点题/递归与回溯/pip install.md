---
layout: default
title: pip install
nav_exclude: true
---

# pip install

难度：中等
知识点：递归与回溯；图遍历；依赖关系

## 题意

有 `N` 个软件包，编号 1–N。安装包 `i` 时，必须同时安装它直接或间接依赖的所有包。问安装包 1 一共需要安装多少个包（包括包 1 本身）。

每个包只安装一次；依赖关系可能有环。

## 输入

第一行一个整数 `N`。

接下来 `N` 行，第 `i` 行先给出 `K_i`，再给出 `K_i` 个依赖包编号；`K_i = 0` 时该行只有一个 `0`。

## 输出

一个整数：从包 1 出发能到达的包数量。

## 样例

输入：

```
5
1 2
1 3
1 4
0
0
```

输出：

```
4
```

## 思路

把每个包看成一个节点，依赖看成有向边。从节点 1 出发做 DFS/BFS，统计访问到的不同节点数量即可。

用 `visited` 防止环导致死循环。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;

    std::vector<std::vector<int>> deps(n + 1);
    for (int i = 1; i <= n; ++i) {
        int k;
        std::cin >> k;
        deps[i].resize(k);
        for (int j = 0; j < k; ++j) std::cin >> deps[i][j];
    }

    std::vector<bool> visited(n + 1, false);
    std::vector<int> stack;
    stack.push_back(1);
    visited[1] = true;
    int count = 1;

    while (!stack.empty()) {
        int current = stack.back();
        stack.pop_back();

        for (int next : deps[current]) {
            if (!visited[next]) {
                visited[next] = true;
                ++count;
                stack.push_back(next);
            }
        }
    }

    std::cout << count << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(N + E)`，`E` 为依赖边数；
- 空间复杂度：`O(N + E)`。

## 易错点

- 把依赖方向弄反；
- 不记录 `visited`，有环时死循环；
- 重复计数同一个包；
- 包 1 本身忘记计入。