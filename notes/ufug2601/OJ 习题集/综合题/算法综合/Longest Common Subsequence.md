---
layout: default
title: Longest Common Subsequence
nav_exclude: true
---

# Longest Common Subsequence

难度：困难
知识点：算法综合；动态规划；字符串

## 题意

给定两个只含小写字母的字符串 `s` 和 `t`，求它们的最长公共子序列长度。

子序列是从原串中删除零个或多个字符后得到的序列，不要求连续，但必须保持原顺序。公共子序列同时是 `s` 和 `t` 的子序列。

## 输入

两行，分别为 `s` 和 `t`。长度均在 1–1000 之间。

## 输出

一个整数：最长公共子序列的长度。如果没有公共字符，输出 `0`。

## 样例

输入：

```
abcbdab
bdcaba
```

输出：

```
4
```

## 思路

定义 `dp[i][j]` 为 `s` 的前 `i` 个字符与 `t` 的前 `j` 个字符的最长公共子序列长度。

- 边界：`dp[0][j] = dp[i][0] = 0`；
- 如果 `s[i-1] == t[j-1]`：`dp[i][j] = dp[i-1][j-1] + 1`；
- 否则：`dp[i][j] = max(dp[i-1][j], dp[i][j-1])`。

答案在 `dp[n][m]`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>

int main() {
    std::string s, t;
    std::cin >> s >> t;

    int n = static_cast<int>(s.size());
    int m = static_cast<int>(t.size());

    std::vector<std::vector<int>> dp(n + 1, std::vector<int>(m + 1, 0));

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) {
            if (s[i - 1] == t[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1] + 1;
            } else {
                dp[i][j] = std::max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
    }

    std::cout << dp[n][m] << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(nm)`；
- 空间复杂度：`O(nm)`，可以用滚动数组降到 `O(m)`。

## 易错点

- 把子序列当成子串，要求连续；
- 下标从 0 开始时忘记 `dp[i-1][j-1]` 的映射；
- 相等时错误地取 `max` 而不是 `+1`；
- 输入长度 1000 时 `O(nm)` 约 `10^6`，可以接受。