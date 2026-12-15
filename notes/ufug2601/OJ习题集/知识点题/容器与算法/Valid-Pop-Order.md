---
layout: default
title: Valid Pop Order
nav_exclude: true
---

# Valid Pop Order

难度：中等
知识点：容器与算法；栈；模拟

## 题意

一个栈初始为空，数字 `1, 2, ..., N` 按顺序各入栈一次；在入栈过程中或全部入栈后，可以随时弹出栈顶。

给定一个 `1..N` 的排列，判断能否通过上述操作，让弹出顺序恰好等于这个排列。

## 输入

第一行一个整数 `T`，表示查询数。

每个查询两行：第一行 `N`；第二行 `N` 个整数，是 `1..N` 的一个排列。

约束：`1 ≤ T ≤ 20`，`1 ≤ N ≤ 100000`，所有查询的 `N` 之和不超过 200000。

## 输出

每个查询输出 `YES` 或 `NO`。

## 样例

输入：

```
2
5
4 5 3 2 1
5
3 1 2 5 4
```

输出：

```
YES
NO
```

## 思路

按目标顺序模拟：

- 维护 `next_push`，表示下一个应入栈的数；
- 对目标中的每个 `x`：
    - 当栈顶不是 `x` 且还有数可入栈时，不断把 `next_push` 压栈；
    - 如果栈顶等于 `x`，弹出；否则说明无法得到该顺序，输出 `NO`；
- 全部目标处理完则输出 `YES`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <vector>
#include <stack>

int main() {
    int t;
    std::cin >> t;

    while (t--) {
        int n;
        std::cin >> n;

        std::vector<int> target(n);
        for (int i = 0; i < n; ++i) std::cin >> target[i];

        std::stack<int> st;
        int next_push = 1;
        bool possible = true;

        for (int x : target) {
            while ((st.empty() || st.top() != x) && next_push <= n) {
                st.push(next_push++);
            }
            if (!st.empty() && st.top() == x) {
                st.pop();
            } else {
                possible = false;
                break;
            }
        }

        std::cout << (possible ? "YES" : "NO") << '\n';
    }
    return 0;
}
```

## 复杂度

- 每个查询 `O(N)`，每个数最多入栈、出栈一次；
- 空间 `O(N)`。

## 易错点

- 只比较栈顶，不继续入栈；
- 忘记入栈顺序必须是 `1..N`；
- 在无法匹配时没有退出，后续状态混乱；
- 多组查询忘记清空栈。