---
layout: default
title: Lec12 Detailed Notes
parent: Lec12
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

# UFUG2601 Lec12 — Container: Set/Map, Algorithms & Lambda｜Detail Notes

## UFUG2601 Lec12 — Container: Set/Map, Algorithms & Lambda

### Detailed Notes / Learning Record

> **用途**：复习与回查。自包含——不需要其他材料也能读；每个机制给「为什么 → 怎么用 → 契约 → 坑」。
**主线**：容器小测 → set/map 增删与访问 → 无序容器与哈希 → 泛型算法（只读 / 写 / 重排 / 删除）→ lambda 与函数式 → 偏函数应用与柯里化。
**标记**：`[Course Core]` 本讲主线；`[Supplement]` 为理解补充；`[Note]` 实现/版本提示。
**口径**：结论按 C++17 标准与通用实现陈述；只有依赖具体实现的地方才单独标注。
> 

---

## 1. 容器选择复盘

三句话：

- `vector`：随机访问快、尾部追加均摊 `O(1)`，中间增删 `O(n)`，连续内存。
- `deque`：两端增删都 `O(1)`，支持随机访问，比 `list` 省内存——**前端频繁增删的首选**。
- `list`：中间增删 `O(1)`（需已有迭代器），但无随机访问、每元素多两个指针。

判据永远是**访问模式**，不是“数据结构高下”。

---

## 2. set / map 的增删

### 2.1 四种插入写法

```cpp
std::map<int, char> m;
m.insert({1, 'A'});                       // 花括号
m.insert(std::make_pair(2, 'B'));         // make_pair
m.insert(std::pair<int, char>(3, 'C'));   // 显式 pair
m.emplace(4, 'D');                        // 就地构造，省一次移动

for (const auto& kvp : m) std::cout << kvp.first << '-' << kvp.second << ", ";
// 1-A, 2-B, 3-C, 4-D,   （按键升序）
```

### 2.2 insert 的返回值与“不覆盖”语义

```cpp
auto r = m.insert({1, 'X'});    // pair<iterator, bool>
r.first;                        // 指向已存在的 1-A
r.second;                       // false：键已存在，插入失败，值未被覆盖
```

| 容器 | `insert` 返回 |
| --- | --- |
| `map` / `set` | `pair<iterator, bool>` |
| `multimap` / `multiset` | `iterator`（总会插入） |

要覆盖已有值：`m[k] = v;` 或 C++17 `insert_or_assign`。

### 2.3 从区间构造

```cpp
std::vector<std::pair<int, char>> vec { {1,'A'}, {2,'B'}, {1,'C'}, {3,'D'}, {2,'E'} };
std::map<int, char>      m1(vec.begin(), vec.end());   // size 3：1-A 2-B 3-D
std::multimap<int, char> m2(vec.begin(), vec.end());   // size 5：全保留
```

`map` 遇到重复键丢弃后面的（保留第一次遇到的）；`multimap` 全部保留。

### 2.4 删除的三种形式

```cpp
m.erase(key);              // 按键删，返回删除个数（set/map 是 0/1，multi 可能更多）
it = m.erase(it);          // 按位置删，返回下一个
m.erase(b, e);             // 删 [b, e)，返回 e
```

对自定义类型，`erase(key)` 用的是**等价**（由比较器决定）：

```cpp
struct A {
    int val; char ch;
    A(int v, char c) : val(v), ch(c) {}
    bool operator<(const A& rhs) const { return val < rhs.val; }
};
std::set<A> s { {1,'A'}, {2,'B'}, {3,'D'} };
s.erase({1, '@'});    // 与 1-A 等价，删掉它，返回 1
```

`{1,'@'}` 只是查找键，`ch` 无关紧要——等价只看 `val`。

---

## 3. set / map 的访问

### 3.1 `[]`：不存在就插入

```cpp
std::map<int, char> m { {1,'A'}, {2,'B'}, {3,'C'}, {4,'D'} };
m[1];            // 'A'
m[26];           // 默认值，并且 m.size() 从 4 变成 5
m[26] = 'Z';     // 有则改、无则增
```

规则：**`m[k]` 返回引用；键不存在时先插入 `{k, T{}}`**。

- 只用来读会悄悄改变容器（内存、大小、遍历结果）；
- **`multimap` 不支持 `[]`**（一个键可能对应多个值）。

### 3.2 只查不增：`find` / `count`

```cpp
m.find(3);     // 迭代器；不存在返回 m.end()
m.count(3);    // 0 或 1（multi 版本可 >1）
m.contains(3); // C++20
```

- `set`/`map`：`count` 只可能是 0 或 1；
- `multiset`/`multimap`：`count` 是等价键个数。

### 3.3 multimap 打印同一键的全部元素

**① find + count**（依赖迭代器在等价区间内连续）

```cpp
auto it  = mm.find(2);
auto cnt = mm.count(2);
while (cnt > 0) { std::cout << it->second << ','; ++it; --cnt; }
```

**② lower_bound / upper_bound**

```cpp
auto beg = mm.lower_bound(2);   // 第一个键 >= 2
auto end = mm.upper_bound(2);   // 第一个键 >  2
while (beg != end) { std::cout << beg->second << ','; ++beg; }
```

**③ equal_range**（推荐）

```cpp
auto pos = mm.equal_range(2);   // pair<lower, upper>
while (pos.first != pos.second) { std::cout << pos.first->second << ','; ++pos.first; }
```

> **Note**：`find` 对 `multimap` 只保证返回“某个”等价元素，不保证是第一个。要写严格可移植的代码，用 `equal_range`。
> 

### 3.4 三个对照

- `set` vs `multiset`：是否允许重复键；
- `set` vs `map`：只存键 vs 键值对；
- `map` vs `multimap`：有 `[]` 且 `insert` 返回 `pair<iterator,bool>` vs 无 `[]` 且返回 `iterator`。

---

## 4. 无序容器

### 4.1 与有序容器的差别

|  | `set`/`map` | `unordered_*` |
| --- | --- | --- |
| 组织依据 | `operator<` | 哈希函数 + `operator==` |
| 查找/插入/删除 | `O(log n)` | 平均 `O(1)`，最坏 `O(n)` |
| 遍历顺序 | 升序 | 不确定 |
| `lower_bound` 等 | 有 | 无 |
| `<` 比较 | 支持 | 不支持，只有 `==` |

```
哈希表结构（链地址法）：

  h(key) → 桶下标
  ┌───┬────────────────────────┐
  │ 1 │ "Wen Y." → "Yang S."   │   ← 冲突时桶内串起来，用 == 逐个排除
  │ 3 │ "Yang W." → "Yang M."  │
  └───┴────────────────────────┘
```

### 4.2 类型与签名

```cpp
#include <unordered_set>    // unordered_set, unordered_multiset
#include <unordered_map>    // unordered_map, unordered_multimap

template <class Key,
          class Hash = std::hash<Key>,
          class KeyEqual = std::equal_to<Key>,
          class Allocator = std::allocator<Key>>
class unordered_set;
```

操作与有序容器基本一致（`insert`/`erase`/`find`/`count`/`equal_range`），**没有** `lower_bound`/`upper_bound`。

### 4.3 对键类型的要求

**硬约束**：`x == y` ⟹ `hash(x) == hash(y)`。反向不要求（允许冲突）。

内置算术类型、指针、`std::string`、`shared_ptr` 等已有 `std::hash`；自定义类型必须自己提供。

### 4.4 自定义哈希的两种写法

**① 自定义函数对象**

```cpp
struct Person {
    std::string name;
    int age;
    bool operator==(const Person& rhs) const {       // KeyEqual 默认需要它
        return name == rhs.name && age == rhs.age;
    }
};
struct PersonHash {
    std::size_t operator()(const Person& p) const {
        std::size_t h1 = std::hash<std::string>{}(p.name);
        std::size_t h2 = std::hash<int>{}(p.age);
        return h1 ^ (h2 << 1);                        // 组合哈希
    }
};
std::unordered_set<Person, PersonHash> people;
```

**② 特化 `std::hash`**

```cpp
namespace std {
template <>
struct hash<Person> {
    std::size_t operator()(const Person& p) const {
        std::size_t h1 = std::hash<std::string>{}(p.name);
        std::size_t h2 = std::hash<int>{}(p.age);
        return h1 ^ (h2 << 1);
    }
};
}
std::unordered_set<Person> people2;
```

|  | 自定义 functor | 特化 `std::hash` |
| --- | --- | --- |
| 用法 | `unordered_set<T, MyHash>` | `unordered_set<T>` |
| 影响范围 | 仅显式指定的地方 | 全局 |
| 灵活性 | 可多套策略 | 每类型只能一个 |

> **Note**：标准只允许为**用户自定义类型**特化 `std::hash`；特化 `std::hash<int>` 等属于未定义行为。
> 

### 4.5 失效与复杂度

- 平均 `O(1)`，最坏 `O(n)`（全部冲突退化成链表）；
- **rehash 时所有迭代器失效**，但引用/指针仍有效（元素不搬动）；
- 遍历顺序不可依赖。

---

## 5. 泛型算法总览与只读算法

### 5.1 共同约定

```
所有算法都在 [beg, end) 上工作，只通过迭代器读写元素，不改变容器大小，不检查边界。
```

- 泛型：只依赖迭代器能力，与容器类型无关；
- 不改变大小：想增长用插入迭代器，想删除用 `erase`；
- 不检查边界：空间够不够、迭代器是否失效，由调用者负责。

### 5.2 `find` 与手写版

```cpp
std::vector<int> vec{2, 3, 5, 7};
auto it1 = std::find(vec.cbegin(), vec.cend(), 3);   // 指向 3
auto it2 = std::find(vec.cbegin(), vec.cend(), 4);   // == cend()
```

```cpp
template <class Iter, class T>
Iter my_find(Iter beg, Iter end, const T& value) {
    while (beg != end) {
        if (*beg == value) return beg;
        ++beg;
    }
    return end;
}
```

**找到返回迭代器，找不到返回 `end`**——直接解引用返回值而不判空是经典错误。

### 5.3 谓词版本

```cpp
bool is_odd(int x) { return x % 2 != 0; }

auto it4 = std::find_if(vec.cbegin(), vec.cend(), is_odd);                      // 指向 3
auto it5 = std::find_if_not(vec.cbegin(), vec.cend(), [](int x){ return x > 0; });  // cend()
```

```cpp
template <class Iter, class Pred>
Iter my_find_if(Iter beg, Iter end, Pred p) {
    while (beg != end) {
        if (p(*beg)) return beg;
        ++beg;
    }
    return end;
}
```

`Pred` 是模板参数，函数指针 / lambda / 函数对象都能传，编译器实例化后能内联。

### 5.4 一组查找算法

| 算法 | 找什么 |
| --- | --- |
| `find(b, e, v)` | 单个值 |
| `find_if(b, e, p)` | 第一个满足 `p` |
| `find_if_not(b, e, p)` | 第一个不满足 `p` |
| `find_first_of(b, e, sb, se)` | 第一个出现在另一区间中的元素 |
| `search(b, e, sb, se)` | 子序列第一次出现 |
| `find_end(b, e, sb, se)` | 子序列最后一次出现 |
| `adjacent_find(b, e)` | 第一对相邻相等元素 |

```cpp
std::string text = "the quick brown fox", vowels = "aeiou";
auto v = std::find_first_of(text.begin(), text.end(), vowels.begin(), vowels.end());

std::vector<int> nums{1, 2, 2, 3, 3, 3};
auto dup = std::adjacent_find(nums.begin(), nums.end());   // 指向第一个 2
```

复杂度：`find`/`adjacent_find` 是 `O(n)`；`find_first_of`、`search`、`find_end` 最坏 `O(n·m)`。

### 5.5 只读的计数与判定

```cpp
std::count(v.begin(), v.end(), 3);
std::count_if(v.begin(), v.end(), pred);
std::all_of(v.begin(), v.end(), pred);
std::any_of(v.begin(), v.end(), pred);
std::none_of(v.begin(), v.end(), pred);
std::equal(a.begin(), a.end(), b.begin());
```

---

## 6. 写元素的算法与插入迭代器

### 6.1 前提：目标必须有空间

```cpp
std::vector<int> v;
std::fill_n(v.begin(), 10, 0);   // 未定义行为：空容器没有 10 个位置
```

算法不携带容器容量信息，**越界不会报错、直接崩或写坏内存**。

两条正确路线：先 `resize`，或用插入迭代器。

### 6.2 `fill` / `fill_n`

```cpp
std::fill(beg, end, value);
std::fill_n(beg, count, value);   // count 是"写几个"，不是结束位置
```

```cpp
template <class Iter, class T>
void my_fill(Iter beg, Iter end, const T& value) {
    while (beg != end) { *beg = value; ++beg; }
}
template <class Iter, class Size, class T>
Iter my_fill_n(Iter beg, Size count, const T& value) {
    for (Size i = 0; i < count; ++i) *beg++ = value;
    return beg;
}
```

### 6.3 插入迭代器：让算法“长”容器

```cpp
std::vector<int> v;
auto it = std::back_inserter(v);
*it = 42;             // v == {42}      —— 实际调用 v.push_back(42)
*it = 43;             // v == {42, 43}
std::fill_n(it, 3, 0);// v == {42, 43, 0, 0, 0}
```

| 适配器 | 底层调用 | 要求 |
| --- | --- | --- |
| `back_inserter(c)` | `c.push_back(x)` | `vector`/`deque`/`list`/`string` |
| `front_inserter(c)` | `c.push_front(x)` | `deque`/`list`/`forward_list` |
| `inserter(c, pos)` | `c.insert(pos, x)` | 几乎所有容器 |

```cpp
std::vector<int> v{42, 43, 0, 0, 0};
std::front_inserter(v);          // 编译错误：vector 没有 push_front

std::deque<int> dq{42, 43, 0, 0, 0};
auto fit = std::front_inserter(dq);
*fit = 0;                        // {0, 42, 43, 0, 0, 0}
*fit = -1;                       // {-1, 0, 42, 43, 0, 0, 0}

auto iit = std::inserter(v, v.begin());
*iit = 0;                        // {0, 42, 43, 0, 0, 0}
*iit = -1;                       // {-1, 0, 42, 43, 0, 0, 0}
```

### 6.4 `copy` / `copy_if`

```cpp
std::deque<int>  ivec{1};
std::vector<double> dvec{2.2, 3.3};

std::copy(ivec.begin(), ivec.end(), dvec.begin());              // dvec: 1.0, 3.3（覆盖）
std::copy(dvec.begin(), dvec.end(), std::back_inserter(ivec));  // ivec: 1, 1, 3（增长，double→int 截断）
```

两个必答问题：**目标空间够不够**、**类型能不能转换**。

> **Note**：`copy`/`copy_if` 要求源区间与目标区间**不重叠**。`copy_if(v.begin(), v.end(), v.begin(), pred)` 这类自赋值技术上属于未定义行为。原地筛选请用 `remove_if` + `erase`（§8）。
> 

### 6.5 `replace` 系列

```cpp
std::replace(beg, end, old, new);
std::replace_if(beg, end, pred, new);
std::replace_copy(beg, end, d_beg, old, new);        // 源不变
std::replace_copy_if(beg, end, d_beg, pred, new);
```

```cpp
std::vector<int> vec{2, 3, 5, 7};
std::replace(vec.begin(), vec.end(), 3, -3);                    // 2 -3 5 7
std::replace_if(vec.begin(), vec.end(), [](int x){ return x > 0; }, -5);  // -5 -3 -5 -5
```

命名规律：带 `_copy` 的 = 不动源、结果写到别处。

### 6.6 `for_each` 与 `transform`

```cpp
void neg_inplace(int& x) { x = -x; }
int  neg(int x)          { return -x; }

std::for_each(vec.begin(), vec.end(), neg_inplace);        // 原地修改
std::transform(vec.begin(), vec.end(), vec.begin(), neg);  // 变换后写回
```

- `for_each`：执行副作用（打印、累加、修改），不生产新序列；
- `transform`：把元素映射成新值写到目标区间（可与源相同）。

### 6.7 三个坑

1. 目标空间不足 → 插入迭代器或先 `resize`；
2. 区间重叠 → 别用 `copy`，用 `remove` 系列；
3. 关联容器的键是 `const`，不能用 `transform` 改键/改 `set` 元素——要改只能取出、删、重插。

---

## 7. 重排算法

### 7.1 `sort`

```cpp
std::sort(v.begin(), v.end());                                  // 升序
std::sort(v.begin(), v.end(), [](int a, int b){ return a > b; });// 降序
```

`O(n log n)`，要求随机访问迭代器（`list` 用成员 `sort()`），**不稳定**。

### 7.2 `partial_sort`

`partial_sort(beg, mid, end)`：`[beg, mid)` 是最小的 `mid-beg` 个**且有序**，其后无序。适合 Top-K。

### 7.3 `nth_element`

`nth_element(beg, mid, end)`：`*mid` 等于“完全排序后该位置的值”，且左侧都 `<=` 它、右侧都 `>=` 它，但两侧内部无序。平均 `O(n)`。

```cpp
std::vector<int> v2{1, 1, 2, 3, 5, 8, 3, 1, 4};
std::nth_element(v2.begin(), v2.begin() + v2.size() / 2, v2.end());
// v2[4] == 3，但整个 v2 不是升序
```

### 7.4 `partition`

`partition(beg, end, pred)`：返回分界点 `mid`，`[beg, mid)` 满足 `pred`，`[mid, end)` 不满足；两组内部顺序不保证。

```cpp
auto mid = std::partition(v.begin(), v.end(), [](int x) { return x % 2 != 0; });
// *mid 是第一个偶数，具体是哪一个取决于实现
```

### 7.5 稳定性

`sort` / `partition` 不保留等价元素相对顺序；需要时用 `stable_sort` / `stable_partition`（可能需要额外内存）。

### 7.6 用 `partition` 手写快排

```cpp
template <typename Iter>
void my_qsort(Iter beg, Iter end) {
    if (beg == end) return;
    auto pivot = *(end - 1);
    auto mid = std::partition(beg, end - 1,
                              [pivot](const auto& x) { return x < pivot; });
    std::swap(*mid, *(end - 1));
    my_qsort(beg, mid);
    my_qsort(mid + 1, end);
}
```

三步：选支点 → 分区 → 递归。支点取末元素在已排序数据上会退化 `O(n²)`，真实实现会随机化或三者取中。

---

## 8. 删除算法：`remove` 与 `unique`

### 8.1 `remove` 只“往前挪”，不删

```cpp
std::vector<int> v{1, 1, 2, 3, 5, 8, 13, 21};
auto it = std::remove_if(v.begin(), v.end(), [](int x) { return x % 2 == 0; });

// 处理前：1 1 2 3 5 8 13 21
// 处理后：1 1 3 5 13 21 | 13 21
//                       ↑ it（新逻辑结尾）
v.erase(it, v.end());     // 1 1 3 5 13 21
```

尾部残留值是“有效但未指定”，不要再用。**必须配 `erase`**，因为算法不能改变容器大小。

```cpp
v.erase(std::remove_if(v.begin(), v.end(), pred), v.end());   // erase–remove idiom
```

`[Note]` C++20 起可用 `std::erase_if(v, pred)`。

### 8.2 `unique` 只去相邻重复

```cpp
std::vector<int> v{1, 1, 2, 3, 5, 8, 3, 1};
std::sort(v.begin(), v.end());                // 1 1 1 2 3 3 5 8
auto it = std::unique(v.begin(), v.end());    // 1 2 3 5 8 | 残渣
v.erase(it, v.end());                         // 1 2 3 5 8
```

去重的标准套路是 **sort 后 unique**（`O(n log n)`）；不排序时只有相邻重复会被去掉。

---

## 9. 函数式编程与 lambda

### 9.1 函数式编程关键词

- **函数是一等公民**：可赋值给变量、作为参数、作为返回值；
- **纯函数**：无副作用，同输入同输出；
- **高阶函数**：接收或返回函数。

C++ 里“函数”的载体：普通函数、函数指针、函数对象（functor）、lambda。

### 9.2 lambda 语法

```cpp
[capture] (parameters) -> return_type { body }

auto add = [](int a, int b) { return a + b; };
auto sq  = [](double x) -> double { return x * x; };
```

### 9.3 捕获列表

| 写法 | 含义 |
| --- | --- |
| `[]` | 不捕获 |
| `[x]` | 按值（内部 const 副本） |
| `[&x]` | 按引用 |
| `[=]` | 全部按值 |
| `[&]` | 全部按引用 |
| `[=, &x]` | 默认值 + x 引用 |
| `[&, x]` | 默认引用 + x 值 |

```cpp
int x = 0, y = 5;
auto f = [&x, y]() {
    x = 3;        // 可以
    // y = 0;     // 错误：按值副本是 const
};
f();              // x == 3, y == 5

auto g = [&x, y]() mutable {
    x = 4;        // 改外部
    y = 4;        // 改内部副本
};
g();              // x == 4, y == 5
```

`mutable` 只允许改**副本**，外部变量不受影响。

### 9.4 参数与返回类型

```cpp
int base = 5;
auto add_base = [base](auto val) { return base + val; };   // 泛型参数（C++14）
add_base(3);     // 8（int）
add_base(2.5);   // 7.5（double）
```

返回类型规则：

- 默认从 `return` 推导；
- 花括号返回值无法推导，必须显式：`[]() -> std::vector<int> { return {1, 2}; }`；
- 多个 `return` 必须推出同一类型（`return true;` 与 `return 0;` 冲突 → 编译错误）。

### 9.5 lambda 的实质与坑

lambda 是编译器生成的**匿名函数对象**：捕获列表是成员，函数体是 `operator()`。

- 无捕获的 lambda 可转为函数指针；有捕获的不行；
- 零额外开销（可内联），比 `std::function` 快；
- **按引用捕获的变量必须活到 lambda 被调用时**，否则悬垂；存进容器/异步执行时尤其危险。

---

## 10. 偏函数应用与柯里化

### 10.1 偏函数应用

固定部分参数，得到参数更少的新函数：

```cpp
constexpr double G = 6.674e-11;   // 放在命名空间作用域，lambda 无需捕获
auto force = [](double m1, double m2, double r) { return G * m1 * m2 / r / r; };

auto force_r1 = [force](double m1, double m2) { return force(m1, m2, 1.0); };
auto force_r2 = [force](double m1, double m2) { return force(m1, m2, 2.0); };
```

注意：如果 `G` 是**局部**变量，即使声明为 `const`，lambda 里直接用也会报“未捕获”——要么捕获 `[G]`，要么把它放到命名空间作用域。这是 lambda 与普通函数体在名字查找上的实际差异。

lambda 是对象，所以可以按值捕获另一个 lambda。

用 `std::bind`：

```cpp
#include <functional>
using namespace std::placeholders;

auto force_with_2m = std::bind(force, _1, _2, 2.0);
```

`_1`、`_2` 是占位符，`2.0` 是固定参数。`[Note]` 现代 C++ 更推荐 lambda。

### 10.2 柯里化

`f(a, b, c)` → `f(a)(b)(c)`：

```cpp
auto curried_force = [](double m1) {
    return [=](double m2) {
        return [=](double r) {
            return G * m1 * m2 / r / r;
        };
    };
};
curried_force(1.0)(2.0)(3.0);   // == force(1.0, 2.0, 3.0)
```

**每层都要按值捕获上一层参数**，否则内层执行时外层已返回、引用悬垂。

### 10.3 实际价值

- **配置化回调**：把已固定参数的函数存起来；
- **适配一元接口**：算法要一元谓词，而判断需要额外参数（阈值）→ 用 lambda 把阈值捕获进去：

```cpp
double threshold = 3.5;
auto above = [threshold](double x) { return x > threshold; };
std::count_if(v.begin(), v.end(), above);
```

---

## 11. 考场速查

### 11.1 主题 × 考法 × 陷阱

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| 容器选择 | 按需求选容器 | list 中间插入需已有迭代器 |
| set/map 插入 | 判断返回值、size、内容 | map 不覆盖已有键；multimap 都插入 |
| erase | 返回值与剩余内容 | 按值删返回个数；按位置删返回下一个 |
| `[]` | 判断 size 变化 | 不存在的键会被插入 |
| multimap | 打印某键全部值 | find 不保证是第一个；用 equal_range |
| 无序容器 | 判断顺序/失效 | 遍历顺序不确定；rehash 迭代器失效 |
| 自定义 hash | 补 hash/== | 只写 hash 不写 `==` 编译失败 |
| find | 输出/返回值判断 | 直接解引用 end |
| 写算法 | 判断是否 UB | 目标空间不足；区间重叠 |
| 插入迭代器 | 判断能否编译 | `front_inserter` 用于 vector |
| sort 系列 | 判断结果/稳定性 | nth_element 只保证单点；sort 不稳定 |
| remove | 判断容器最终内容 | 忘 erase；尾部残留值不可用 |
| unique | 判断结果 | 只去相邻重复，需先 sort |
| lambda | 判断 x/y 的值 | 按值捕获是 const 副本；mutable 只改副本 |
| 返回类型 | 判断能否编译 | 多个 return 类型不一致；花括号需显式 |
| 偏函数/柯里化 | 判断调用结果 | 柯里化每层都要按值捕获 |

### 11.2 必背骨架

**① 只读查找**

```cpp
auto it = std::find(v.begin(), v.end(), value);
if (it != v.end()) { /* *it */ }
```

**② 补插入/删除**

```cpp
std::copy(src.begin(), src.end(), std::back_inserter(dst));
v.erase(std::remove_if(v.begin(), v.end(), pred), v.end());
```

**③ 去重**

```cpp
std::sort(v.begin(), v.end());
v.erase(std::unique(v.begin(), v.end()), v.end());
```

**④ multimap 区间遍历**

```cpp
auto r = mm.equal_range(key);
for (auto it = r.first; it != r.second; ++it) { /* it->second */ }
```

**⑤ 无序容器自定义键**

```cpp
struct H { std::size_t operator()(const T& t) const { return /* combine */; } };
std::unordered_set<T, H> s;      // 同时需要 T::operator==
```

**⑥ lambda 捕获**

```cpp
int k = 3;
std::count_if(v.begin(), v.end(), [k](int x) { return x > k; });
```

### 11.3 高频错误清单

| # | 错误 | 后果 |
| --- | --- | --- |
| E1 | `m[k]` 只读不写 | 悄悄插入默认值 |
| E2 | 以为 `map::insert` 会覆盖 | 旧值保留 |
| E3 | 依赖 `unordered_*` 遍历顺序 | 行为不可预测 |
| E4 | 自定义哈希但没写 `operator==` | 编译错误 |
| E5 | 特化 `std::hash<int>` | 未定义行为 |
| E6 | `fill_n` 写空容器 | 未定义行为 |
| E7 | `copy` 目标空间不足 | 越界写 |
| E8 | `copy_if` 源目标重叠 | 未定义行为 |
| E9 | `copy` 到不同类型容器 | 隐式转换截断/精度丢失 |
| E10 | `front_inserter` 用于 `vector` | 编译错误 |
| E11 | 直接解引用 `find` 返回值 | 找不到时 UB |
| E12 | `remove` 后不 `erase` | 大小没变，尾部残渣 |
| E13 | 未排序就 `unique` | 只去掉相邻重复 |
| E14 | `nth_element` 以为整体有序 | 只有 mid 位置正确 |
| E15 | 用 `sort` 求 Top-K | 应使用 `partial_sort`/`nth_element` |
| E16 | lambda 按引用捕获局部变量后又存起来 | 悬垂引用 |
| E17 | `mutable` 以为能改外部变量 | 只改副本 |
| E18 | lambda 多个 return 类型不一致 | 编译错误 |
| E19 | 柯里化内层未按值捕获 | 悬垂引用 |
| E20 | 关联容器用 `transform` 改元素 | 元素 const，编译错误 |

### 11.4 一句话总纲

**有序容器用比较换顺序，无序容器用哈希换速度；算法只经由迭代器操作值、从不改变容器大小——所以“增长”要靠插入迭代器，“删除”要靠 remove 系列加 erase；lambda 把上下文带进一元接口，是所有算法的通用粘合剂。**