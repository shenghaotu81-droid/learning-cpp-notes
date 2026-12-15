---
layout: default
title: Lec05 Detailed Notes
parent: Lec05
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

## UFUG2601 Lec05 — Pointer & Reference

### Detailed Notes / Learning Record

> **用途**：Quick Review 不够时，用这一版恢复“为什么”；和 Quick 的分工是“解释机制 vs 速查骨架”。
> 
> 
> **主线**：**地址（间接访问）→ 生命周期（栈/堆）→ 权限与所有权（const / 智能指针）**。
> 
> **标记**：`[Course Core]` 本讲正式内容｜`[Preview]` 后续课才学｜`[Supplement]` 为理解补充。
> 

---

## 1. 指针为什么能“隔空”改数据？

### 1.1 变量在内存里长什么样

内存是按字节编址的，每个字节有唯一地址。`int count = 1;` 在机器层面不是“一个叫 count 的东西”，而是**从某个地址开始连续 4 个字节**，内容是 `1,0,0,0`——这是 x86 的小端序：低位字节放在低地址。把这段字节按 `int` 解释得到 1，按 `char` 解释得到第一个字节，按 `float` 解释又会得到另一个数。

所以“变量”可以拆成两件事：**一段内存**，以及**用什么类型去解释它**。同一段字节换个类型解释，值就变了；强转一个指针，改变的是“解释规则”，不是地址本身。

### 1.2 指针 = 地址 + 类型

指针变量里存的是一个内存地址，地址本身也是值。x86_64 上地址是 64 位，所以 64 位程序里指针变量占 8 字节。`int* countPtr` 的类型是 `int*`，意思是“指向一个 int 的指针”。

```
int count = 1;
int* countPtr = &count; // 声明 int*；& 取 count 的地址
*countPtr = 5; // * 解引用：操作 countPtr 指向的位置
```

同一个 `*` 在不同位置含义不同：声明里表示“是指针”，表达式前缀表示“解引用”，乘法另算。`&` 是一元取地址运算符。解引用的过程是：先读指针里存的地址，再对那个地址所在位置做操作。具体过程是：`*countPtr = 5` 之后，count 那段字节从 `1,0,0,0` 变成 `5,0,0,0`。

> **Mental Model**：把地址想成**门牌号**，把类型想成**进门后按什么规则读房间里的东西**。门牌号相同，用 `char` 的规则读 1 字节、用 `int` 的规则读 4 字节，结果当然不同。
> 

> **Important**：
> 
> - `int* ptr` 与 `int *ptr` 对编译器完全等价；`int*` 更容易理解成“类型是 int 指针”。
> - 一行声明多个指针时要小心：`int* ptr1, ptr2;` 里 `ptr2` 的类型是 `int`，不是 `int*`；都声明成指针要写 `int *ptr1, *ptr2;`。
> - 通过指针访问成员：`(*p).m` 与 `p-&gt;m` 等价；`*` 优先级低于 `.`，括号不能省。
> - 指针类型必须与对象类型匹配，指针存的是地址、不是普通整数。

### 1.3 多级指针与空指针

指针可以复合：`int*`、`int**`、`int***` 都合法，每多一级就多一次“指向”。`int** q = &p; **q = 5;` 先顺着 q 找到 p，再顺着 p 找到 count。多级指针常见于动态二维数组，以及“需要修改指针本身”的函数参数。

空指针表示“不指向任何对象”。优先用 `nullptr`（C++11 关键字，类型 `std::nullptr_t`，有强类型）；`NULL` 本质是整数 0，在重载/比较里容易出歧义。未初始化的指针不是空指针，它指向未知位置，解引用是未定义行为。

```
int x = 3;
int* p = &x;
int** q = &p;
**q = 5; // 两次解引用，改到 x

int* safe = nullptr; // 显式空指针
if (safe == nullptr) { /* 空 */ }
```

> **OJ Warning**：
> 
> - `double* dp = &amp;i;` 非法：指针类型与对象类型必须匹配。
> - `int* ip = i;` 非法：指针存地址，不能用普通整数赋值。
> - 未初始化/已释放的指针解引用：可能静默改坏数据，也可能直接 segfault。

---

## 2. 为什么值传递改不了实参，而引用和指针可以？

### 2.1 三种传递的本质

函数拿到的东西不同，结果就不同：

- **值传递**：形参是实参的副本，函数里改的是副本。
- **引用传递**：形参是实参的别名，改形参就是改实参。
- **指针传递**：形参是“地址的副本”；改指针本身不影响调用方，但通过解引用能改到地址指向的对象。

```
void doubleV(int a)   { a = a * 2; }      // x 不变
void doubleVR(int& a) { a = a * 2; }      // x 变成 6
void doubleP(int* a)  { *a = *a * 2; }    // x 变成 6

int x = 3;
doubleV(x);    // x 仍是 3
doubleVR(x);   // x = 6
doubleP(&x);   // x = 12
```

> **Mental Model**：
> 
> - 值传递：复印了一份文件，改复印件不影响原件。
> - 引用：给原件起了第二个名字。
> - 指针：把原件地址写在纸条上递过去，对方按地址找到原件。

### 2.2 引用的规则

引用是已存在对象的别名，规则比指针更“硬”：

1. 必须在声明时立即初始化，不能先声明后绑定；
2. 类型必须与绑定对象精确匹配（`const` 引用是唯一例外）；
3. 一旦绑定，终身不能改绑到别的对象；
4. 没有“空引用”，所以引用参数通常不需要判空。

`int*& r = p;` 是“对指针的引用”，可以通过 r 改 p 的指向；`int&*`（指向引用的指针）非法，因为引用不是对象，没有地址可指。例如：`r = &i;` 让 p 指向 i，`*r = 0;` 把 i 改成 0。

> **Vocabulary**：pass-by-value / pass-by-reference / pass-by-pointer；reference 是 alias（别名），dereference 是“解引用”。
> 

> **Rule**：引用做参数时，调用处看不出“会被修改”。接口设计上要么用命名提示，要么用 `const` 明确“只读”。
> 

### 2.3 怎么选

| 场景 | 建议 |
| --- | --- |
| 小对象、只读 | 值传递或 const 引用 |
| 大对象、只读 | const 引用（避免拷贝） |
| 需要修改调用方对象 | 引用 |
| 参数可能“没有” | 指针（可传 nullptr） |
| 需要表达“不允许为空且要修改” | 引用 |

---

## 3. 指针指向的东西能活多久？

### 3.1 栈与堆

栈存局部变量、函数参数，自动创建/销毁，空间通常很小（约 1 MB 量级）；递归过深或定义大数组会 stack overflow。堆由程序员手动管理，`new` 分配、`delete` 释放，空间大得多。

**生命周期**是这条主线的核心：栈对象活到函数结束；堆对象活到 `delete`（或程序结束）。指针变量本身可能在栈上，但它指向的堆对象可以活得比函数更久——这是“返回指针”能成立的前提。对比很典型：

```
Student* f() { Student alice("Alice",12345); return &alice; }  // 悬空！
Student* g() { Student* bob = new Student("Bob",12345); return bob; } // OK
```

`f()` 返回的是局部栈对象地址，函数返回后对象已销毁；`g()` 返回堆对象地址，对象仍然有效。**永远不要返回指向局部栈对象的指针或引用。**

### 3.2 new / delete 的配对

`new` 申请堆内存并返回地址；`new[]` 申请数组，元素类型必须有默认构造函数。释放规则严格配对：

- `new` ↔ `delete`
- `new[]` ↔ `delete[]`

交叉混用（`new[]` 配 `delete`，或 `new` 配 `delete[]`）是未定义行为，不是“可能有点问题”，而是标准不保证会发生什么。

```
MyClass* arr = new MyClass[10];
delete arr;              // 灾难：数组用了 delete

MyClass* obj = new MyClass;
delete[] obj;            // 灾难：单个对象用了 delete[]
```

### 3.3 三种典型事故

- **悬空指针**：指向已释放对象，或从未初始化。再用它 = 未定义行为。
- **重复释放**：delete 两次是 UB；delete 后建议把指针置 `nullptr`（`delete nullptr` 安全）。
- **内存泄漏**：忘记 delete；长时间运行或循环分配会耗尽内存，抛 `std::bad_alloc`。

> **Mental Model**：把堆对象想成**手动管理的储物柜**：`new` 是租柜子，`delete` 是退租；指针只是写着柜号的纸条。纸条丢了（指针被覆盖）不等于柜子退了；退租后纸条还在用，就是悬空。每个 `new` 都要有对应的 `delete`；工程上用 RAII/智能指针来保证。
> 

### 3.4 动态二维数组

```
int** create_2D_array(int height, int width) {
    int** array = new int*[height];
    for (int i = 0; i < height; ++i) {
        array[i] = new int[width];
    }
    return array;
}
```

这是“数组的数组”：第一级指针指向“行指针数组”，每个元素再指向一行 int 数组。释放也要配套循环，漏一层就是泄漏。`[Supplement]` 标准静态二维数组（`int a[3][4]`）在内存中连续，而动态 `int**` 一般是多段分散内存，别混着理解。

> **OJ Warning**：
> 
- 动态二维数组 `int**` 释放必须循环，漏一层就是泄漏。\n- 返回局部数组地址、返回局部对象地址，都是悬空。\n- `stu1` 存的是**地址**；`stu1` 本身在**栈**；对象在**堆**。

---

## 4. 数组名为什么能当指针用，又为什么总丢长度？

### 4.1 退化与 sizeof

数组名在多数表达式里退化为指向首元素的指针：`a == &a[0]`、`*a == a[0]`、`p[1] == a[1]`。但数组和指针不是同一件事：`sizeof(a)` 是整个数组大小，`sizeof(p)` 只是指针大小。

传数组给函数时，退化成指针、长度信息丢失，所以必须额外传 `size`。`double*` 与 `double[]` 对编译器等价，`char* argv[]` 与 `char** argv` 也等价。

```
double a[10];
sizeof(a);   // 80
double* p = a;
sizeof(p);   // 8

double sum(double* values, int size);   // size 必须一起传
```

### 4.2 指针算术

`p + n` 不是加 n 个字节，而是前进 `n * sizeof(*p)` 字节。所以 `p[1]` 就是 `*(p + 1)`，`a + 3` 与 `&a[3]` 相同。对照表格（`double a[] = {0,1,4,9}`，首地址假设 20300）压缩成两句话就是：**`a + 3` 与 `&a[3]` 是同一个值；`*(a + 3)` 与 `a[3]` 是同一个元素。**

```
double a[] = {0, 1, 4, 9};   // 首地址假设 20300
a + 1;      // 20308（+8 字节）
a + 3;      // 20324
*(a + 3);   // 9
&a[3];      // 20324
```

> **Mental Model**：指针加法是“**按对象走**”，不是按字节走：`double* + 1` 走一个 double 的距离，`char* + 1` 走一个字节。
> 

### 4.3 数组参数与返回

- 通过指针改数组元素可行：`void modify_value(int arr[]) { arr[3] = 5; }` 调用后原数组第 4 个元素变成 5，因为数组退化成了首元素指针。
- 但函数内不知道长度，越界不会自动检查。
- 返回局部数组是错的：`double result[2]` 在函数返回后失效；正确做法是调用者提供结果空间（`void firstlast(..., double result[])`），或动态分配并明确所有权。

> **OJ Warning**：
> 
- 函数内 `sizeof(arr)` 得到的是指针大小，不是数组大小。\n- 返回局部数组地址 = 悬空；题目常给这种代码问“哪里错”。

---

## 5. const 到底在限制谁？

### 5.1 const 对象与 const 引用

`const` 表示初始化后不可修改，编译器会强制执行。`const int bufSize = 512;` 合法；`const int i = get_size();` 合法（运行期初始化一次）；`const int k;` 非法（未初始化的 const）。

指向 const 对象的引用（const reference）可以绑定字面量和临时对象，普通引用不行：

```
const int& r = 42;    // 对
int& bad = 42;        // 错

int i = 42;
const int& r2 = i;    // 对：能读，不能通过 r2 改
r2 = 5;               // 错
```

> **Important**：const 引用不能改，但原对象可以被别的路径改；它只是“通过这个入口只读”。
> 

### 5.2 指针的 const 四象限

关键看 `const` 在 `*` 的哪一边：

| 写法 | 能不能改值（`*p`） | 能不能改指向（`p = ...`） |
| --- | --- | --- |
| `const T* p` | 不能 | 能 |
| `T* const p` | 能 | 不能 |
| `const T* const p` | 不能 | 不能 |
| `T* p` | 能 | 能 |

记忆法：`const` 在 `*` 左边管“值”，在 `*` 右边管“指针”；复杂声明从右往左读。

```
const double pi = 3.14;
const double* cptr = &pi;      // 指向 const，*cptr 不能改
cptr = &dval;                  // 对：指针本身可改

int* const curErr = &errNumb;  // const 指针，不能改指向
*curErr = 42;                  // 对：值可改

const double* const pip = &pi; // 两者都 const
```

> **Mental Model**：`const` 管的是**权限**，不是“对象一定在只读区”。同一个对象，可以通过不同入口拥有不同的读写权限。`void foo(int* ptr) { ptr = 0; }` 就是典型手误：想写 `*ptr = 0`，结果是改了指针副本；把参数声明成 `int* const ptr` 可以让编译器帮你抓。
> 

### 5.3 const 成员函数

`printList() const` 表示这个成员函数不修改对象状态；const 对象只能调用 const 成员函数。这是链表练习里会用到的写法，也是接口设计的基本功。

---

## 6. 函数为什么也能被“指向”？

### 6.1 声明、赋值、调用

函数指针是“指向函数的指针”，类型由返回值 + 参数列表决定（名字不算）。`bool (*pf)(const string&, const string&);` 是声明；`pf = f;` 与 `pf = &f;` 等价；`pf(...)` 与 `(*pf)(...)` 等价。

```
bool length_compare(const string&, const string&);
bool (*pf)(const string&, const string&);
pf = length_compare;
bool b1 = pf("hello", "goodbye");
bool b2 = (*pf)("hello", "goodbye");   // 等价
```

### 6.2 为什么需要它

排序/查找时，算法逻辑固定、比较规则可变。把比较函数作为参数传进去，同一套排序就能按 id、按 name 复用：

```
bool cmp_id(const Student& a, const Student& b)   { return a.id < b.id; }
bool cmp_name(const Student& a, const Student& b) { return a.name < b.name; }

bubble_sort(s, cmp_id);
std::sort(s.begin(), s.end(), cmp_name);
std::sort(s.begin(), s.end(), [](const Student& a, const Student& b){ return a.id > b.id; });
```

C 风格的 `qsort` 用 `void*` + 函数指针 + 手写强转，类型不安全；现代 C++ 优先 `std::sort`（可传函数指针、lambda 或重载 `operator<`）。

> **Vocabulary**：callback（回调）、comparator（比较器）、lambda（匿名函数）。
> 

> **OJ Warning**：
> 
- 声明里 `(*pf)` 的括号不能少，否则变成“返回指针的函数”。\n- 比较器要满足严格弱序，否则 `std::sort` 行为未定义。\n- `qsort` 的比较函数返回负数/0/正数，别写成 bool。

---

## 7. 智能指针如何把“谁负责 delete”变成类型问题？

### 7.1 从裸指针到 RAII

裸指针管理内存的三种事故——泄漏、double free、悬空——根源都是“所有权靠人脑记”。智能指针是**栈上的包装对象**，行为像指针，出作用域时自动释放管理的对象。`[Supplement]` 这就是 RAII：把资源生命周期绑定到栈对象生命周期上。

```
void foo() {
    int* ptr = new int[10000000];
    return;               // 泄漏
}

void bar() {
    std::unique_ptr<int> ptr(new int[10000000]);
    return;               // 自动释放
}
```

### 7.2 unique_ptr

独占所有权；`make_unique` 推荐；只能 move 不能 copy；move 之后原指针失效。

```
auto p1 = make_unique<Rectangle>(10, 5);
auto p4 = move(p1);            // 转移所有权
cout << p4->get_area();        // 50
cout << p1->get_area();        // 段错误：p1 已被移走
```

### 7.3 shared_ptr

共享所有权，内部引用计数；`use_count()` 可查；计数归零才释放。使用限制：只能管理 `new` 出来、能用 `delete` 释放的对象；一个对象只能有一个“管理者来源”；不要再用裸指针参与所有权。

```
auto s1 = make_shared<Rectangle>(10, 5);
cout << s1.use_count();        // 1
{
    auto s2 = s1;
    cout << s1.use_count();    // 2
}
cout << s1.use_count();        // 1

Rectangle* rect = new Rectangle(10, 5);
shared_ptr<Rectangle> bad1(rect);
shared_ptr<Rectangle> bad2(rect);   // 错：两个控制块 → double free
```

### 7.4 weak_ptr

不参与引用计数，只观察；`lock()` 尝试升级为 `shared_ptr`：对象还活着返回有效指针，否则返回空。典型用途：缓存（不想“持有”对象）、打破循环引用（Team ↔ Member）。

```
void observe(weak_ptr<Rectangle> ptr) {
    if (auto tmp = ptr.lock()) {
        cout << tmp->get_area() << '\n';
    } else {
        cout << "Fail\n";
    }
}
```

### 7.5 朴素实现（理解 shared_ptr 内部）

`Counter` 保存 `raw_ptr` 与计数；`SharedPtr` 持有 `raw_ptr + Counter`。析构：计数减到 0 才 delete 两者；拷贝构造/赋值：共享 counter 并 `add_ref()`；赋值要先处理自赋值、释放旧资源、再接管新资源。这部分不要求背，理解“控制块 + 引用计数”就够了。

> **Mental Model**：智能指针不是“更聪明的指针”，而是**把所有权写进类型**：`unique_ptr` 独占、`shared_ptr` 共享、`weak_ptr` 只观察。选择类型就是选择所有权语义。
> 

> **OJ Warning**：
> 
- `unique_ptr` 能否拷贝？不能，只能 move。\n- `shared_ptr` 的 `use_count` 随拷贝/离开作用域怎么变。\n- `weak_ptr` 的 `lock()` 返回什么（有效 `shared_ptr` 或空）。

---

## 8. 链表练习把这些串起来了吗？

带哨兵节点的单链表是本讲的综合练习：`Node{data, next}` 用到指针成员与动态分配，析构函数要遍历 `delete` 整条链，`printList() const` 用到 const 成员函数，`deleteValue` 要先找前驱再改 `next`。哨兵节点（dummy head）让空链表、头插、头删不用特判。

```
~SinglyLinkedList() {
    while (head != nullptr) {
        Node* temp = head;
        head = head->next;
        delete temp;
    }
}

void deleteValue(int value) {
    Node* cur = head;
    while (cur->next != nullptr && cur->next->data != value) {
        cur = cur->next;
    }
    if (cur->next == nullptr) return;      // 没找到
    Node* temp = cur->next;
    cur->next = temp->next;
    delete temp;
}
```

这里不需要背完整实现，值得记的是三个模式：**遍历到 nullptr 停**、**改链前先保存前驱/后继**、**析构负责释放所有节点**。进阶练习：去掉哨兵节点对比代码差异；实现双向链表。

---

## 9. 考场速查

| 主题 | 典型考法 | 一句话陷阱 |
| --- | --- | --- |
| 指针基础 | 代码输出/合法性 | `int* a, b` 里 b 不是指针；类型不匹配非法 |
| 三种传参 | 实参变没变 | 值是副本、引用是别名、指针靠解引用 |
| 动态内存 | 找错：泄漏/悬空/double free | `new[]` 配 `delete[]`；返回局部地址悬空 |
| 数组与算术 | 算地址、`sizeof` | 数组传参退化丢 size；`p+1` 按对象大小走 |
| const | 哪些语句合法 | const 在 `*` 左管值、右管指针 |
| 函数指针 | 写类型/判断等价 | 声明括号不能少；`pf(...)` == `(*pf)(...)` |
| 智能指针 | 拷贝/计数/lock | unique 不能拷贝；shared 不能双来源；weak 不增计数 |