---
layout: default
title: Longest Palindrome
nav_exclude: true
---

# Longest Palindrome

难度：中等
知识点：字符串与流；计数；回文

## 题意

给定一个只含大小写字母的字符串 `s`，用其中的字母重新排列，构造最长的回文串，输出这个回文串的最大长度。

字母区分大小写，`A` 和 `a` 视为不同字符。

## 输入

一行一个字符串 `s`（长度 1–2000），只含大小写英文字母。

## 输出

一个整数：能构造出的最长回文串长度。

## 样例

输入：

```
abccccdd
```

输出：

```
7
```

输入：

```
aabbcc
```

输出：

```
6
```

## 思路

回文串左右对称，因此每种字符最多成对使用；如果某个字符出现奇数次，可以有一个字符放在正中间。

- 统计每个字符出现次数；
- 每种字符取 `count / 2 * 2` 个，累加；
- 如果存在奇数次的字符，长度再 `+1`；
- 最终长度就是答案。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::string s;
    std::cin >> s;

    std::vector<int> freq(52, 0);
    for (char ch : s) {
        if (ch >= 'a' && ch <= 'z') {
            ++freq[ch - 'a'];
        } else {
            ++freq[26 + ch - 'A'];
        }
    }

    int length = 0;
    bool has_odd = false;
    for (int count : freq) {
        length += count / 2 * 2;
        if (count % 2 == 1) has_odd = true;
    }
    if (has_odd) ++length;

    std::cout << length << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(|s|)`；
- 空间复杂度：`O(1)`。

## 易错点

- 把大小写当成同一个字符；
- 每种字符取了全部出现次数，没有取偶数部分；
- 忘记在存在奇数次数时补 1；
- 题目求的是长度，不是回文串本身。