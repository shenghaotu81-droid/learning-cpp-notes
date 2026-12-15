---
layout: default
title: A Digit Checksum
nav_exclude: true
---

# A Digit Checksum

难度：简单
知识点：字符串与流；字符转数字；取模

## 题意

每个商品编码的最后一位是校验位。校验规则：

1. 把编码中除最后一位外的所有数字相加；
2. 取这个和的个位数作为正确校验位；
3. 如果它与编码最后一位相同，输出 `OK`；否则输出 `BAD <正确校验位>`。

最后输出正确编码的数量。

## 输入

第一行一个整数 `n`，表示编码数量。

接下来 `n` 行，每行一个数字编码（以字符串形式给出，可能以 0 开头）。

## 输出

每个编码一行：`OK` 或 `BAD <正确校验位>`；最后一行输出正确编码数。

## 样例

输入：

```
3
50709
3418
99
```

输出：

```
BAD 2
OK
OK
2
```

## 思路

编码按字符串读入，避免前导零和长度问题。

- 遍历除最后一位外的每个字符，累加 `ch - '0'`；
- 正确校验位 = `sum % 10`；
- 实际校验位 = 最后一个字符 - `'0'`；
- 比较后输出，正确则计数加一。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <string>

int main() {
    int n;
    std::cin >> n;

    int correct = 0;
    while (n--) {
        std::string code;
        std::cin >> code;

        int sum = 0;
        for (int i = 0; i + 1 < static_cast<int>(code.size()); ++i) {
            sum += code[i] - '0';
        }

        int expected = sum % 10;
        int actual = code.back() - '0';

        if (expected == actual) {
            std::cout << "OK\n";
            ++correct;
        } else {
            std::cout << "BAD " << expected << '\n';
        }
    }

    std::cout << correct << '\n';
    return 0;
}
```

## 复杂度

- 时间复杂度：`O(总字符数)`；
- 空间复杂度：`O(1)`。

## 易错点

- 把最后一位也加进和；
- 用 `int` 读编码，丢失前导零或溢出；
- 只输出 `BAD` 不输出正确校验位；
- 最后忘记输出正确数量。