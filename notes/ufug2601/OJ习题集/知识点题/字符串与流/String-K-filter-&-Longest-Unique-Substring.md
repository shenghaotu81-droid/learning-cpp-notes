---
layout: default
title: String K-filter & Longest Unique Substring
nav_exclude: true
---

# String K-filter & Longest Unique Substring

难度：中等
知识点：字符串与流；滑动窗口；字符计数

## 题意

给定一个只含小写字母的字符串 `s` 和正整数 `K`，按以下步骤计算：

1. 统计 `s` 中每个字符的出现次数；出现次数 `≥ K` 的字符称为**有效字符**；
2. 从 `s` 中只保留有效字符，按原顺序得到新串 `t`；
3. 在 `t` 中找最长的、不含重复字符的连续子串，返回它的长度。

如果没有有效字符，或找不到这样的子串，输出 `0`。

## 输入

第一行一个字符串 `s`（只含小写字母）。

第二行一个正整数 `K`。

## 输出

一个整数：最长无重复子串长度，或 `0`。

## 样例

输入：

```
abacbcbb
2
```

输出：

```
3
```

输入：

```
abcabc
3
```

输出：

```
0
```

输入：

```
aaaaa
3
```

输出：

```
1
```

## 思路

- 先用长度 26 的数组统计频率；
- 遍历 `s`，只把频率 `≥ K` 的字符加入 `t`；
- 对 `t` 做滑动窗口：右端扩张，遇到重复字符就移动左端，直到窗口内无重复；
- 用 `last[26]` 记录字符上次出现位置，可以快速跳过。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>

int main() {
    std::string s;
    int k;
    std::cin >> s >> k;

    std::vector<int> freq(26, 0);
    for (char ch : s) ++freq[ch - 'a'];

    std::string t;
    for (char ch : s) {
        if (freq[ch - 'a'] >= k) t.push_back(ch);
    }

    if (t.empty()) {
        std::cout << 0 << '\n';
        return 0;
    }

    std::vector<int> last(26, -1);
    int left = 0;
    int best = 0;

    for (int right = 0; right < static_cast<int>(t.size()); ++right) {
        int index = t[right] - 'a';
        if (last[index] >= left) {
            left = last[index] + 1;
        }
        last[index] = right;
        best = std::max(best, right - left + 1);
    }

    std::cout << best << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(|s|)`；
- 空间复杂度：`O(|s|)`（存 `t`）。

## 易错点

- 先做无重复子串、再过滤有效字符，顺序反了；
- 有效字符条件写成 `> K`；
- 滑动窗口左端没有更新到重复字符的下一位；
- 没有有效字符时没有输出 0。