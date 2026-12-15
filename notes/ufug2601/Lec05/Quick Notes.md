---
layout: default
title: Lec05 Quick Notes
parent: Lec05
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

## UFUG2601 Lec05 — Pointer & Reference

### Quick Review / Master Note

> **定位**：5–10 分钟快速恢复整节 Lecture；不替代 Detailed。
**主线**：**地址（间接访问）→ 生命周期（栈/堆）→ 权限与所有权（const / 智能指针）**。
**保留**：知识骨架、关键机制、代表代码、易混点、考试/OJ 高频点。
> 

---

## 1. 一页地图

```
Lec05
├── 地址
│   ├── 指针 = 地址 + 类型
│   ├── 引用 = 别名
│   ├── 多级指针
│   └── 数组退化 + 指针算术
├── 生命周期
│   ├── 栈（自动） vs 堆（手动）
│   ├── new/delete、new[]/delete[]
│   └── 悬空 / 泄漏 / double free
└── 权限与所有权
    ├── const 四象限
    ├── 函数指针（代码也是值）
    └── unique / shared / weak
```

---

## 2. 指针与传参

指针是“门牌号 + 读取规则”：`char*` 读 1 字节、`int*` 读 4 字节，地址相同、结果不同。解引用就是顺着地址回去操作；取地址用 `&`。

> **Mental Model**：值传递 = 复印件；引用 = 原件的第二个名字；指针 = 写着原件地址的纸条。
> 

```
int x = 3;
void doubleV(int a)   { a = a * 2; }      // x 不变
void doubleVR(int& a) { a = a * 2; }      // x 变成 6
void doubleP(int* a)  { *a = *a * 2; }    // x 变成 6
doubleV(x);   // 3
doubleVR(x);  // 6
doubleP(&x);  // 12
```

| 场景 | 建议 |
| --- | --- |
| 小对象、只读 | 值 / const 引用 |
| 大对象、只读 | const 引用 |
| 要改调用方对象 | 引用 |
| 参数可能为空 | 指针 |
| 非空且要改 | 引用 |

---

## 3. 生命周期：栈 vs 堆

- 栈：局部变量、参数，自动释放，约 1 MB；
- 堆：`new` / `delete`，手动管理，空间大；
- 栈对象活到函数结束；堆对象活到 `delete`。

```
Student* f() { Student alice("Alice",12345); return &alice; }  // 悬空
Student* g() { Student* bob = new Student("Bob",12345); return bob; } // OK
```

> **Rule**：永远不要返回指向局部栈对象的指针或引用。
> 

### new/delete 配对

- `new` ↔ `delete`
- `new[]` ↔ `delete[]`
- 交叉混用 = 未定义行为。

三种事故：悬空、重复释放、内存泄漏。

```
int** create_2D_array(int h, int w) {
    int** a = new int*[h];
    for (int i = 0; i < h; ++i) a[i] = new int[w];
    return a;
}
```

释放要循环，漏一层就是泄漏。

---

## 4. 数组退化与指针算术

```
double a[10];
sizeof(a);   // 80
double* p = a;
sizeof(p);   // 8
```

- 数组名多数场景退化为首元素指针；
- 传参后退化，长度丢失，必须额外传 `size`；
- `p + n` 前进 `n * sizeof(*p)` 字节；
- `a + 3` 与 `&a[3]` 同值，`*(a + 3)` 与 `a[3]` 同元素。

> **OJ Warning**：函数内 `sizeof(arr)` 得到的是指针大小；返回局部数组地址 = 悬空。
> 

---

## 5. const 四象限

| 写法 | 改 `*p` | 改 `p` |
| --- | --- | --- |
| `const T* p` | 不能 | 能 |
| `T* const p` | 能 | 不能 |
| `const T* const p` | 不能 | 不能 |
| `T* p` | 能 | 能 |

记忆：`const` 在 `*` 左边管值，在 `*` 右边管指针。

```
const int& r = 42;    // 可以
int& bad = 42;        // 错
```

---

## 6. 函数指针

```
bool (*pf)(const string&, const string&);
pf = length_compare;
bool b = pf("hello", "goodbye");
bool b2 = (*pf)("hello", "goodbye");   // 等价
```

- 声明括号不能少；
- 比较器用于 `std::sort`；
- 比较器必须满足严格弱序；
- 现代 C++ 优先 `std::sort` + lambda。

---

## 7. 智能指针

| 类型 | 所有权 | 关键点 |
| --- | --- | --- |
| `unique_ptr` | 独占 | 只能 move，不能 copy |
| `shared_ptr` | 共享 | 引用计数，归零释放 |
| `weak_ptr` | 观察 | 不增计数，`lock()` 升级 |

```
auto p1 = make_unique<Rectangle>(10, 5);
auto p4 = move(p1);        // p1 失效

auto s1 = make_shared<Rectangle>(10, 5);
auto s2 = s1;              // use_count = 2
```

> **OJ Warning**：`shared_ptr` 不能从同一个裸指针构造两次（double free）；`weak_ptr` 用 `lock()` 判断对象是否还在。
> 

---

## 8. 链表模式

- 遍历到 `nullptr` 停；
- 改链前保存前驱/后继；
- 析构负责释放所有节点；
- 哨兵节点简化空链表/头插/头删。

```
~SinglyLinkedList() {
    while (head != nullptr) {
        Node* temp = head;
        head = head->next;
        delete temp;
    }
}
```

---

## 9. 高频易错速查

| 问题 | 正确理解 |
| --- | --- |
| `int* a, b` | `b` 不是指针 |
| 值传递改实参 | 改的是副本 |
| 引用未初始化/改绑 | 不允许 |
| `new[]` 配 `delete` | UB |
| 返回局部地址 | 悬空 |
| 数组传参 `sizeof` | 指针大小 |
| `const` 位置 | 左值右指针 |
| `unique_ptr` 拷贝 | 不允许，只能 move |
| `shared_ptr` 双来源 | double free |
| `weak_ptr` | 不增计数，`lock()` |
| 函数指针声明 | 括号不能少 |