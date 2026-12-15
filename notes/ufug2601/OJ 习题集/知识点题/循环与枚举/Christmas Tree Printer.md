---
layout: default
title: Christmas Tree Printer
nav_exclude: true
---

# Christmas Tree Printer

难度：简单
知识点：循环与枚举；嵌套循环；格式化输出

## 题意

给定树冠行数 `rows`，用 `*` 打印一个居中的三角形树冠，再用 `|` 打印两行树干。

精确规则：

- 第 `i` 行（`1 ≤ i ≤ rows`）：先输出 `rows - i` 个空格，再输出 `2i - 1` 个 `*`；
- 树干两行：每行输出 `rows - 1` 个空格，再输出一个 `|`；
- 如果 `rows <= 0`，输出 `Error. Row shall not be 0.`，不打印树。

## 输入

一个整数 `rows`（题目保证 1–20，但需要处理非正数）。

## 输出

树冠 `rows` 行 + 树干 2 行；`rows <= 0` 时只输出错误信息。

## 样例

输入：

```
3
```

输出：

```
  *
 ***
*****
  |
  |
```

输入：

```
0
```

输出：

```
Error. Row shall not be 0.
```

## 思路

两层循环：外层枚举行，内层分别输出空格和星号。树干宽度为 1，位置在树冠中心，即前面有 `rows - 1` 个空格。

## 标准答案（C++17）

```cpp
#include <iostream>

void print_tree(int rows) {
    if (rows <= 0) {
        std::cout << "Error. Row shall not be 0.\n";
        return;
    }

    for (int i = 1; i <= rows; ++i) {
        for (int j = 0; j < rows - i; ++j) std::cout << ' ';
        for (int j = 0; j < 2 * i - 1; ++j) std::cout << '*';
        std::cout << '\n';
    }

    for (int i = 0; i < 2; ++i) {
        for (int j = 0; j < rows - 1; ++j) std::cout << ' ';
        std::cout << "|\n";
    }
}

int main() {
    int rows;
    std::cin >> rows;
    print_tree(rows);
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(rows²)`（输出本身有平方级字符）；
- 空间复杂度：`O(1)`。

## 易错点

- 空格数写成 `i` 或 `rows`；
- 星号数写成 `2i`；
- 树干没有对齐树冠中心；
- 非正数没有输出错误信息。