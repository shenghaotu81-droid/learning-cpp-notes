---
layout: default
title: Balatro Scoring
nav_exclude: true
---

# Balatro Scoring

难度：困难
知识点：算法综合；枚举；牌型判定

## 题意

简化版 Balatro 计分。牌为普通牌，点数 `2–14`（J=11、Q=12、K=13、A=14），花色 `H/D/C/S`。

### 牌型（优先级从上到下）

| 牌型 | 条件 | 计分牌 | 基础 chips | 基础倍率 |
| --- | --- | --- | --- | --- |
| `STRAIGHT_FLUSH` | 同花且连续 | 五张 | 100 | 8 |
| `FLUSH` | 五张同花 | 五张 | 35 | 4 |
| `STRAIGHT` | 五张连续 | 五张 | 30 | 4 |
| `REPEAT` | 至少两张同点数 | 出现最多的点数，全部该点数牌 | 10 | 2 |
| `HIGH_CARD` | 以上都不满足 | 点数最大的牌 | 5 | 1 |

连续要求点数互不相同；`A 2 3 4 5` 和 `10 J Q K A` 有效，`Q K A 2 3` 无效。

`REPEAT` 出现次数并列时选点数更大的。

## 计分

1. 从牌型的基础 chips、倍率开始；
2. 每张计分牌加 chips：2–10 加点数，J/Q/K 加 10，A 加 11；
3. 按输入顺序应用每个 Joker：`ADD x` 倍率 + x；`MUL x` 倍率 × x；`SUIT s x` 倍率 + s 花色计分牌数 × x；
4. 最终得分 = 总 chips × 最终倍率。

### 模式

- `SCORE`：给 5 张牌，输出 `牌型 分数`；
- `BEST`：给 7 张牌，选 5 张使分数最大，输出这 5 张的原始下标（升序）。分数并列时选字典序最小的下标序列。

## 输入

第一行 `MODE`。接着 5 或 7 行 `rank suit`。再一行 `m`，接着 `m` 行 Joker 效果。

约束：`0 ≤ m ≤ 5`，效果值 1–10。

## 输出

`SCORE`：`牌型 分数`；`BEST`：五个下标。

## 样例

输入：

```
SCORE
7 H
7 C
2 H
4 S
9 D
3
SUIT H 3
ADD 4
MUL 2
```

输出：

```
REPEAT 432
```

## 思路

- 先按优先级判定牌型，标记计分牌；
- 计算 chips 和初始倍率；
- 依次应用 Joker；
- `BEST` 枚举 7 选 5 的 21 种组合，每种重新计分；组合按字典序枚举，只在分数严格更大时更新。

## 标准答案（C++17）

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Joker {
    std::string type;
    int value;
    char suit;
};

long long scoreHand(const std::vector<int>& ranks, const std::vector<char>& suits,
                    const std::vector<Joker>& jokers, std::string& handType) {
    std::vector<int> sorted = ranks;
    std::sort(sorted.begin(), sorted.end());

    bool flush = true;
    for (int i = 1; i < 5; ++i) if (suits[i] != suits[0]) flush = false;

    bool straight = false;
    if (sorted[0] == 2 && sorted[1] == 3 && sorted[2] == 4 &&
        sorted[3] == 5 && sorted[4] == 14) {
        straight = true;
    } else if (sorted[4] - sorted[0] == 4) {
        straight = true;
        for (int i = 1; i < 5; ++i) {
            if (sorted[i] != sorted[i - 1] + 1) straight = false;
        }
    }

    std::vector<int> counts(15, 0);
    for (int r : ranks) ++counts[r];

    int bestRank = 0, bestCount = 0;
    for (int r = 2; r <= 14; ++r) {
        if (counts[r] > bestCount ||
            (counts[r] == bestCount && counts[r] > 0 && r > bestRank)) {
            bestCount = counts[r];
            bestRank = r;
        }
    }

    int baseChips = 0, baseMult = 0;
    std::vector<bool> scoring(5, false);

    if (straight && flush) {
        handType = "STRAIGHT_FLUSH"; baseChips = 100; baseMult = 8;
        for (int i = 0; i < 5; ++i) scoring[i] = true;
    } else if (flush) {
        handType = "FLUSH"; baseChips = 35; baseMult = 4;
        for (int i = 0; i < 5; ++i) scoring[i] = true;
    } else if (straight) {
        handType = "STRAIGHT"; baseChips = 30; baseMult = 4;
        for (int i = 0; i < 5; ++i) scoring[i] = true;
    } else if (bestCount >= 2) {
        handType = "REPEAT"; baseChips = 10; baseMult = 2;
        for (int i = 0; i < 5; ++i) if (ranks[i] == bestRank) scoring[i] = true;
    } else {
        handType = "HIGH_CARD"; baseChips = 5; baseMult = 1;
        int highest = *std::max_element(ranks.begin(), ranks.end());
        for (int i = 0; i < 5; ++i) if (ranks[i] == highest) scoring[i] = true;
    }

    long long chips = baseChips;
    for (int i = 0; i < 5; ++i) {
        if (!scoring[i]) continue;
        int r = ranks[i];
        chips += (r <= 10) ? r : (r <= 13 ? 10 : 11);
    }

    long long mult = baseMult;
    for (const Joker& j : jokers) {
        if (j.type == "ADD") mult += j.value;
        else if (j.type == "MUL") mult *= j.value;
        else if (j.type == "SUIT") {
            int count = 0;
            for (int i = 0; i < 5; ++i) if (scoring[i] && suits[i] == j.suit) ++count;
            mult += static_cast<long long>(count) * j.value;
        }
    }

    return chips * mult;
}

int main() {
    std::string mode;
    std::cin >> mode;

    int cardCount = (mode == "SCORE") ? 5 : 7;
    std::vector<int> ranks(cardCount);
    std::vector<char> suits(cardCount);
    for (int i = 0; i < cardCount; ++i) std::cin >> ranks[i] >> suits[i];

    int m;
    std::cin >> m;
    std::vector<Joker> jokers(m);
    for (int i = 0; i < m; ++i) {
        std::cin >> jokers[i].type;
        if (jokers[i].type == "SUIT") {
            std::cin >> jokers[i].suit >> jokers[i].value;
        } else {
            std::cin >> jokers[i].value;
            jokers[i].suit = '-';
        }
    }

    if (mode == "SCORE") {
        std::string type;
        long long score = scoreHand(ranks, suits, jokers, type);
        std::cout << type << ' ' << score << '\n';
    } else {
        long long bestScore = -1;
        std::vector<int> bestIndices;
        for (int a = 0; a < 7; ++a)
        for (int b = a + 1; b < 7; ++b)
        for (int c = b + 1; c < 7; ++c)
        for (int d = c + 1; d < 7; ++d)
        for (int e = d + 1; e < 7; ++e) {
            std::vector<int> idx = {a, b, c, d, e};
            std::vector<int> r;
            std::vector<char> s;
            for (int i : idx) { r.push_back(ranks[i]); s.push_back(suits[i]); }
            std::string type;
            long long score = scoreHand(r, s, jokers, type);
            if (score > bestScore) { bestScore = score; bestIndices = idx; }
        }
        for (int i = 0; i < 5; ++i) {
            if (i > 0) std::cout << ' ';
            std::cout << bestIndices[i];
        }
        std::cout << '\n';
    }
    return 0;
}
```

## 复杂度

- `SCORE`：`O(1)`；
- `BEST`：`C(7,5)=21` 种组合，每种 `O(1)`。

## 易错点

- 牌型优先级写反；
- `A 2 3 4 5` 漏判；
- `REPEAT` 并列没有选更大点数；
- Joker 顺序应用错；
- `BEST` 并列时没有取字典序最小。