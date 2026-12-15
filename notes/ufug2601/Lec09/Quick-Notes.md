---
layout: default
title: Lec09 Quick Notes
parent: Lec09
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

# UFUG2601 Lec09 — Recursion｜Quick Review

## UFUG2601 Lec09 — Recursion

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：递归的形状 → 调用栈 → 何时用 → 四步法（回文）→ 回溯（全排列）→ 互递归（表达式）→ 效率（记忆化 / 尾递归）→ 分治（汉诺塔 / 归并）→ 作用域与 `static` → N 皇后。
**保留**：知识骨架 / 关键机制 / 代表代码 / 易混点。
> 

---

## 1. 一页地图

```
递归（用更小规模的同题拼出答案）
├── 必要条件：base case + 每次调用必须缩小
├── 机器模型：每次调用一帧 → 深度受限 → 爆栈不是异常
├── 何时用：子问题只有一个 → 循环；多个/不固定 → 递归
├── 怎么想：四步法（缩小候选 → 拼接 → 最简输入 → 实现）
│   └── 代价：传参拷贝、每层造子串 → O(n²) vs O(n)
├── 回溯：DFS + 撤销（选 / 递归 / 撤销）
│   ├── 全排列：swap 交换，成对撤销
│   └── N 皇后：按列递归，只查左侧
├── 互递归：A→B→A，用调用结构编码优先级（表达式求值）
├── 效率
│   ├── 重叠子问题 → 记忆化：O(φⁿ) → O(n)
│   ├── 自顶向下 vs 自底向上
│   └── 尾递归：调用是最后一步 → 可复用栈帧（非标准保证）
├── 分治：拆 → 解 → 合并（合并才是难点）
│   ├── 汉诺塔：2ⁿ−1 步
│   └── 归并排序：O(n log n)，合并用双指针
├── 作用域：作用域 ≠ 生命周期
│   └── static 局部：块内可见，程序级存活，只初始化一次
└── N 皇后：回溯综合（剪枝把 nⁿ 砍到几千节点）
```

---

## 2. 递归的三段式

**递归 = 用规模更小、形状相同的子问题的解，拼出原问题的解。**

```cpp
int factorial(int n) {
    if (n <= 1) return 1;          // base case
    return n * factorial(n - 1);   // 假设小一号已解好，我只要乘 n
}
```

两条必要条件：**base case 覆盖全部最小输入**（含 0、空、负数）+ **每次调用真的缩小且朝 base case 走**。缺前者或后者，结局都是无限递归 → 爆栈。

> **Mental Model**：函数体里唯一“新”的东西是“怎么拼”，其余都是“信任小一号已经算好”。
> 

---

## 3. 调用栈：递归在机器上是什么

**每次调用压一帧**：参数、局部变量、返回地址。递归没有特殊待遇。

四条推论：① 每层参数是独立变量，被调函数改不动调用者那份；② 深度 = 同时活着的帧数，栈有限（1MB 量级）；③ 返回 = 弹帧，回到调用点的下一句；④ 局部变量随返回消亡，想累计状态只能靠参数、返回值或函数外变量。

- **深递归会崩、循环不会**，原因全在①③。
- **爆栈不是异常**：进程被系统杀掉，`try/catch` 拦不住，必须在设计阶段判断。
- **输出预测题的关键**：打印在递归调用**之前** = “下去”的顺序；在**之后** = “回来”的顺序。

```
Rule —— 调试印日志用全局 depth 是脚手架，不可重入；
正式代码要函数私有状态，用 static 局部变量。
```

---

## 4. 递归 vs 循环

**递归不慢，慢的是重复计算和数据拷贝。**

判断口径：**“小一号的子问题有几个？”**

- 一个（阶乘、求和）→ 循环更好：`O(1)` 空间、不爆栈、更快。
- 多个/不固定（排列、树、表达式、棋盘、分治）→ 递归才省事，用循环得自己维护显式栈。

Fibonacci 是“递归写法陷阱”的标准案例：`Fib(n)=Fib(n-1)+Fib(n-2)` 三行，但 `Fib(3)` 被重复算、`Fib(2)` 三遍，调用数约 `1.618ⁿ`，`Fib(40)` 几亿次。**根源是重叠子问题，不是“递归”**。

```cpp
int Fib(int n) {                       // 迭代版：O(n) 时间 O(1) 空间
    int a = 0, b = 1;
    for (int i = 0; i < n; ++i) { int t = a + b; a = b; b = t; }
    return a;
}
```

---

## 5. 四步法 + 回文三版

**四步**：① 列缩小输入的所有候选；② 挑一个，把子解拼成原解（**别管子解怎么来**）；③ 定最简单输入的直接答案（空串、单字符）；④ 写代码。

回文 = 首尾相等 + 去掉首尾后仍是回文。

```cpp
// v1：按值传 string + substr → 每层 O(n) 拷贝，总 O(n²)
bool is_pal(std::string s) {
    if (s.size() <= 1) return true;
    if (s.front() != s.back()) return false;
    return is_pal(s.substr(1, s.size() - 2));
}

// v2：const& + 下标区间 → 每层 O(1)，总 O(n)
bool is_sub(const std::string& s, std::size_t b, std::size_t e) {
    if (e - b <= 1) return true;
    if (s[b] != s[e - 1]) return false;
    return is_sub(s, b + 1, e - 1);
}

// v3：string_view → substr 是 O(1) 视图
bool is_pal_v3(std::string_view s) {
    if (s.size() <= 1) return true;
    if (s.front() != s.back()) return false;
    return is_pal_v3(s.substr(1, s.size() - 2));
}
```

**`string_view` 契约**：非拥有（不能比原串活得久）、不保证 `'\0'` 结尾、只读、按值传很便宜。

> **Important**：递归成本 ≈ (深度) × (每层工作量)。每层最贵的通常是**按值拷贝**与**每层新建子串/子数组**。
> 

---

## 6. 回溯：全排列

```cpp
void permute(std::vector<int>& v, int idx) {
    if (idx == (int)v.size()) { for (int x : v) std::cout << x << ' '; std::cout << '\n'; return; }
    for (int j = idx; j < (int)v.size(); ++j) {
        std::swap(v[idx], v[j]);    // 选
        permute(v, idx + 1);        // 递归
        std::swap(v[idx], v[j]);    // 撤销（必须成对）
    }
}
```

**骨架永远是：选（改状态）→ 递归 → 撤销（恢复状态）。** 撤销保证兄弟分支互不影响；状态可逆是回溯能工作的前提。**忘撤销不会报错，只会解重复/缺漏。**

代价：`n!` 个叶子 × 每个打印 `O(n)` = `O(n·n!)`。深度 `n`，瓶颈是组合爆炸不是栈。

**回溯 = DFS + 撤销状态**。N 皇后、子集、组合、数独全是这骨架。

---

## 7. 互递归：表达式求值

三层定义 → 三层函数：表达式 = 项 (± 项)*；项 = 因子 (×|÷ 因子)*；因子 = 数 | `(` 表达式 `)`。

“因子里可以是完整表达式”让定义绕回自己 → 三个函数**互相调用**（互递归）。A 调 B、B 调回 A 同样成立，只要调用链整体在缩小问题。

三个机制：

| 机制 | 说明 |
| --- | --- |
| `peek()` | 看下一个字符但**不移动游标**；判断条件不能消费字符 |
| `get()` | 吃掉一个字符并推进 |
| `>>` 对 `int` | 跳过空白、解析多位数 |

```cpp
int expression_value(); int term_value(); int factor_value();   // 互相调用必须先声明

int factor_value() {
    while (std::isspace(std::cin.peek())) std::cin.get();
    if (std::cin.peek() == '(') {
        std::cin.get();                       // eat '('
        int v = expression_value();           // 括号里是完整表达式
        while (std::isspace(std::cin.peek())) std::cin.get();
        std::cin.get();                       // eat ')'
        return v;
    }
    int v = 0; std::cin >> v; return v;
}
```

**每层只吃自己该吃的**：`expression_value` 遇 `*` 交给 `term_value`；`term_value` 遇 `)` 收手把 `)` 留给上层。**优先级靠函数调用结构编码，不是查表。**

> **OJ Warning**：`cin >> v` 失败会进 fail 状态、之后静默返回 0；除零是未定义行为（不抛异常）；`7/2` 得 `3`；不支持一元负号；括号不匹配不校验。
> 

---

## 8. 记忆化与尾递归

**记忆化 = 算过就存，查到就用。** `Fib` 从 `O(1.618ⁿ)` 降到 `O(n)`：

```cpp
std::vector<int> memo(100, -1);
int fib(int n) {
    if (memo[n] != -1) return memo[n];
    int r = (n == 0) ? 0 : (n == 1) ? 1 : fib(n - 1) + fib(n - 2);
    return memo[n] = r;
}
```

注意：**哨兵要挑不可能出现的值**；缓存要随输入范围清空；**它只解决时间，不解决数值溢出**（`Fib(47)` 超 `int`）。

|  | 自顶向下（递归+缓存） | 自底向上（迭代填表） |
| --- | --- | --- |
| 算多少 | 只算需要的子问题 | 全部子问题 |
| 开销 | 有调用开销 | 无 |
| 栈 | `O(深度)` | `O(1)` |

**尾递归**：`return f(n-1, acc+n);` 调用返回后没有剩余工作 → 当前帧可复用 → 递归变循环、栈 `O(1)`。

```cpp
long long sum(int n) { return sum_acc(n, 0); }          // 尾递归
long long sum_acc(int n, long long acc) {
    if (n == 0) return acc;
    return sum_acc(n - 1, acc + n);
}
// 非尾递归：return sum(n-1) + n;  ← 调用后还要加 n，帧必须留着
```

> **Important**：TCO 是**编译器行为，不是语言保证**。`-O2` 起 GCC/Clang 通常做；`-O0`（调试）不做。深度不可控的递归请直接写循环。
> 

---

## 9. 分治：汉诺塔与归并

**通用形状**：`base case → divide → conquer（假设已解好）→ combine`。**难点全在 combine。**

**汉诺塔**：n 个盘从 `from` 搬到 `to` = ① 上 n−1 个搬到 `aux`；② 最大盘搬到 `to`；③ `aux` 上 n−1 个搬到 `to`。第②步合法是因为最大盘不会压住任何东西。步数 `2ⁿ−1`，深度 n。

```cpp
void hanoi(int n, char from, char to, char aux) {
    if (n == 0) return;
    hanoi(n - 1, from, aux, to);   // ① 原地变，其余角色互换
    std::cout << "Move disk " << n << " from " << from << " to " << to << '\n';
    hanoi(n - 1, aux, to, from);   // ③ 原地变，其余角色互换
}
```

**归并排序**：切一半 → 各自排好 → 双指针合并。`O(n log n)`，深度 `O(log n)`。

```cpp
void merge(const std::vector<int>& L, const std::vector<int>& R, std::vector<int>& out) {
    std::size_t i = 0, j = 0, k = 0;
    while (i < L.size() && j < R.size())
        out[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];   // <= 保证稳定
    while (i < L.size())  out[k++] = L[i++];           // 收尾不能省
    while (j < R.size())  out[k++] = R[j++];
}
```

> **OJ Warning**：`int mid = (lo + hi) / 2;` 在大下标时溢出成负数 → 无限递归，写 `lo + (hi - lo) / 2`。
> 

---

## 10. 作用域、`namespace`、`static`

- **作用域 ≠ 生命周期**：作用域 = 名字在哪能写（编译期）；生命周期 = 对象何时存在（运行期）。
- **遮蔽**：内层同名声明遮住外层；`::name` 强制取全局。
- **局部变量**：进块创建、离块销毁；递归每层独立一套（递归能工作的前提）。
- **全局变量**三宗罪：隐式耦合、不可重入、跨文件初始化顺序无保证。判据：删掉它函数还能工作吗？
- **`using ns::name;`** 精确引入，推荐；**`using namespace ns;`** 全倒进来，头文件里绝对禁用。
- **`static` 局部**：作用域仍是块内，寿命到程序结束，**初始化只做一次**。C++11 起初始化线程安全，但后续读写不安全。

```cpp
void count_calls() { static int n = 0; ++n; }   // 跨调用累加的合法写法
```

---

## 11. N 皇后（回溯综合）

**按列递归，每列决定行。** “每列一个皇后”自动满足，只剩不同行与对角线要查。

```cpp
bool is_safe(const Board& b, int row, int col) {
    for (int c = 0; c < col; ++c) if (b[row][c]) return false;               // 同行（只看左）
    for (int i = row - 1, j = col - 1; i >= 0 && j >= 0; --i, --j)           // 左上
        if (b[i][j]) return false;
    for (int i = row + 1, j = col - 1; i < (int)b.size() && j >= 0; ++i, --j) // 左下
        if (b[i][j]) return false;
    return true;
}

void solve(Board& b, int col) {
    if (col == (int)b.size()) { print(b); return; }
    for (int r = 0; r < (int)b.size(); ++r)
        if (is_safe(b, r, col)) {
            b[r][col] = 1; solve(b, col + 1); b[r][col] = 0;   // 选/递归/撤销
        }
}
```

**只查左边**：右边还没放，**已构造部分内部合法 ⟹ 整体合法**。对角线判据：`row−col` 定主对角线、`row+col` 定副对角线 → 用两个表可把检查降到 `O(1)`。

**找一个就停**：返回 `bool`，`if (solve_first(...)) return true;` 一路冒泡，比全局标志位干净。

规模：4×4 两解、6×6 四解、8×8 九十二解；裸搜 `nⁿ`，剪枝后几千节点。

---

## 12. 高频易错速查

| 错误 | 后果 |
| --- | --- |
| 漏 `return` / 某路径无返回值 | UB，`-Wreturn-type` 警告 |
| base case 只覆盖一个点 | 0 或负数输入无限递归 |
| 参数没缩小 / 缩小方向反了 | 栈溢出，进程被杀 |
| 以为爆栈能被 `catch` | 拦不住，只能设计阶段避免 |
| `int` 算阶乘 | `13!` 回绕成 `1932053504` |
| 按值传 `string` / 每层 `substr` | `O(n²)` |
| `string_view` 指向已销毁对象 | 悬垂，UB |
| 回溯忘撤销 | 解重复/缺漏，不报错 |
| N 皇后只查一侧对角线 | 漏判，解变多 |
| 归并漏收尾 `while` | 丢元素 |
| `(lo+hi)/2` | 溢出 → 无限递归 |
| 递归里用全局变量记状态 | 不可重入 |
| `using namespace` 进头文件 | 名字污染 |

**一句话总纲**：递归是用“信任小一号问题已解好”来组织代码；成本在栈帧与重复计算；判断好坏只看两件事——**能不能终止**，**每层的拷贝/重复代价是否可接受**。

---