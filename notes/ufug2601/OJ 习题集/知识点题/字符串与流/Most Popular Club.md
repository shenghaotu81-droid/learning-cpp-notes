---
layout: default
title: Most Popular Club
nav_exclude: true
---

# Most Popular Club

难度：简单
知识点：字符串与流；映射；计数

## 题意

给定 `n` 张选票，每张写一个俱乐部名字。票数最多的俱乐部获胜；如果票数并列，选字典序最小的名字。输出获胜名字和票数。

名字只含小写字母；如果一个是另一个的前缀，较短的名字字典序更小。

## 输入

第一行一个整数 `n`（`1 ≤ n ≤ 100000`）。

接下来 `n` 行，每行一个俱乐部名字，长度 1–20。

## 输出

一行：获胜名字和票数，以空格分隔。

## 样例

输入：

```
6
robotics
music
robotics
art
music
sports
```

输出：

```
music 2
```

## 思路

用 `std::map<string, int>` 统计每个名字的票数。`map` 按字典序升序遍历，因此：

- 只在票数**严格大于**当前最优时更新；
- 并列时保留先遇到的、字典序更小的名字。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    int n;
    std::cin >> n;

    std::map<std::string, int> votes;
    for (int i = 0; i < n; ++i) {
        std::string name;
        std::cin >> name;
        ++votes[name];
    }

    std::string best_name;
    int best_count = -1;
    for (const auto& entry : votes) {
        if (entry.second > best_count) {
            best_count = entry.second;
            best_name = entry.first;
        }
    }

    std::cout << best_name << ' ' << best_count << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n log n)`（`map` 插入与遍历）；
- 空间复杂度：`O(n)`。

## 易错点

- 用 `>=` 更新，导致并列时选了字典序更大的名字；
- 用无序容器后忘记处理并列；
- 名字可能重复，不能只记录最后一次。