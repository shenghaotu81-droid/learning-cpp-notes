---
layout: default
title: String Analyzer
nav_exclude: true
---

# String Analyzer

难度：中等
知识点：字符串与流；计数；双指针

## 题意

有 `N` 个测试用例。每个用例给定一个非空小写字母串 `s` 和一个小写字母 `c`，依次完成：

1. 输出原串 `s` 的长度；
2. 找出原串中出现次数最多的字母及其次数；如果多个字母并列，选字典序最小的；
3. 删除 `s` 中所有 `c`，保持其余字符顺序；如果删完为空，输出 `EMPTY`；
4. 判断删除后的串是否为回文，是输出 `YES`，否则 `NO`。

每个用例输出四行，用例之间不加空行或标题。

## 输入

第一行一个整数 `N`（`1 ≤ N ≤ 20`）。

接下来 `N` 行，每行一个字符串 `s` 和一个字母 `c`，以空格分隔。`s` 只含小写字母，长度 `1–1000`。

## 输出

每个用例四行：原串长度、`字母 次数`、删除 `c` 后的串（或 `EMPTY`）、`YES` / `NO`。

## 样例

输入：

```
3
abacaba b
banana a
aabbcc c
```

输出：

```
7
a 4
aacaa
YES
6
a 3
bnn
NO
6
a 2
aabb
NO
```

## 思路

- 原串长度直接 `s.size()`；
- 用长度 26 的计数数组统计频率，从 `a` 到 `z` 扫描，次数严格更大才更新，这样并列时自然保留字典序最小的字母；
- 删除 `c`：遍历原串，把不等于 `c` 的字符追加到新串；空串输出 `EMPTY`；
- 回文：双指针从两端向中间比较。

注意：频率和最长字母必须基于**原串**，不是删除后的串。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <vector>

bool is_palindrome(const std::string& s) {
    int i = 0, j = static_cast<int>(s.size()) - 1;
    while (i < j) {
        if (s[i] != s[j]) return false;
        ++i;
        --j;
    }
    return true;
}

int main() {
    int n;
    std::cin >> n;

    while (n--) {
        std::string s;
        char c;
        std::cin >> s >> c;

        std::cout << s.size() << '\n';

        std::vector<int> freq(26, 0);
        for (char ch : s) ++freq[ch - 'a'];

        int best = 0;
        for (int i = 1; i < 26; ++i) {
            if (freq[i] > freq[best]) best = i;
        }
        std::cout << static_cast<char>('a' + best) << ' ' << freq[best] << '\n';

        std::string removed;
        for (char ch : s) {
            if (ch != c) removed.push_back(ch);
        }

        if (removed.empty()) {
            std::cout << "EMPTY\n";
        } else {
            std::cout << removed << '\n';
        }

        std::cout << (is_palindrome(removed) ? "YES" : "NO") << '\n';
    }
    return 0;
}
```

## 复杂度

- 每个用例时间 `O(|s| + 26)`，总时间 `O(sum |s|)`；
- 空间 `O(|s|)` 存删除后的串。

## 易错点

- 把频率统计放在删除 `c` 之后；
- 并列时选了字典序更大的字母；
- 删除后为空没有输出 `EMPTY`；
- 空串是回文，要输出 `YES`；
- `N` 行输入用 `cin >> s >> c` 即可（`s` 不含空格）。