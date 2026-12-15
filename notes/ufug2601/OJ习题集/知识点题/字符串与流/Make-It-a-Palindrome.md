---
layout: default
title: Make It a Palindrome
nav_exclude: true
---

# Make It a Palindrome

难度：中等
知识点：字符串与流；区间动态规划；回文

## 题意

给定一个只含小写字母的字符串 `s`，可以删除任意字符（剩余字符保持原顺序）。求最少删除多少个字符，才能让 `s` 变成回文串。

空串和单字符都算回文。

## 输入

一行一个字符串 `s`，长度 `1 ≤ |s| ≤ 15`。

## 输出

一个整数：最少删除次数。

## 样例

输入：

```
abca
```

输出：

```
1
```

输入：

```
google
```

输出：

```
2
```

## 思路

设 `dp[i][j]` 为把子串 `s[i..j]` 变成回文所需的最少删除次数。

- `i >= j`：已经是回文，`0`；
- `s[i] == s[j]`：两端都保留；
- 否则：删掉左端或右端，取较小值再加 1。

按区间长度从小到大计算，答案是 `dp[0][n-1]`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>

int main() {
    std::string s;
    std::cin >> s;
    int n = static_cast<int>(s.size());

    std::vector<std::vector<int>> dp(n, std::vector<int>(n, 0));

    for (int len = 2; len <= n; ++len) {
        for (int i = 0; i + len - 1 < n; ++i) {
            int j = i + len - 1;
            if (s[i] == s[j]) {
                dp[i][j] = (len == 2) ? 0 : dp[i + 1][j - 1];
            } else {
                dp[i][j] = 1 + std::min(dp[i + 1][j], dp[i][j - 1]);
            }
        }
    }

    std::cout << dp[0][n - 1] << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(n²)`；
- 空间复杂度：`O(n²)`。

## 易错点

- `len == 2` 且两端相等时，`dp[i+1][j-1]` 越界；应直接取 0；
- `s[i] == s[j]` 时错写成 `1 + ...`；
- 区间长度从 1 开始时初始化错误；
- 忘记取 `min`。