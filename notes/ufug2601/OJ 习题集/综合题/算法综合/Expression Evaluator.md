---
layout: default
title: Expression Evaluator
nav_exclude: true
---

# Expression Evaluator

难度：困难
知识点：算法综合；递归下降；表达式求值

## 题意

逐行处理一个小型表达式程序：

- 赋值行 `v = expr`：把 `v` 的值设为 `expr` 的结果；`v` 是单个小写字母；
- 普通行：计算表达式并输出结果。

每行输入后输出该行的值（赋值行输出刚存入的值）。

表达式语法：

```
表达式 = 项 { ('+' | '-') 项 }
项     = 因子 { ('*' | '/') 因子 }
因子   = 非负整数 | 变量 a-z | '(' 表达式 ')' | '-' 因子
```

规则：

- 乘除优先于加减，同级从左到右；
- 括号优先；
- 忽略所有空格，包括数字之间的空格（如 `1 2` 视为 `12`）；
- 整数除法向零截断（`-9 / 2 = -4`）。

## 输入

从标准输入读入直到 EOF，每行一个赋值或表达式。

约束：行数 1–50，每行长度 1–200，括号深度 ≤ 32，字面量 0–2147483647，中间结果在 32 位有符号整数范围内。

## 输出

每行一个整数。

## 样例

输入：

```
1 + 2 * 3
1 2 + 3
x = 5
x * 2 + 1
```

输出：

```
7
15
5
11
```

## 思路

标准递归下降：

- `parse_expression` 处理 `+`、`-`；
- `parse_term` 处理 `*`、`/`；
- `parse_factor` 处理数字、变量、括号和一元负号；
- 先把整行的空格全部删掉，这样数字之间的空格也会被合并；
- 赋值行用「字母 + `=`」识别，剩余部分作为表达式。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>
#include <vector>

std::string expr;
int pos = 0;
std::vector<int> vars(26, 0);

int parse_expression();

int parse_factor() {
    if (expr[pos] == '-') {
        ++pos;
        return -parse_factor();
    }
    if (expr[pos] == '(') {
        ++pos;
        int value = parse_expression();
        ++pos;  // ')'
        return value;
    }
    if (expr[pos] >= '0' && expr[pos] <= '9') {
        long long value = 0;
        while (pos < static_cast<int>(expr.size()) && expr[pos] >= '0' && expr[pos] <= '9') {
            value = value * 10 + (expr[pos] - '0');
            ++pos;
        }
        return static_cast<int>(value);
    }
    return vars[expr[pos++] - 'a'];
}

int parse_term() {
    int value = parse_factor();
    while (pos < static_cast<int>(expr.size()) && (expr[pos] == '*' || expr[pos] == '/')) {
        char op = expr[pos++];
        int rhs = parse_factor();
        value = (op == '*') ? value * rhs : value / rhs;
    }
    return value;
}

int parse_expression() {
    int value = parse_term();
    while (pos < static_cast<int>(expr.size()) && (expr[pos] == '+' || expr[pos] == '-')) {
        char op = expr[pos++];
        int rhs = parse_term();
        value = (op == '+') ? value + rhs : value - rhs;
    }
    return value;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::string cleaned;
        for (char ch : line) {
            if (ch != ' ') cleaned.push_back(ch);
        }
        if (cleaned.empty()) continue;

        int index = 0;
        if (cleaned.size() >= 2 && cleaned[0] >= 'a' && cleaned[0] <= 'z' && cleaned[1] == '=') {
            index = cleaned[0] - 'a';
            expr = cleaned.substr(2);
        } else {
            index = -1;
            expr = cleaned;
        }

        pos = 0;
        int value = parse_expression();
        if (index >= 0) vars[index] = value;
        std::cout << value << '\n';
    }
    return 0;
}
```

## 复杂度

- 每行 `O(长度)`；
- 空间 `O(嵌套深度)`。

## 易错点

- 数字之间的空格没有忽略；
- 乘除与加减优先级写反；
- 一元负号和减法混淆；
- 整数除法用浮点后再截断；
- 赋值行输出旧值。