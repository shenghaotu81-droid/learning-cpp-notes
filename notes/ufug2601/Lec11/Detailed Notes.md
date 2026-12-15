---
layout: default
title: Lec11 Detailed Notes
parent: Lec11
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

# UFUG2601 Lec11 — Container & Stack/Queue｜Detail Notes

## UFUG2601 Lec11 — Container & Stack/Queue

### Detailed Notes / Learning Record

> **用途**：复习与回查。自包含——不需要讲义也能读；每个机制给「为什么 → 怎么用 → 契约 → 坑」。
**主线**：模板（为什么要）→ 函数模板 → 类模板 → 容器总览 → 迭代器 → 通用操作 → 访问与修改 → 迭代器失效 → 适配器（stack/queue）→ priority_queue → set/map 基础。
**标记**：`[Course Core]` 本讲主线；`[Supplement]` 为理解补充；`[Note]` 实现/版本提示。
**口径**：结论按 C++17 标准与通用实现陈述；只有依赖具体实现的地方才单独标注。
> 

---

## 1. 为什么需要模板

### 1.1 一个只能装 int 的链表

```cpp
struct Node {
    int data;
    Node* next;
};
class SinglyLinkedList { /* head、insert、display…… */ };
```

想再装 `char`、`double`，两条“不用模板”的路都难用：

**逐类型复制**：`CharLinkedList`、`DoubleLinkedList` 各写一份，逻辑一字不差。改一个 bug 要改三处，每加一个类型再抄一遍。

**继承 + `void*`**：节点基类 + `IntNode`/`CharNode` 派生类，链表基类用 `virtual void insert(void*) = 0`，派生类里 `*(int*)data` 强转回来。问题：每种类型仍要新类（copy-paste 没减少）、类型信息丢失（转错编译器不管）、每个节点多 vptr、插入走虚调用。

### 1.2 模板把“类型”变成参数

**核心洞察**：链表逻辑不依赖元素类型，只依赖“有一个元素”。于是把类型做成参数：

```cpp
template <typename T>
struct Node {
    T data;
    Node* next;
};

template <typename T>
class SinglyLinkedList {
public:
    void insert(const T& value) { /* 逻辑只写一次 */ }
    // display、clear、size……
};

SinglyLinkedList<int>    li;
SinglyLinkedList<char>   lc;
SinglyLinkedList<double> ld;
```

一份代码、三种类型、零额外开销。

### 1.3 模板是“生成配方”，不是“运行时容器”

> **模板是一份“生成普通函数/类的配方”，在编译期按用户给的模板参数生成具体的函数或类。**
> 

推论：

- **模板本身不是函数/类**，只是语法结构；编译器看到定义时**不生成任何代码**；
- **必须实例化才有代码**（`SinglyLinkedList<int>` 才生成实体）；
- **实例化在编译期完成**，`T` 必须编译期确定；
- 生成出来的是普通类/函数：可内联、无虚调用、无运行期类型检查——性能优势来自“成本全部转移到编译期”。

### 1.4 编译期多态 vs 运行期多态

|  | 模板（静态/编译期） | 虚函数（动态/运行期） |
| --- | --- | --- |
| 决定时机 | 编译期 | 运行期 |
| 代码生成 | 每类型一份 | 一份 |
| 调用开销 | 零（可内联） | 一次间接跳转 |
| 代码体积 | 随类型膨胀 | 固定 |
| 错误发现 | 编译期 | 运行期 |
| 编译时间 | 更长 | 短 |

一句话：**模板解决“同一份逻辑、不同类型”，虚函数解决“同一套接口、不同行为”。**

---

## 2. 函数模板

### 2.1 语法

```cpp
template <typename T>
T add(T a, T b) {
    return a + b;
}
```

- `typename` 与 `class` 在参数列表里基本等价；
- 可以有多个参数：`template <typename T1, typename T2>`；
- 在模板内部引用**依赖模板参数的类型**（如 `T::value_type`）时必须写 `typename`。

### 2.2 实例化：隐式与显式

```cpp
add(2, 3);              // 隐式推导：T = int
add<double>(2.2, 3.3);  // 显式指定：T = double
add<int>(2.2, 3.3);     // T = int，double 被转换 → 2 + 3 = 5
```

**显式指定类型时不要求实参精确匹配**，会走正常的隐式转换——这是“结果怎么不对”的常见来源。

显式实例化指令（把实体集中在某处生成）：

```cpp
template int add<int>(int, int);
```

### 2.3 推导规则与典型失败

**同一个 `T` 出现在多处时，所有实参必须推出同一类型。**

```cpp
add(2, 3.3);   // 错误：T 一处 int 一处 double
```

三种解法：

```cpp
add<double>(2, 3.3);                              // ① 显式指定
template <typename T1, typename T2>
auto add2(T1 a, T2 b) { return a + b; }           // ② 两个参数 + auto 返回（C++14）

template <typename T1, typename T2, typename T3>
T3 add3(T1 a, T2 b) { return a + b; }             // ③ 返回类型不参与推导
add3<int, double, double>(2, 3.3);                //    调用时必须显式给全
```

### 2.4 定义必须对使用点可见

**编译器在实例化那一刻必须看到完整定义**，否则不知道生成什么代码。所以函数模板/类模板的**定义通常放头文件**；只声明在头、定义在 `.cpp` 会在链接期报 `undefined reference`（模板第一号新手错误）。

要藏实现，只能用显式实例化：在 `.cpp` 里把用到的实例都显式生成。

这也是模板**编译时间更贵**的原因：每个使用它的编译单元都要重新解析和实例化。

### 2.5 什么时候写函数模板

判据：**函数体逻辑与类型无关，只依赖一组“类型必须支持的操作”**。

```cpp
template <typename T>
T my_max(const T& a, const T& b) { return (a < b) ? b : a; }
```

两个代价：错误信息变长（在实例化点报，读法是“把实参类型代进模板，看哪一步不成立”）、代码膨胀（每类型一份实例化）。

---

## 3. 类模板

### 3.1 整条链表变成模板

```cpp
template <typename T>
class SinglyLinkedList {
public:
    SinglyLinkedList() : head(nullptr) {}
    ~SinglyLinkedList() { clear(); }

    void insert(const T& value) {
        Node* n = new Node{value, head};
        head = n;
    }
    void display() const {
        for (Node* p = head; p != nullptr; p = p->next)
            std::cout << p->data << ' ';
        std::cout << '\n';
    }
    void clear() {
        while (head != nullptr) { Node* n = head; head = head->next; delete n; }
    }
private:
    struct Node { T data; Node* next; };
    Node* head;
};

SinglyLinkedList<int>  li;
li.insert(2);
li.insert(5);
li.display();            // 5 2
```

`SinglyLinkedList<int>` 与 `SinglyLinkedList<char>` 是**两个独立类型**，各自一份代码。

### 3.2 注入类名与类外定义

类内部 `Node* next;` 已隐含 `Node<T>`（注入类名）；类外定义成员时两处都不能省：

```cpp
template <typename T>
void SinglyLinkedList<T>::insert(const T& value) { /* ... */ }
```

### 3.3 别名

```cpp
typedef SinglyLinkedList<int> IntLink;      // 老写法
using CharLink = SinglyLinkedList<char>;    // 推荐

template <typename T>
using Link = SinglyLinkedList<T>;           // 别名模板
Link<double> ld;
```

### 3.4 四个约束与特性

- **定义必须在头文件**（同函数模板）。
- **成员函数按需实例化**：没调用的成员不会被实例化，即使对某些类型不合法。
    
    ```cpp
    template <typename T> struct Wrapper {
        void print() const { std::cout << value; }   // 要求 T 可 <<
        void bump() { ++value; }                     // 要求 T 可 ++
        T value;
    };
    Wrapper<std::string> w{"hi"};
    w.print();     // OK
    // w.bump();   // 调用到这里才报错
    ```
    
- **每个实例化的静态成员独立**（`Wrapper<int>::count` ≠ `Wrapper<char>::count`）。
- **模板参数可以有默认值**（标准库容器大量使用，如 `vector<T, Allocator = allocator<T>>`）。

---

## 4. 容器总览与顺序容器的取舍

### 4.1 容器的共同约定

- 都是类模板，元素类型由使用者指定；
- **存的是元素的副本**，元素必须可拷贝构造；
- “存副本”意味着想放多态对象必须放指针（`vector<unique_ptr<Base>>`）。

### 4.2 三大类

| 类别 | 代表 | 组织 | 查询 |
| --- | --- | --- | --- |
| 顺序 | `vector`、`deque`、`list`、`forward_list`、`array`、`string` | 按插入顺序 | 按位置/遍历 |
| 关联 | `set`、`map`、`multiset`、`multimap` | 按键有序（平衡树） | 按键 `O(log n)` |
| 无序 | `unordered_set`、`unordered_map` 等 | 哈希表 | 按键平均 `O(1)` |

### 4.3 顺序容器逐个看

- **`vector`**：连续内存动态数组；随机访问 `O(1)`；尾部均摊 `O(1)`；中间 `O(n)`；扩容时整体搬移。
- **`deque`**：分段连续；随机访问 `O(1)`（略慢）；头尾都 `O(1)`；中间 `O(n)`。
- **`list`**：双向链表；无随机访问；有迭代器时任意位置增删 `O(1)`；每元素两个指针。
- **`forward_list`**：单向链表；只能 `++`；**没有 `size()`**、没有 `push_back`/`back`。
- **`array`**：固定大小（`std::array<int,10>`），不能增删，无堆分配。
- **`string`**：字符专用的 vector，随机访问，尾部快。

### 4.4 能力对照

| 容器 | 随机访问 | 尾部增删 | 头部增删 | 中间增删 | 迭代器能力 |
| --- | --- | --- | --- | --- | --- |
| `vector` | `O(1)` | 均摊 `O(1)` | `O(n)` | `O(n)` | 随机访问 |
| `deque` | `O(1)` | `O(1)` | `O(1)` | `O(n)` | 随机访问 |
| `list` | 不支持 | `O(1)` | `O(1)` | `O(1)`（有迭代器） | 双向 |
| `forward_list` | 不支持 | 无 | `O(1)` | `O(1)`（有迭代器） | 前向 |
| `array` | `O(1)` | 不支持 | 不支持 | 不支持 | 随机访问 |
| `string` | `O(1)` | 均摊 `O(1)` | `O(n)` | `O(n)` | 随机访问 |

### 4.5 选择规则

- **默认 `vector`**：连续内存、缓存友好、随机访问快。
- 需要随机访问 → `vector`/`deque`。
- 头尾都频繁增删 → `deque`。
- 中间频繁增删 → `list`/`forward_list`（前提是已持有迭代器）。
- 元素很小、空间敏感 → 别用 `list`（两指针开销比例高）。
- 边读边插中间 → 先想是否必要；常用做法是“先用 list 收集，读完拷进 vector”或“读完一次性 sort”。

> **Rule**：容器选择是“访问模式”的函数，不是数据结构优劣的讨论。
> 

---

## 5. 迭代器

### 5.1 迭代器是“像指针的对象”

```cpp
std::vector<int> v{2, 3, 5};
for (auto it = v.begin(); it != v.end(); ++it)
    std::cout << *it << ' ';
```

三个基础操作：`*it`（取元素）、`++it`（前进）、`it->mem`（取成员等价 `(*it).mem`）。

**为什么要这一层**：遍历与存储方式解耦。`print(container)` 只依赖 `begin/end/*/++`，于是容器与算法可以独立演化。

代价：迭代器类型各不相同（`vector<int>::iterator` ≠ `list<int>::iterator`），泛型代码要么用 `auto`，要么把迭代器类型做成模板参数。

### 5.2 begin/end 及变体

| 接口 | 含义 |
| --- | --- |
| `begin()` / `end()` | 首元素 / **尾后位置** |
| `cbegin()` / `cend()` | 只读版本（`const_iterator`） |
| `rbegin()` / `rend()` | 反向遍历 |
| `crbegin()` / `crend()` | 只读反向 |
- `end()` **不指向任何元素**，解引用是未定义行为，只作终点标记。
- `const` 容器调用 `begin()` 返回 `const_iterator`。
- `forward_list` 没有 `rbegin/rend`。

### 5.3 区间 `[begin, end)`

成立条件：两迭代器指向同一容器，反复递增 `begin` 能到达 `end`。

三条性质：

- `begin == end` → 空区间；
- `begin != end` → 至少一个元素，可安全 `*begin`；
- 循环统一：`for (it = b; it != e; ++it)`，无末尾特例。

为什么不含 `end`：`end` 不可解引用，包含它就要在循环里处理“最后一个元素不能取”的特例。标准库所有算法统一用半开区间。

### 5.4 泛型函数

```cpp
template <class Iter>
void print_range(Iter first, Iter last) {
    for (auto it = first; it != last; ++it) std::cout << *it << ' ';
    std::cout << '\n';
}

template <class Container>
void print(const Container& c) { print_range(std::begin(c), std::end(c)); }
```

`std::begin/std::end` 对**内置数组**也有效。日常用范围 for：

```cpp
for (const auto& x : v) std::cout << x << ' ';   // 只读不拷贝
for (auto& x : v) x *= 2;                         // 需要修改
```

### 5.5 迭代器能力分级

| 类别 | 能力 | 代表 |
| --- | --- | --- |
| 输入/输出 | 单遍读写 | 流迭代器 |
| 前向 | `++` | `forward_list`、无序容器 |
| 双向 | `++`、`--` | `list`、`set`、`map` |
| 随机访问 | `+n`、`[i]`、比较 | `vector`、`deque`、`string`、`array` |

算法对迭代器能力有要求：`std::find` 要前向、`std::reverse` 要双向、`std::sort` 要随机访问（所以不能用在 `list` 上，`list` 有自己的 `sort()`）。

`list` 迭代器上写 `it + 1` 直接编译错误——编译期暴露约束。

---

## 6. 容器的通用操作

### 6.1 构造

```cpp
std::vector<int> a;                  // 空
std::vector<int> b(5);               // 5 个默认值（仅顺序容器）
std::vector<int> c(5, 3);            // 5 个 3（仅顺序容器）
std::vector<int> d{1, 2, 3};         // 列表初始化
std::vector<int> e(d);               // 拷贝构造：类型必须完全一致
std::deque<int>  f(d.begin(), d.end());   // 区间构造：可跨容器、跨元素类型
```

**拷贝构造要求容器类型 + 元素类型完全一致**；**区间构造只要求元素可转换**，于是成了通用的“容器转换”通道：

```cpp
std::deque<int>    q(v.begin(), v.end());      // vector → deque
std::vector<double> dd(v.begin(), v.end());    // 元素类型也换
std::vector<int>   r(v.rbegin(), v.rend());    // 逆序
```

### 6.2 赋值与 swap

- `c1 = c2`：要求类型完全一致；
- `assign(first, last)`（顺序容器）：**先清空再填入**，可跨类型；
- `swap(c1, c2)`：交换，通常 `O(1)`（只换内部指针），且**迭代器/引用仍有效**（现在指向另一个容器里的元素）。例外：`array`（内容内嵌，逐个换值）、`string`（实现差异）。

### 6.3 比较

- `==`/`!=`：所有容器；
- `<`、`<=`、`>`、`>=`：除无序容器外；
- 规则同字符串：逐元素比较，第一个不等处定大小；前缀则短的更小。

```cpp
std::vector<int> v1{1,3,5,7,9,12}, v2{1,3,9}, v3{1,3,5,7}, v4{1,3,5,7,9,12};
v1 < v2;    // true：第 3 个 5 < 9
v1 < v3;    // false：v3 是前缀
v1 == v4;   // true
```

自定义元素：`==` 用 `operator==`，`<` 用 `operator<`。只定义这两个时，其余四个可由 `std::rel_ops` 补齐：

```cpp
using namespace std::rel_ops;
b > a;   // 由 a < b 推出
```

`[Note]` `std::rel_ops` 在 C++20 起废弃，现代写法用三路比较 `<=>`。

---

## 7. 访问与修改

### 7.1 访问

```cpp
v.front() = 10;     // 返回引用，可写
v.back()++;         // 除 forward_list 外都有
v[1];               // 不检查越界，UB
v.at(1);            // 越界抛 std::out_of_range
```

- 空容器上 `front()`/`back()` 是 UB；
- 随机访问：`vector`、`deque`、`string`、`array`。

### 7.2 添加

| 位置 | 接口 | 支持者 |
| --- | --- | --- |
| 尾 | `push_back` / `emplace_back` | 顺序容器（`array`、`forward_list` 除外） |
| 头 | `push_front` / `emplace_front` | `list`、`forward_list`、`deque` |
| 任意位置之前 | `insert(iter, t)` / `emplace(iter, args)` | 顺序容器（`array` 除外） |

```cpp
std::list<int> l;
l.push_back(2);
l.push_front(1);
l.insert(l.begin(), 0);      // 在 begin 之前插 → 0 1 2
l.insert(l.end(), 3);        // 末尾
l.insert(l.begin(), 5, 42);  // 插 5 个 42
l.insert(l.begin(), other.begin(), other.end());
l.insert(l.begin(), {7, 8, 9});
```

**`insert` 插在 `iter` 之前，不是之后。**

**返回值（C++11 起）**：`insert`/`emplace` 返回指向新元素的迭代器，没插入则返回 `iter`；`erase` 返回被删元素的下一个。

```cpp
std::vector<double> vec;
auto iter = vec.begin();
for (int i = 0; i < 5; ++i) iter = vec.insert(iter, i);
// vec == 4 3 2 1 0：每次都插在当前 iter 之前
```

### 7.3 `push_back` vs `emplace_back`

```cpp
struct Point { double x, y; Point(double x, double y) : x(x), y(y) {} };

std::vector<Point> pts;
pts.push_back(Point{1, 2});   // 构造临时 + 移动
pts.emplace_back(1, 2);       // 直接就地构造（省一次移动）
```

`emplace` 省的是“临时对象 + 移动”；已有对象时 `push_back` 更清晰。注意 `emplace` 会隐式调用构造函数，参数不匹配时可能悄悄构造出意外对象。

### 7.4 删除

```cpp
v.pop_back();               // 除 array、forward_list
l.pop_front();              // list、forward_list、deque
v.clear();                  // 全部
it = v.erase(it);           // 返回下一个
it = v.erase(b, e);         // 返回 e
```

### 7.5 `resize`

- 变大：尾部补默认值（或 `resize(n, value)`）；
- 变小：从尾部删；
- `array` 不支持；只影响尾部，不能用于中间插入。

---

## 8. 迭代器失效

### 8.1 为什么失效

迭代器记录“怎么找到元素”。容器增删会改变内存（`vector` 扩容整体搬家、中间插入挪位；`list` 只动个别节点），旧迭代器可能指向已释放/已挪走的内存。继续用是未定义行为。

### 8.2 删除后的失效范围

| 容器 | 规则 |
| --- | --- |
| `list` / `forward_list` | 只失效指向被删元素的那一个；其他（含 `end()`）有效 |
| `vector` / `string` | 删除点之前有效；被删位置及其之后失效；`end()` 总是失效 |
| `deque` | 迭代器总是失效；中间删除时引用/指针也失效；两端删除时指向其他元素的引用/指针仍有效 |

### 8.3 插入后的失效范围

| 容器 | 规则 |
| --- | --- |
| `list` / `forward_list` | 全部有效 |
| `vector` / `string` | 重新分配 → 全部失效；未分配 → 插入点之前有效，之后失效 |
| `deque` | 迭代器总是失效；中间插入时引用/指针失效；两端插入时有效 |

### 8.4 边遍历边删：错误与正确

错误：

```cpp
std::vector<int> vec{0,1,2,3,4,5};
for (auto it = vec.begin(); it != vec.end(); ++it)
    if (*it % 2 == 0) vec.erase(it);      // UB
```

正确（用返回值更新）：

```cpp
for (auto it = vec.begin(); it != vec.end();) {
    if (*it % 2 == 0) it = vec.erase(it);   // 删了不自增
    else              ++it;
}
```

或用算法（erase–remove idiom）：

```cpp
vec.erase(std::remove_if(vec.begin(), vec.end(),
                         [](int x) { return x % 2 == 0; }), vec.end());
// C++20 起：std::erase_if(vec, pred);
```

### 8.5 `vector` 与 `list` 的对照

```cpp
std::vector<int> vec;
auto iter = vec.end();
vec.insert(iter, 0);
vec.insert(iter, 1);      // UB：第一次插入已重新分配

std::list<int> l;
auto iter2 = l.end();
l.insert(iter2, 0);
l.insert(iter2, 1);       // OK：list 的 end 稳定
```

同一个写法在两个容器上合法/非法不同，这是检验“是否真的理解失效范围”的最好例子。

```
Rule —— 遍历中修改容器
1. 循环条件里每次都重新取 end()。
2. 修改可能失效时，用返回值更新迭代器。
3. erase 后不要 ++；insert 后按返回值决定是否跳步。
4. 类型不确定时优先用算法。
```

### 8.6 `forward_list` 的特殊操作

单向链表无法轻松拿到前驱，所以没有 `insert`/`emplace`/`erase`，改为 `_after` 版本，并多一个 `before_begin()`：

```cpp
std::forward_list<int> flst{0,1,2,3,4,5};
for (auto prev = flst.before_begin(), curr = flst.begin(); curr != flst.end();) {
    if (*curr % 2 == 0) curr = flst.erase_after(prev);   // 删 prev 之后
    else { ++prev; ++curr; }
}
// 结果：1 3 5
```

- `erase_after(prev)` 返回被删元素的下一个；
- 删除时 `prev` 不动；不删时 `prev`、`curr` 一起前进。

---

## 9. 容器适配器：stack 与 queue

### 9.1 适配器是什么

**容器适配器 = 在一个顺序容器外面包一层，只暴露需要的操作。** 意义是**语义约束**：用栈就不该能随机访问中间元素。

| 适配器 | 头文件 | 纪律 |
| --- | --- | --- |
| `stack` | `<stack>` | 后进先出 |
| `queue` | `<queue>` | 先进先出 |
| `priority_queue` | `<queue>` | 取最高优先级 |

适配器**没有迭代器**、不能范围 for、不能排序。

### 9.2 `stack`

```cpp
template <class T, class Container = std::deque<T>>
class stack;

std::stack<int> s;
s.push(3); s.push(5);
s.top();     // 5（返回引用）
s.pop();     // 返回 void
s.size(); s.empty();
```

`pop` 不返回元素：需要值就“先 `top()` 再 `pop()`”。空栈上 `top()/pop()` 是 UB。

### 9.3 `queue`

```cpp
template <class T, class Container = std::deque<T>>
class queue;

std::queue<int> q;
q.push(3); q.push(5);
q.front(); q.back();
q.pop();     // 删队头
```

### 9.4 底层容器与默认选择

| 适配器 | 需要底层提供 | 可用容器 |
| --- | --- | --- |
| `stack` | `back`、`push_back`、`pop_back` | `vector`、`deque`、`list` |
| `queue` | `front`、`back`、`push_back`、`pop_front` | `deque`、`list`（**不能用 `vector`**） |

默认 `deque` 的理由：`deque` 两端 `O(1)` 且不整体搬移；对 `queue` 来说 `vector` 根本不可用，`deque` 是唯一无额外每元素开销的选择。

### 9.5 适配器的实现

```cpp
template <class T, class Container = std::deque<T>>
class stack {
public:
    void push(const T& x) { c.push_back(x); }
    void pop() { c.pop_back(); }
    T& top() { return c.back(); }
    bool empty() const { return c.empty(); }
    std::size_t size() const { return c.size(); }
private:
    Container c;
};
```

**适配器 = 成员 + 转发**，没有新存储、没有新算法。

### 9.6 使用判据

- 需要表达访问纪律（括号匹配、DFS、BFS、任务队列）→ 适配器；
- 需要遍历/随机访问/排序 → 容器。

```cpp
bool balanced(const std::string& s) {
    std::stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') st.push(c);
        else if (c == ')' || c == ']' || c == '}') {
            if (st.empty()) return false;
            char open = st.top(); st.pop();
            if ((c == ')' && open != '(') ||
                (c == ']' && open != '[') ||
                (c == '}' && open != '{')) return false;
        }
    }
    return st.empty();
}
```

---

## 10. priority_queue 与比较器

### 10.1 签名

```cpp
template <class T,
          class Container = std::vector<T>,
          class Compare = std::less<typename Container::value_type>>
class priority_queue;
```

底层容器必须**随机访问**（`vector`/`deque`，`list` 不行）。成员：`push`、`emplace`、`pop`、`top`、`size`、`empty`。

### 10.2 默认最大堆

```cpp
std::priority_queue<int> pq;
pq.push(10); pq.push(20); pq.push(5);
while (!pq.empty()) { std::cout << pq.top() << ' '; pq.pop(); }
// 20 10 5
```

**默认 `less` → 大顶堆；`greater` → 小顶堆。**

```cpp
std::priority_queue<int, std::vector<int>, std::greater<int>> pq;
// 输出 5 10 20
```

### 10.3 `pair` 自带顺序

`pair` 的 `operator<` 先比 `first` 再比 `second`，所以 `priority_queue<pair<int,string>>` 按 `first` 大顶堆。

### 10.4 三种提供比较的方式

**① 重载 `operator<`**（类型有天然顺序时）：

```cpp
struct Task {
    int priority;
    std::string desc;
    Task(int p, const std::string& d) : priority(p), desc(d) {}
    bool operator<(const Task& rhs) const { return priority < rhs.priority; }
};
std::priority_queue<Task> pq;
```

**② 函数对象**（多种规则、要求性能）：

```cpp
struct CompareTask {
    bool operator()(const Task& a, const Task& b) const {
        return a.priority < b.priority;
    }
};
std::priority_queue<Task, std::vector<Task>, CompareTask> pq;
```

**③ lambda / 函数指针 / `std::function`**：

```cpp
auto cmp = [](const Task& a, const Task& b) { return a.priority < b.priority; };
std::priority_queue<Task, std::vector<Task>, decltype(cmp)> pq(cmp);

bool cmp_f(const Task& a, const Task& b) { return a.priority < b.priority; }
std::priority_queue<Task, std::vector<Task>,
                    std::function<bool(const Task&, const Task&)>> pq2(cmp_f);
```

模板参数要的是**类型**，lambda 的类型是匿名的，所以用 `decltype` 并把对象传给构造函数。

| 方式 | 适用 | 代价 |
| --- | --- | --- |
| `operator<` | 唯一天然顺序 | 只能一种顺序 |
| 函数对象 | 多种规则、性能敏感 | 要写类，零开销 |
| lambda/`std::function` | 一次性 | `std::function` 间接调用 |

### 10.5 契约与限制

- 比较器必须**严格弱序**：用 `<`，不用 `<=`（`comp(a, a)` 必须为 `false`）。
- `top()` 返回 **const 引用**，不能直接改（会破坏堆序）；要改优先级只能弹出→改→重插。
- 不保证同优先级元素顺序；不保证内部有序。
- 从区间构造是**建堆** `O(n)`，不是逐个插入 `O(n log n)`。
- `push`/`pop` 是 `O(log n)`，`top` 是 `O(1)`。

典型用途：Dijkstra、Top-K、合并 K 个有序链表、任务调度、数据流中位数。

---

## 11. `set` 与 `map` 基础

### 11.1 关联容器的本质

按**键的顺序**组织（平衡树），所以查找/插入/删除 `O(log n)`、遍历升序。

| 容器 | 内容 | 允许重复 |
| --- | --- | --- |
| `set` | 键（值即键） | 否 |
| `multiset` | 键 | 是 |
| `map` | `key → value` | 否 |
| `multimap` | 键值对 | 是 |

### 11.2 `set`

```cpp
std::set<int> s{3, 1, 4, 1, 5, 9};        // 1 3 4 5 9
std::multiset<int> ms{3, 1, 4, 1, 5, 9};  // 1 1 3 4 5 9
```

- **元素 const**：改值会破坏排序结构；
- 迭代器双向；
- `insert` 返回 `pair<iterator, bool>`（是否新插入）；`multiset` 的 `insert` 直接返回 `iterator`；
- `erase(key)` 返回删除个数；`erase(iter)` 返回下一个；`erase(b, e)` 返回 `e`。

### 11.3 `map`

元素类型是 `pair<const Key, T>`（键 const、值可改）。

```cpp
std::map<std::string, int> word_count;
std::set<std::string> stop{"The","the","a","A"};
std::string w;
while (std::cin >> w)
    if (stop.find(w) == stop.end()) ++word_count[w];

for (const auto& kvp : word_count)
    std::cout << kvp.first << " " << kvp.second << '\n';
```

**`m[key]` 在键不存在时会插入默认值！**

| 接口 | 键不存在时 |
| --- | --- |
| `m[key]` | 插入默认值，返回引用 |
| `m.at(key)` | 抛 `std::out_of_range` |
| `m.find(key)` | 返回 `end()`，不插入 |

```cpp
std::map<std::string,int> m;
int x = m["nope"];   // 副作用：m 里多了 {"nope", 0}
m.size();            // 1
```

### 11.4 “等价”不等于“相等”

`set`/`map` 用比较器判断键是否相同：

```
a 与 b 等价  ⟺  !comp(a,b) && !comp(b,a)
```

```cpp
struct A {
    int val; char ch;
    A(int v, char c) : val(v), ch(c) {}
    bool operator<(const A& rhs) const { return val < rhs.val; }   // 只比 val
};

std::vector<A> vec { {1,'A'}, {2,'B'}, {1,'C'}, {3,'D'}, {2,'E'} };
std::set<A>    s3(vec.begin(), vec.end());    // size 3：1-A 2-B 3-D
std::multiset<A> s4(vec.begin(), vec.end());  // size 5：全部保留
```

`{1,'A'}` 与 `{1,'C'}` 在比较器下等价 → `set` 只留第一个。若“相等”比 `<` 能表达的更细，必须把细节写进比较器。

### 11.5 与无序容器对比

|  | `set`/`map` | `unordered_set`/`unordered_map` |
| --- | --- | --- |
| 底层 | 平衡树 | 哈希表 |
| 查找 | `O(log n)` | 平均 `O(1)`，最坏 `O(n)` |
| 遍历 | 升序 | 无序 |
| `<` 比较 | 支持 | 不支持，只有 `==` |
| 要求 | `operator<` 或比较器 | 可哈希 + 相等比较 |

判据：要顺序/区间查询/稳定最坏情况 → `set`/`map`；纯查找 → `unordered_*`。

### 11.6 复杂度

| 操作 | 复杂度 |
| --- | --- |
| `insert`/`emplace`/`find`/`erase(key)` | `O(log n)` |
| `erase(iter)` | 均摊 `O(1)` |
| 遍历 | `O(n)`，升序 |
| `lower_bound`/`upper_bound` | `O(log n)` |

`lower_bound(k)`：第一个**不小于** `k` 的元素；`upper_bound(k)`：第一个**大于** `k` 的元素。

---

## 12. 考场速查

### 12.1 主题 × 考法 × 陷阱

| 主题 | 常见考法 | 陷阱 |
| --- | --- | --- |
| 模板概念 | 判断哪些代码会被生成 | 以为模板本身是函数/类 |
| 函数模板推导 | 判断调用能否编译、结果类型 | 混用 int/double；显式指定会转换 |
| 类模板 | 类外定义写法 | 漏 `template<...>` 或 `<T>` |
| 模板定义位置 | 判断链接错误 | 定义放 .cpp → undefined reference |
| 容器选择 | 按访问模式选容器 | list 的“插入快”需要已有迭代器 |
| 迭代器 | 判断能力、区间性质 | end() 不可解引用；forward_list 无 -- |
| 容器构造 | 拷贝 vs 区间构造 | 拷贝要求类型完全一致 |
| 增删接口 | 判断哪些容器支持 | forward_list 无 push_back；queue 不能用 vector |
| insert 语义 | 判断插入位置与返回值 | 插在 iter **之前** |
| 迭代器失效 | 判断是否 UB、输出预测 | erase 后自增；vector 扩容全失效 |
| 边遍历边删 | 改写成正确形式 | 忘用 erase 返回值 |
| 适配器 | 判断 pop 语义 | pop 不返回元素；top 为空 UB |
| priority_queue | 判断弹出顺序 | 默认是**大顶堆**；comparator 用 `<=` 破坏堆 |
| set/map | 判断 size、插入结果 | `[]` 会插入；等价≠相等 |

### 12.2 必背骨架

**① 函数模板**

```cpp
template <typename T>
T my_max(const T& a, const T& b) { return (a < b) ? b : a; }
```

**② 类模板 + 类外定义**

```cpp
template <typename T>
class Stack {
public:
    void push(const T& x);
private:
    std::vector<T> c;
};

template <typename T>
void Stack<T>::push(const T& x) { c.push_back(x); }
```

**③ 泛型遍历**

```cpp
template <class Iter>
void print_range(Iter first, Iter last) {
    for (auto it = first; it != last; ++it) std::cout << *it << ' ';
}
```

**④ 安全删除**

```cpp
for (auto it = v.begin(); it != v.end();) {
    if (pred(*it)) it = v.erase(it);
    else ++it;
}
```

**⑤ 小顶堆**

```cpp
std::priority_queue<int, std::vector<int>, std::greater<int>> pq;
```

**⑥ 自定义比较器**

```cpp
struct Cmp { bool operator()(const T& a, const T& b) const { return a < b; } };
std::priority_queue<T, std::vector<T>, Cmp> pq;
```

### 12.3 高频错误清单

| # | 错误 | 后果 |
| --- | --- | --- |
| E1 | 模板定义放 .cpp | 链接错误 `undefined reference` |
| E2 | 类外定义漏 `template<...>` 或 `<T>` | 编译错误 |
| E3 | `add(2, 3.3)` 等混用类型 | 推导冲突，编译错误 |
| E4 | 以为 `add<int>(2.2,3.3)` 会得 5.5 | 实参被转换，得 5 |
| E5 | 用 `vector<Animal>` 装派生对象 | 切片（多态失效） |
| E6 | 对 `list` 用 `it + n` 或 `std::sort` | 编译错误 |
| E7 | 解引用 `end()` | 未定义行为 |
| E8 | 拿 `vector` 当 `queue` 底层 | 编译错误（无 `pop_front`） |
| E9 | `pop()` 后想拿元素 | `pop` 返回 `void` |
| E10 | 空容器 `front/back/top` | 未定义行为 |
| E11 | 遍历中 `erase(it)` 再 `++it` | 迭代器失效 UB |
| E12 | 存 `vector` 的 `end()` 跨插入复用 | 重新分配后失效 |
| E13 | 以为 `priority_queue` 是小顶堆 | 实际默认大顶堆 |
| E14 | 比较器写 `<=` | 破坏严格弱序，UB |
| E15 | 用 `map[]` 只查不增 | 悄悄插入默认值 |
| E16 | `resize` 想插在中间 | resize 只作用于尾部 |

### 12.4 一句话总纲

**模板把“类型”做成编译期参数，一份逻辑生成多份类型专用代码；容器把“存数据”标准化成统一的迭代器接口，而正确使用容器的关键只有三件事——选对访问结构、别在失效后继续用迭代器、记住每个适配器和 map 的特殊语义。**