---
layout: default
title: Balanced Brackets
nav_exclude: true
---

# Balanced Brackets

难度：中等
知识点：容器与算法；栈；括号匹配

## 题意

给定一个只包含 `(`、`)`、`[`、`]`、`{`、`}` 的字符串，判断括号是否平衡：

- 每个右括号必须与最近的未匹配左括号同类型；
- 所有括号都必须匹配。

## 输入

第一行一个整数 `T`，表示字符串数量。

接下来 `T` 行，每行一个括号串。

约束：`1 ≤ T ≤ 100`，每个串长度 1–100000，总长度不超过 200000。

## 输出

每个串输出 `YES` 或 `NO`。

## 样例

输入：

```
2
([]){}
([)]
```

输出：

```
YES
NO
```

## 思路

用栈保存未匹配的左括号：

- 遇到左括号，压栈；
- 遇到右括号，栈空或不匹配则失败；否则弹出；
- 全部处理完后，栈必须为空。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <stack>

bool is_balanced(const std::string& s) {
    std::stack<char> st;
    for (char ch : s) {
        if (ch == '(' || ch == '[' || ch == '{') {
            st.push(ch);
        } else {
            if (st.empty()) return false;
            char top = st.top();
            if ((ch == ')' && top != '(') ||
                (ch == ']' && top != '[') ||
                (ch == '}' && top != '{')) {
                return false;
            }
            st.pop();
        }
    }
    return st.empty();
}

int main() {
    int t;
    std::cin >> t;
    while (t--) {
        std::string s;
        std::cin >> s;
        std::cout << (is_balanced(s) ? "YES" : "NO") << '\n';
    }
    return 0;
}
```

## 复杂度

- 每个串 `O(|s|)`，总时间 `O(sum |s|)`；
- 空间 `O(|s|)`。

## 易错点

- 只统计左右括号数量，不检查类型和顺序；
- 遇到右括号时栈空没判；
- 处理完后忘记检查栈是否为空；
- 把多种括号混为一类。