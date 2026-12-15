---
layout: default
title: Lec11 Quick Notes
parent: Lec11
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

# UFUG2601 Lec11 — Container & Stack/Queue｜Quick Review

## UFUG2601 Lec11 — Container & Stack/Queue

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：模板 → 容器 → 迭代器 → 增删与失效 → 适配器 → priority_queue → set/map。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点。
> 

---

## 1. 一页地图

```
容器与适配器
├── 模板（把类型做成参数，编译期生成代码）
│   ├── 为什么：每种类型写一遍 / 继承+void* 都不行
│   ├── 编译期多态 vs 运行期多态（模板 vs virtual）
│   ├── 函数模板：template <typename T>，推导 / 显式实参 / 实例化
│   ├── 类模板：类外定义要 template<...> + <T>
│   └── 硬约束：定义必须对使用点可见（放头文件）
├── 容器三大类
│   ├── 顺序：vector / deque / list / forward_list / array / string
│   ├── 关联：set / map（按键有序，O(log n)）
│   └── 无序：unordered_*（哈希，平均 O(1)）
├── 迭代器：像指针的对象，[begin, end) 半开区间
│   ├── 能力分级：前向 / 双向 / 随机访问
│   └── 泛型函数：模板 + begin/end 解耦容器与算法
├── 通用操作：构造（拷贝 vs 区间）、赋值、assign、swap、比较
├── 访问修改：front/back/at/[]、push/emplace、insert（插在 iter 前）、erase、resize
├── 迭代器失效：vector 扩容全废；list 只废被删的；deque 迭代器总废
│   └── 边遍历边删：用 erase 返回值更新迭代器
├── 适配器：stack / queue（成员 + 转发，没有迭代器）
├── priority_queue：默认大顶堆，greater → 小顶堆，比较器三种写法
└── set / map：insert 返回 pair<bool>；map[] 会插入；等价 ≠ 相等
```

---

## 2. 模板：为什么与是什么

不用模板的两条路都差：逐类型复制（逻辑重复）、继承 + `void*`（类型丢失、要新类、虚调用开销）。

```cpp
template <typename T>
struct Node { T data; Node* next; };

template <typename T>
class SinglyLinkedList {
public:
    void insert(const T& v) { /* 只写一次 */ }
};

SinglyLinkedList<int> li;
```

> **Mental Model**：模板是“生成函数/类的配方”，**编译期**按参数生成实体；不实例化就没有代码。
> 

|  | 模板（静态） | 虚函数（动态） |
| --- | --- | --- |
| 决定时机 | 编译期 | 运行期 |
| 代码 | 每类型一份 | 一份 |
| 开销 | 零（可内联） | 间接跳转 |
| 体积 | 膨胀 | 固定 |
| 错误 | 编译期 | 运行期 |

**一句话**：模板解决“同一逻辑、不同类型”，虚函数解决“同一接口、不同行为”。

---

## 3. 函数模板

```cpp
template <typename T>
T add(T a, T b) { return a + b; }

add(2, 3);              // T = int
add<double>(2.2, 3.3);  // 显式指定
add<int>(2.2, 3.3);     // int，double 被转换 → 5
```

- `typename` 与 `class` 基本等价；依赖类型名要用 `typename T::type`。
- **推导冲突**：`add(2, 3.3)` 报错（T 一处 int 一处 double）。解法：显式 `add<double>(...)` 或写两个类型参数 + `auto` 返回。
- **返回类型不参与推导**：`template<T1,T2,T3> T3 f(...)` 的 `T3` 必须显式给出。
- **显式指定类型时不要求实参精确匹配**，会隐式转换——结果可能不是你预期的。

> **Rule**：模板**定义必须对使用点可见**（通常放头文件）。定义放 `.cpp` → 链接期 `undefined reference`。
> 

---

## 4. 类模板

```cpp
template <typename T>
class SinglyLinkedList {
public:
    void insert(const T& value);      // 声明
private:
    struct Node { T data; Node* next; };   // 注入类名，可省 <T>
    Node* head;
};

template <typename T>
void SinglyLinkedList<T>::insert(const T& value) { /* 定义 */ }
```

- 类外定义：`template <typename T>` 与 `SinglyLinkedList<T>::` 都不能省。
- 别名：`using IntLink = SinglyLinkedList<int>;`、`template<class T> using Link = SinglyLinkedList<T>;`
- **成员函数按需实例化**：没调用的成员即使对某类型不合法也不报错。
- 每份实例化的静态成员互相独立。
- 模板参数可带默认值（`vector<T, Allocator = allocator<T>>`）。

---

## 5. 容器总览与选择

**容器存元素的副本**，元素须可拷贝；放多态对象要用指针（`vector<unique_ptr<Base>>`）。

| 容器 | 随机访问 | 尾增删 | 头增删 | 中增删 | 迭代器 |
| --- | --- | --- | --- | --- | --- |
| `vector` | `O(1)` | 均摊 `O(1)` | `O(n)` | `O(n)` | 随机 |
| `deque` | `O(1)` | `O(1)` | `O(1)` | `O(n)` | 随机 |
| `list` | 无 | `O(1)` | `O(1)` | `O(1)` | 双向 |
| `forward_list` | 无 | 无 | `O(1)` | `O(1)` | 前向 |
| `array` | `O(1)` | 不能 | 不能 | 不能 | 随机 |
| `string` | `O(1)` | 均摊 `O(1)` | `O(n)` | `O(n)` | 随机 |

选择：

- **默认 `vector`**；
- 要随机访问 → `vector`/`deque`；
- 头尾都频繁增删 → `deque`；
- 中间频繁增删 → `list`（且有迭代器）；
- 小元素 + 空间敏感 → 别用 `list`；
- 边读边插中间 → 考虑“先 list 后拷贝”或“读完 sort”。

> **Rule**：容器选择取决于**访问模式**，不是“哪个数据结构更高级”。
> 

---

## 6. 迭代器

```cpp
std::vector<int> v{2, 3, 5};
for (auto it = v.begin(); it != v.end(); ++it) std::cout << *it << ' ';
for (const auto& x : v) std::cout << x << ' ';     // 范围 for
```

| 接口 | 含义 |
| --- | --- |
| `begin()`/`end()` | 首元素 / **尾后位置**（不可解引用） |
| `cbegin()`/`cend()` | 只读 |
| `rbegin()`/`rend()` | 反向（`forward_list` 无） |

**区间 `[begin, end)` 三条性质**：`begin==end` 为空；`!=` 则至少一个元素；递增可达 end。半开区间消灭了“末尾特例”。

**能力分级**：前向（`++`）→ 双向（`++/--`）→ 随机访问（`+n`、`[i]`）。算法有最低要求：`std::sort` 需随机访问（`list` 不行，用成员 `sort()`）。

```cpp
template <class Iter>
void print_range(Iter first, Iter last) {
    for (auto it = first; it != last; ++it) std::cout << *it << ' ';
}
```

`std::begin/std::end` 对内置数组也有效。

---

## 7. 通用操作

```cpp
std::vector<int> v{2,3,5};
std::vector<int> c1(v);                    // 拷贝：类型必须完全相同
std::deque<int>  c2(v.begin(), v.end());   // 区间：可跨容器/跨元素类型
std::vector<double> c3(v.begin(), v.end()); // 元素类型也换
c1 = v;                                    // 赋值：类型完全一致
c2.assign(v.begin(), v.end());             // 顺序容器：先清空再填
c1.swap(c2);                               // O(1)，迭代器仍有效（array/string 例外）
```

比较：`==` 全部支持；`<` 等除无序容器；逐元素字典序，前缀更小。元素用 `operator==` / `operator<`；只定义这两个时可用 `std::rel_ops` 补其余（C++20 废弃）。

---

## 8. 访问与修改

```cpp
v.front() = 10;      // 引用，可写；除 forward_list 外有 back
v[1];                // 不检查
v.at(1);             // 越界抛 out_of_range

v.push_back(x); v.emplace_back(args);        // 尾部（array/forward_list 除外）
l.push_front(x);                              // list/forward_list/deque
l.insert(it, x);                              // 插在 it 之前！返回新元素迭代器
it = v.erase(it);                             // 返回下一个
v.resize(15, -1);                             // 只作用于尾部
```

- **`insert` 插在 `iter` 之前**，`insert(end(), x)` 等于尾插。
- `emplace` 就地构造，省一次临时对象 + 移动。
- `pop` 不返回值；`erase` 返回下一个。

---

## 9. 迭代器失效

| 容器 | 删除 | 插入 |
| --- | --- | --- |
| `list`/`forward_list` | 只废被删元素 | 全有效 |
| `vector`/`string` | 删除点前有效，之后失效，`end()` 总失效 | 重新分配→全失效；否则插入点后失效 |
| `deque` | 迭代器总失效；中间删时引用也失效 | 迭代器总失效；中间插时引用失效 |

**正确边遍历边删**：

```cpp
for (auto it = v.begin(); it != v.end();) {
    if (*it % 2 == 0) it = v.erase(it);   // 删了不自增
    else              ++it;
}

// 或
v.erase(std::remove_if(v.begin(), v.end(), pred), v.end());
```

**`vector` 与 `list` 的对照**：存 `end()` 反复插入——`list` 合法，`vector` 在第一次插入触发重分配后即失效。

> **Rule**：循环条件里每次重取 `end()`；修改后用返回值更新迭代器；`erase` 后不 `++`。
> 

`forward_list` 没有 `insert/erase`，用 `insert_after`/`erase_after` + `before_begin()`；删除需要 `prev`、`curr` 两个迭代器。

---

## 10. 适配器：stack / queue

```cpp
std::stack<int> s;
s.push(3); s.push(5);
s.top();      // 5
s.pop();      // void，不返回元素
s.size(); s.empty();

std::queue<int> q;
q.push(3); q.push(5);
q.front(); q.back(); q.pop();
```

- 适配器 = **成员 + 转发**，没有迭代器、不能遍历。
- `stack`：底层需 `back/push_back/pop_back` → `vector`/`deque`/`list`。
- `queue`：底层需 `front/back/push_back/pop_front` → **不能用 `vector`**（无 `pop_front`），用 `deque`/`list`。
- 默认 `deque`：两端 `O(1)`、不整体搬移；`queue` 更是唯一无额外开销选择。
- 空容器上 `top/front/pop` 是 UB。

判据：要表达访问纪律（括号匹配、DFS/BFS、任务队列）→ 适配器；要遍历/随机访问 → 容器。

---

## 11. priority_queue

```cpp
template <class T, class Container = std::vector<T>,
          class Compare = std::less<typename Container::value_type>>
class priority_queue;

std::priority_queue<int> pq;                                  // 大顶堆
std::priority_queue<int, std::vector<int>, std::greater<int>> minq;  // 小顶堆
```

- 默认 **大顶堆**（`top()` 是最大）；`greater` 反转成小顶堆。
- `pair` 先比 `first` 再比 `second`。
- `top()` 返回 const 引用，不能改；要改优先级就 pop→改→push。
- `push`/`pop` 是 `O(log n)`，`top` 是 `O(1)`；区间构造是建堆 `O(n)`。
- 比较器必须严格弱序（用 `<`，别用 `<=`）。

三种比较方式：

```cpp
// ① 重载 operator<
struct Task {
    int priority; std::string desc;
    bool operator<(const Task& rhs) const { return priority < rhs.priority; }
};

// ② 函数对象
struct Cmp { bool operator()(const Task& a, const Task& b) const { return a.priority < b.priority; } };
std::priority_queue<Task, std::vector<Task>, Cmp> pq2;

// ③ lambda（模板参数要类型 → decltype + 传对象）
auto cmp = [](const Task& a, const Task& b) { return a.priority < b.priority; };
std::priority_queue<Task, std::vector<Task>, decltype(cmp)> pq3(cmp);
```

---

## 12. set / map 基础

```cpp
std::set<int> s{3,1,4,1,5,9};         // 1 3 4 5 9
std::multiset<int> ms{3,1,4,1,5,9};   // 1 1 3 4 5 9

auto r = s.insert(4);   // pair<iterator, bool>：位置 + 是否新插入
s.erase(4);             // 返回删除个数
s.erase(it);            // 返回下一个

std::map<std::string,int> wc;
++wc["hello"];          // 键不存在则插入 {"hello",0} 再 ++
```

- `set` 元素是 **const**；迭代器双向；遍历升序。
- **`map[key]` 在键不存在时插入默认值**；只查用 `at`（抛异常）或 `find`（不插入）。
- **等价 ≠ 相等**：`set` 用比较器判 `!comp(a,b) && !comp(b,a)`。若 `operator<` 只比 `val`，则 `{1,'A'}` 与 `{1,'C'}` 被视为同一个键 → `set` 只留第一个，`multiset` 全留。
- 复杂度：增删查 `O(log n)`，遍历 `O(n)` 升序。
- 有序 vs 无序：需要顺序/区间查询用 `set`/`map`，纯查找用 `unordered_*`。

---

## 13. 高频易错速查

| 错误 | 后果 |
| --- | --- |
| 模板定义放 `.cpp` | 链接错误 |
| 类外定义漏 `template<...>` / `<T>` | 编译错误 |
| 混用类型调用模板 | 推导冲突 |
| 以为 `add<int>(2.2,3.3)` 得 5.5 | 实参被转换 |
| `vector<Animal>` 装派生 | 切片 |
| `list` 上 `it+n` 或 `std::sort` | 编译错误 |
| 解引用 `end()` | UB |
| `vector` 当 `queue` 底层 | 编译错误 |
| `pop()` 后取元素 | 返回 void |
| 空容器 `front/back/top` | UB |
| `erase(it)` 后 `++it` | UB |
| 缓存 `vector::end()` 跨插入 | 失效 |
| 以为 `priority_queue` 小顶堆 | 默认大顶堆 |
| 比较器用 `<=` | 破坏严格弱序 |
| `map[]` 只查不增 | 悄悄插入 |
| `resize` 插中间 | 只作用于尾部 |

**一句话总纲**：模板把类型变成编译期参数；容器把存储标准化成迭代器接口。用对容器只要三件事——**选对访问结构、失效后不用旧迭代器、记住适配器与 map 的特殊语义**。

---