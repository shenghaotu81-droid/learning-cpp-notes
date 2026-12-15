---
layout: default
title: Lec12 Quick Notes
parent: Lec12
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

# UFUG2601 Lec12 — Container: Set/Map, Algorithms & Lambda｜Quick Review

## UFUG2601 Lec12 — Container: Set/Map, Algorithms & Lambda

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：set/map → 无序容器 → 泛型算法（只读/写/重排/删除）→ lambda → 偏函数应用。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点。
> 

---

## 1. 一页地图

```
关联容器与算法
├── set / map 增删
│   ├── insert：map 返回 pair<iterator,bool>，multimap 返回 iterator
│   ├── map 不覆盖已有键；multimap 全保留
│   └── erase：按键（返回个数）/ 按位置（返回下一个）/ 区间
├── set / map 访问
│   ├── m[k]：不存在则插入默认值（multimap 无 []）
│   ├── find / count：不插入；count ∈ {0,1}（multi 可更多）
│   └── 多值遍历：equal_range 最稳（lower_bound + upper_bound）
├── 无序容器
│   ├── 哈希 + ==；平均 O(1)，最坏 O(n)
│   ├── 遍历顺序不确定；rehash 迭代器全失效
│   └── 自定义类型：functor 或特化 std::hash（还需 operator==）
├── 泛型算法
│   ├── 只读：find / find_if / find_first_of / search / adjacent_find / count
│   ├── 写：fill / copy / replace / transform + 插入迭代器
│   ├── 重排：sort / partial_sort / nth_element / partition（+ stable_）
│   └── 删除：remove / remove_if / unique，必须配 erase
├── lambda：[捕获](参数) -> 返回 { 体 }
│   ├── 捕获：[] [x] [&x] [=] [&] [=,&x] [&,x]
│   ├── mutable 只改副本；泛型参数 auto
│   └── 返回类型推导的限制
└── 偏函数应用 / 柯里化 / bind
```

---

## 2. set / map 增删

```cpp
std::map<int, char> m;
m.insert({1, 'A'});
m.insert(std::make_pair(2, 'B'));
m.insert(std::pair<int, char>(3, 'C'));
m.emplace(4, 'D');                 // 就地构造
// 遍历：1-A, 2-B, 3-C, 4-D（按键升序）
```

| 容器 | insert 返回 | 重复键 |
| --- | --- | --- |
| `map` / `set` | `pair<iterator, bool>` | 插入失败，**不覆盖** |
| `multimap` / `multiset` | `iterator` | 全部保留 |

```cpp
std::vector<std::pair<int,char>> vec { {1,'A'},{2,'B'},{1,'C'},{3,'D'},{2,'E'} };
std::map<int,char>      m1(vec.begin(), vec.end());   // size 3
std::multimap<int,char> m2(vec.begin(), vec.end());   // size 5

m.erase(1);           // 返回删除个数（map 0/1；multimap 可能 >1）
it = m.erase(it);     // 返回下一个
m.erase(b, e);        // 返回 e
```

自定义类型：`erase({1,'@'})` 用**等价**判断（由 `operator<` 决定），`ch` 无关。

---

## 3. set / map 访问

```cpp
std::map<int,char> m { {1,'A'},{2,'B'},{3,'C'},{4,'D'} };
m[1];          // 'A'
m[26];         // 默认值，且 size 4 → 5（副作用！）
m[26] = 'Z';   // 有则改、无则增

m.find(3);     // 迭代器，找不到 == end()
m.count(3);    // 0 或 1（multimap 可 >1）
```

**multimap 打印某键全部值**（三种）：

```cpp
auto r = mm.equal_range(2);                       // 推荐
for (auto it = r.first; it != r.second; ++it) std::cout << it->second;

auto beg = mm.lower_bound(2), end = mm.upper_bound(2);   // 等价
// find + count 也可以，但 find 不保证是第一个等价元素
```

---

## 4. 无序容器

```cpp
#include <unordered_set>
#include <unordered_map>

std::unordered_set<int> us{1, 2, 3};
std::unordered_map<std::string, int> um;
```

|  | 有序 | 无序 |
| --- | --- | --- |
| 依据 | `operator<` | hash + `==` |
| 复杂度 | `O(log n)` | 平均 `O(1)` |
| 顺序 | 升序 | 不确定 |
| lower_bound | 有 | 无 |

**自定义类型两种写法**：

```cpp
// ① functor
struct H { std::size_t operator()(const Person& p) const { /* combine */ } };
std::unordered_set<Person, H> s1;      // 需要 Person::operator==

// ② 特化 std::hash
namespace std {
template <> struct hash<Person> {
    std::size_t operator()(const Person& p) const { /* combine */ }
};
}
std::unordered_set<Person> s2;
```

> **Note**：rehash 使所有迭代器失效；特化 `std::hash<int>` 等内置类型是 UB。
> 

---

## 5. 泛型算法总览

```
所有算法：在 [beg, end) 上工作，只读写元素值，不改变容器大小，不检查边界。
```

想增长 → 插入迭代器；想删除 → `erase`；空间够不够 → 你自己保证。

---

## 6. 只读算法

```cpp
std::find(b, e, v);          // 找到返回迭代器，找不到返回 e
std::find_if(b, e, pred);
std::find_if_not(b, e, pred);
std::find_first_of(b, e, sb, se);   // 第一个"属于另一区间"的元素
std::search(b, e, sb, se);          // 子序列第一次出现
std::find_end(b, e, sb, se);        // 子序列最后一次出现
std::adjacent_find(b, e);           // 第一对相邻相等
std::count / count_if / all_of / any_of / none_of / equal
```

```cpp
template <class Iter, class T>
Iter my_find(Iter beg, Iter end, const T& value) {
    while (beg != end) { if (*beg == value) return beg; ++beg; }
    return end;
}
```

**直接解引用 `find` 返回值是经典错误**（可能等于 `end`）。

---

## 7. 写算法 + 插入迭代器

```cpp
std::fill(b, e, value);
std::fill_n(b, count, value);        // 目标必须有 count 个位置

std::copy(b, e, d_beg);              // 目标空间自己保证
std::copy(b, e, std::back_inserter(dst));   // 增长目标

std::replace(b, e, old, new);
std::replace_if(b, e, pred, new);
std::replace_copy_if(b, e, d_beg, pred, new);   // 源不变

std::for_each(b, e, f);             // 副作用
std::transform(b, e, d_beg, op);    // 映射
```

| 插入适配器 | 需要 |
| --- | --- |
| `back_inserter(c)` | `push_back`（vector/deque/list/string） |
| `front_inserter(c)` | `push_front`（deque/list/forward_list） |
| `inserter(c, pos)` | `insert` |

```cpp
std::vector<int> v;
auto it = std::back_inserter(v);
*it = 42;              // {42}
std::fill_n(it, 3, 0); // {42, 0, 0, 0}
```

> **Note**：`copy`/`copy_if` 要求源与目标不重叠；原地筛选用 `remove_if` + `erase`。
> 

---

## 8. 重排算法

```cpp
std::sort(b, e);                    // O(n log n)，不稳定，需随机访问
std::sort(b, e, cmp);
std::partial_sort(b, mid, e);       // [b, mid) 是最小的且有序（Top-K）
std::nth_element(b, mid, e);        // *mid 位置正确，左右两侧内部无序
auto mid = std::partition(b, e, pred);   // 满足谓词的在前
std::stable_sort / stable_partition // 保留等价元素相对顺序
```

```cpp
std::vector<int> v{1,1,2,3,5,8,3,1,4};
std::nth_element(v.begin(), v.begin() + v.size()/2, v.end());
// v[4] == 3，但整体无序
```

**手写快排**：

```cpp
template <typename Iter>
void my_qsort(Iter beg, Iter end) {
    if (beg == end) return;
    auto pivot = *(end - 1);
    auto mid = std::partition(beg, end - 1, [pivot](const auto& x){ return x < pivot; });
    std::swap(*mid, *(end - 1));
    my_qsort(beg, mid);
    my_qsort(mid + 1, end);
}
```

---

## 9. 删除算法

```cpp
auto it = std::remove_if(v.begin(), v.end(), pred);   // 只挪值，size 不变
v.erase(it, v.end());                                  // 必须补这一句
// 惯用法：v.erase(std::remove_if(v.begin(), v.end(), pred), v.end());
```

```
处理前：1 1 2 3 5 8 13 21
处理后：1 1 3 5 13 21 | 13 21   ← 尾部残渣不可用
                     ↑ 新逻辑结尾
```

`unique` 只去**相邻**重复：

```cpp
std::sort(v.begin(), v.end());
v.erase(std::unique(v.begin(), v.end()), v.end());
```

> **Note**：C++20 起有 `std::erase_if(v, pred)`。
> 

---

## 10. lambda

```cpp
[capture](params) -> ret { body }

auto add = [](int a, int b) { return a + b; };
```

| 捕获 | 含义 |
| --- | --- |
| `[]` | 不捕获 |
| `[x]` / `[&x]` | 值（const 副本）/ 引用 |
| `[=]` / `[&]` | 全部值 / 全部引用 |
| `[=, &x]` / `[&, x]` | 混合 |

```cpp
int x = 0, y = 5;
auto f = [&x, y]() { x = 3; /* y = 0 是错误 */ };
f();                       // x=3, y=5

auto g = [&x, y]() mutable { x = 4; y = 4; };
g();                       // x=4, y=5（mutable 只改副本）
```

- 泛型参数：`[](auto v) { ... }`（C++14）；
- 返回类型默认推导；`{1,2}` 需显式 `-> std::vector<int>`；
- 多个 `return` 必须推出同一类型（`true` 与 `0` 冲突）；
- 按引用捕获的变量必须活到 lambda 被调用时。

---

## 11. 偏函数应用 / 柯里化

```cpp
constexpr double G = 6.674e-11;   // 命名空间作用域
auto force = [](double m1, double m2, double r) { return G*m1*m2/r/r; };

// 偏函数应用：固定 r
auto force_r1 = [force](double m1, double m2) { return force(m1, m2, 1.0); };

// std::bind
auto f2 = std::bind(force, _1, _2, 2.0);

// 柯里化
auto curried = [](double m1) {
    return [=](double m2) {
        return [=](double r) { return G*m1*m2/r/r; };
    };
};
curried(1.0)(2.0)(3.0);
```

**每层必须按值捕获上一层参数**，否则悬垂。`

---

## 12. 高频易错速查

| 错误 | 后果 |
| --- | --- |
| `m[k]` 只读 | 悄悄插入默认值 |
| 以为 `insert` 覆盖 | 旧值保留 |
| 依赖无序容器顺序 | 不可预测 |
| 自定义 hash 没写 `==` | 编译错误 |
| `fill_n` 写空容器 | UB |
| `copy` 目标不足 | 越界 |
| `copy_if` 重叠 | UB |
| `front_inserter` 用于 vector | 编译错误 |
| 解引用 `find` 结果 | 可能 UB |
| `remove` 后不 `erase` | 大小没变 |
| 未排序就 `unique` | 只去相邻 |
| `nth_element` 以为全有序 | 只有 mid 正确 |
| 用 `sort` 做 Top-K | 应 `partial_sort` |
| lambda 按引用捕获后存起来 | 悬垂 |
| `mutable` 以为改外部 | 只改副本 |
| 多个 return 类型不一致 | 编译错误 |

**一句话总纲**：有序容器用比较换顺序、无序容器用哈希换速度；算法只碰值不碰大小，增长靠插入迭代器、删除靠 `remove` + `erase`；lambda 把上下文带进一元接口，是算法的通用粘合剂。