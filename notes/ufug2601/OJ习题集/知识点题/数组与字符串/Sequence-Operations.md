---
layout: default
title: Sequence Operations
nav_exclude: true
---

# Sequence Operations

难度：中等
知识点：数组与字符串；vector；插入删除；排序

## 题意

有 `N` 个独立测试用例。每个用例给一个整数序列和 `m` 个操作，按顺序处理。位置均为 1-based，指当前序列中的位置。

| 操作 | 含义 |
| --- | --- |
| `1 p x` | 在位置 `p` 插入 `x`，原位置及之后的元素后移；若当前长度为 `k`，`p = k + 1` 表示追加 |
| `2 p` | 删除位置 `p` 的元素 |
| `3` | 非降序排序 |
| `4` | 非升序排序 |
| `5` | 输出当前元素个数 |
| `6` | 逆序输出当前序列，但不修改序列 |

每个用例结束后，还要输出最终的序列（即使最后一个操作已经输出过）。空序列输出 `EMPTY`。不同用例之间不输出空行。

## 输入

第一行一个整数 `N`。

每个用例：第一行 `n m`，接着 `n` 个整数为初始序列，然后 `m` 个操作。输入中的空白可能包含换行，按 token 读入即可。

约束：`1 ≤ N ≤ 20`，`1 ≤ n, m ≤ 1000`，元素绝对值不超过 10000，序列长度不超过 2000。

## 输出

按操作顺序输出操作 5、6 的结果；每个用例最后输出最终序列。

## 样例

输入：

```
2
5 6
5 2 8 2 1
5
1 3 10
6
2 5
3
4
3 4
7 3 5
1 1 8
2 3
5
6
```

输出：

```
5
1 2 8 10 2 5
10 8 5 2 1
3
5 7 8
8 7 5
```

## 思路

用 `std::vector<int>` 保存序列：

- 插入：`a.insert(a.begin() + p - 1, x)`；
- 删除：`a.erase(a.begin() + p - 1)`；
- 排序：`sort(a.begin(), a.end())` 或 `sort(..., greater<int>())`；
- 操作 5：输出 `a.size()`；
- 操作 6：从后往前输出，不修改 `a`；
- 最后统一输出 `a`，空则 `EMPTY`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <functional>

void print_sequence(const std::vector<int>& a) {
    if (a.empty()) {
        std::cout << "EMPTY\n";
        return;
    }
    for (int i = 0; i < static_cast<int>(a.size()); ++i) {
        if (i > 0) std::cout << ' ';
        std::cout << a[i];
    }
    std::cout << '\n';
}

int main() {
    int cases;
    std::cin >> cases;

    while (cases--) {
        int n, m;
        std::cin >> n >> m;

        std::vector<int> a(n);
        for (int i = 0; i < n; ++i) std::cin >> a[i];

        while (m--) {
            int op;
            std::cin >> op;

            if (op == 1) {
                int p, x;
                std::cin >> p >> x;
                a.insert(a.begin() + p - 1, x);
            } else if (op == 2) {
                int p;
                std::cin >> p;
                a.erase(a.begin() + p - 1);
            } else if (op == 3) {
                std::sort(a.begin(), a.end());
            } else if (op == 4) {
                std::sort(a.begin(), a.end(), std::greater<int>());
            } else if (op == 5) {
                std::cout << a.size() << '\n';
            } else if (op == 6) {
                if (a.empty()) {
                    std::cout << "EMPTY\n";
                } else {
                    for (int i = static_cast<int>(a.size()) - 1; i >= 0; --i) {
                        if (i < static_cast<int>(a.size()) - 1) std::cout << ' ';
                        std::cout << a[i];
                    }
                    std::cout << '\n';
                }
            }
        }

        print_sequence(a);
    }
    return 0;
}
```

## 复杂度

- 插入/删除最坏 `O(n)`；排序 `O(n log n)`；其余 `O(1)` 或 `O(n)` 输出；
- 空间 `O(n)`。

## 易错点

- 操作 6 误修改序列；
- 位置从 0 开始算，导致插入/删除错位；
- 空序列输出格式不对；
- 多个用例之间多输出空行。