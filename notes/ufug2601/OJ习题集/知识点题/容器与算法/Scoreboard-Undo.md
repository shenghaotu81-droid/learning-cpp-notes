---
layout: default
title: Scoreboard Undo
nav_exclude: true
---

# Scoreboard Undo

难度：中等
知识点：容器与算法；栈

## 题意

分数初始为 0，依次处理命令：

- `ADD x`：把整数 `x` 加到当前分数；`x` 可正、可负、可为 0；
- `UNDO`：撤销最近一次尚未撤销的 `ADD`；如果没有可撤销的 `ADD`，什么也不做；
- `QUERY`：输出当前分数。

只有 `ADD` 可以被撤销，撤销后不可重做。`QUERY` 不改变分数和历史。

## 输入

第一行一个整数 `Q`（`1 ≤ Q ≤ 100000`）。

接下来 `Q` 行，每行一条命令。`ADD` 的 `x` 范围 `-1000` 到 `1000`。

## 输出

每个 `QUERY` 输出一行当前分数。

## 样例

输入：

```
8
ADD 5
ADD -2
QUERY
UNDO
QUERY
UNDO
UNDO
QUERY
```

输出：

```
3
5
0
```

## 思路

用栈保存所有仍生效的 `ADD`，同时维护当前分数：

- `ADD x`：当前分数加 `x`，并把 `x` 压栈；
- `UNDO`：栈非空时弹出栈顶 `x`，当前分数减 `x`；
- `QUERY`：输出当前分数。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <stack>
#include <string>

int main() {
    int q;
    std::cin >> q;

    std::stack<int> history;
    long long score = 0;

    while (q--) {
        std::string command;
        std::cin >> command;

        if (command == "ADD") {
            int x;
            std::cin >> x;
            score += x;
            history.push(x);
        } else if (command == "UNDO") {
            if (!history.empty()) {
                score -= history.top();
                history.pop();
            }
        } else if (command == "QUERY") {
            std::cout << score << '\n';
        }
    }
    return 0;
}
```

## 复杂度

- 每条命令均摊 `O(1)`；
- 空间 `O(Q)`。

## 易错点

- `UNDO` 时忘记把分数减回去；
- 用 `int` 存分数，大量 `ADD` 可能溢出；用 `long long`；
- `UNDO` 在栈空时误输出或报错；题目要求什么也不做。