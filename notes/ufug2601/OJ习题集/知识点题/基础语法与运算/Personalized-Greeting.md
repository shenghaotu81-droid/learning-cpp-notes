---
layout: default
title: Personalized Greeting
nav_exclude: true
---

# Personalized Greeting

难度：简单
知识点：基础语法与运算；输入输出；字符串

## 题意

读入一个只含英文字母、不含空格的姓名 `name`，输出一句个性化问候。

## 输入

一行一个字符串 `name`。

## 输出

输出 `Hello, <name>!`，标点与空格必须完全一致。

## 样例

输入：

```
Alice
```

输出：

```
Hello, Alice!
```

## 思路

用 `std::string` 读入姓名，按固定格式输出：`Hello,` 、姓名、`!`。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::cin >> name;
    std::cout << "Hello, " << name << "!\n";
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(|name|)`；
- 空间复杂度：`O(|name|)`。

## 易错点

- 逗号后漏空格；
- 末尾漏感叹号；
- 输出多余额外文字。