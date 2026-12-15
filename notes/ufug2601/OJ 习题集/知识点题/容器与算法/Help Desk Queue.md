---
layout: default
title: Help Desk Queue
nav_exclude: true
---

# Help Desk Queue

难度：简单
知识点：容器与算法；队列

## 题意

维护一个先到先服务的队列，初始为空。依次处理 `Q` 条命令：

- `ARRIVE id`：编号为 `id` 的访客加入队尾；同一编号可以重复出现；
- `SERVE`：输出队首编号并弹出；队列为空时输出 `EMPTY`；
- `FRONT`：输出队首编号但不弹出；为空时输出 `EMPTY`；
- `SIZE`：输出当前队列长度。

只对 `SERVE`、`FRONT`、`SIZE` 输出结果。

## 输入

第一行一个整数 `Q`（`1 ≤ Q ≤ 100000`）。

接下来 `Q` 行，每行一条命令。编号 `id` 为 1–10^9 的整数。

## 输出

按命令顺序，每个查询输出一行。

## 样例

输入：

```
9
ARRIVE 101
ARRIVE 205
FRONT
SERVE
ARRIVE 309
SERVE
SIZE
SERVE
SERVE
```

输出：

```
101
101
205
1
309
EMPTY
```

## 思路

用 `std::queue<int>` 保存访客：

- `ARRIVE` → `push`；
- `SERVE` → 非空时输出 `front()` 再 `pop()`；
- `FRONT` → 非空时输出 `front()`；
- `SIZE` → 输出 `size()`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <queue>
#include <string>

int main() {
    int q;
    std::cin >> q;

    std::queue<int> waiting;
    while (q--) {
        std::string command;
        std::cin >> command;

        if (command == "ARRIVE") {
            int id;
            std::cin >> id;
            waiting.push(id);
        } else if (command == "SERVE") {
            if (waiting.empty()) {
                std::cout << "EMPTY\n";
            } else {
                std::cout << waiting.front() << '\n';
                waiting.pop();
            }
        } else if (command == "FRONT") {
            std::cout << (waiting.empty() ? "EMPTY" : std::to_string(waiting.front())) << '\n';
        } else if (command == "SIZE") {
            std::cout << waiting.size() << '\n';
        }
    }
    return 0;
}
```

## 复杂度

- 每条命令均摊 `O(1)`；
- 空间 `O(Q)`。

## 易错点

- `SERVE` 前忘记判空；
- `FRONT` 后误弹出元素；
- 同一 `id` 多次 `ARRIVE` 时要当多个条目处理。