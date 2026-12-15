---
layout: default
title: Lec08 Quick Notes
parent: Lec08
grand_parent: UFUG2601 Lecture 笔记
nav_order: 2
---

# Quick Notes

# UFUG2601 Lec08 — String & Stream｜Quick Review

## UFUG2601 Lec08 — String & Stream

### Quick Review / Master Note

> **定位**：5–10 分钟恢复整讲；不替代 Detailed。
**主线**：string 对象 → 文件流 → 流状态 → 流体系 → 格式化 → stringstream → 二进制/随机访问 → 命令行。
**保留**：知识骨架 / 关键契约 / 可抄骨架 / 易错点 / 考前速查。
> 

---

## 1. 一页地图

```
string（P4–P20）
├ 构造：默认 / 拷贝 / const char* / (n, c)
├ 字面量："Hello" 的类型是 const char[6]（5 + '\0'）；"Hello world" 是 const char[12]
├ 读：size/length、substr(pos, len)、[] / at
├ 改：+ / +=（至少一个 std::string）、replace(pos, len, ...)
├ 查：find / rfind / find_first_of / find_last_of → 返回下标或 npos
├ 比：== < ...（ASCII 逐字符，大小写敏感）、compare（返回符号）
├ 传参：const string& 收一切可隐式转换的；const char* 只收指针（string 要 c_str()）
└ string_view：不拥有的切片，传值 16 字节，substr 是 O(1)

文件流（P21–P39）
├ 打开：ifstream / ofstream / fstream；构造或 open()；close()
├ 读：>>（跳空白、留分隔符）/ getline（吃 '\n'、不跳空白）/ get / peek / unget / read
├ 写：<<；ofstream 默认 trunc；追加用 app
├ 模式：in / out / app / ate / trunc / binary（位标志，用 | 拼）
├ 状态：good / eof / fail / bad；operator bool == !fail()；clear() 复位
└ 骨架：打开 → 检查 → 循环读/写 → close

流体系（P40–P42）
└ 接口在基类（istream/ostream），派生类只换缓冲区；函数形参写基类引用

格式化（P43–P46）
└ 值 → 表示（进制/定点/科学）→ 精度 → 字段（宽/填充/对齐）

stringstream（P47–P49）
└ 字符串当流：解析（istringstream）、生成（ostringstream）、按行再拆

二进制 / 随机访问（P50–P60）
├ read/write + ios::binary；reinterpret_cast<char*>
├ seekg/tellg（读位置）、seekp/tellp（写位置）
└ fstream 两位置共享；stringstream 两位置独立

命令行（P61–P65）
└ argc / argv；argv[0] 是程序名；参数全是字符串，自己转换与校验
```

---

## 2. string 速查

```cpp
std::string s1;                  // 空
std::string s2(s1);              // 拷贝
std::string s3("Hello");         // 从 const char*
std::string s4(10, 'H');         // 10 个 'H'

s.size(); s.length();            // 字符数（不含 '\0'）
s.substr(7, 5);                  // 从 7 起取 5 个（len 是长度）
s.substr(7);                     // 从 7 到结尾
s.at(i);                         // 越界抛 out_of_range；s[i] 不检查
s.find("x");                     // 找不到返回 npos
s.find("x", pos);                // 从 pos 起找
s.find("abc", pos, 3);           // 只比前 3 个字符
s.find_first_of("aeiou");        // 集合里任一字符
s.replace(pos, len, "new");      // 删 [pos,pos+len) 换成 new
s.compare(t);                    // <0 / 0 / >0（只保证符号）
```

**拼接**：`fname + " " + lname` 合法；`"Harry" + "Potter"` 非法（两个字面量都是 `const char[N]`，`operator+` 没有定义）。

**边界**：`substr(size())` 空串；`substr(size()+1)` 抛 `out_of_range`；`find` 系列必须 `!= npos` 后才能用下标。

---

## 3. string 作参数 & string_view

| 实参 | `const std::string&` | `const char*` |
| --- | --- | --- |
| `std::string` / `substr` / `+` 的结果 | ✅ | ❌ |
| `const char*` / `char*` / 字面量 | ✅（隐式构造临时 string） | ✅ |
| `s.c_str()` | ✅ | ✅ |
- `c_str()` 返回内部缓冲区指针，**不是拷贝**；改动 string 后失效，解引用是 UB。
- `string_view`：指针 + 长度（`sizeof == 16`），传值；`substr` 返回视图（O(1)）；不拥有内存、不保证 `'\0'`、按字节比较（中文回文不成立）。

---

## 4. 文件流

**四类读法**：

```cpp
fin >> x;                 // 跳前导空白，遇空白停，分隔符留在流里
std::getline(fin, line);  // 读整行，吃掉 '\n'，不跳前导空白
fin.get(ch);              // 读 1 个字符，不跳
fin.get();                // 读 1 个字符并丢弃（P49 吃冒号）
fin.peek();               // 只看不取
fin.read(buf, n);         // 按字节读 n 个（二进制）
```

**混用坑**：`>>` 后换行留在流里 → 下一次 `getline` 读到空行。修法：

```cpp
fin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
```

**两种骨架**：

```cpp
std::string line;
while (std::getline(fin, line)) { /* 按行 */ }

std::string name; int score;
while (fin >> name >> score) { /* 按字段 */ }
```

**模式**：

| 模式 | 语义 |
| --- | --- |
| `in` | 读（文件必须存在） |
| `out` | 写，默认 trunc |
| `app` | 写永远在末尾 |
| `ate` | 打开时定位到末尾（不阻止 trunc） |
| `trunc` | 丢弃已有内容 |
| `binary` | 不做文本转换 |

默认模式：`ifstream = in`（不存在则失败）；`ofstream = out`（不存在则创建、已存在则清空）；`fstream = in|out`（不创建、不截断）。

**状态位**：

```cpp
good() / eof() / fail() / bad()    // 全为 false 之外的组合见下表
operator bool() == !fail()
if (f) {}  while (f >> v) {}  while (getline(f, s)) {}
```

| 情形 | is_open good bad fail eof |
| --- | --- |
| 打开失败 | `0 0 0 1 0`（00010） |
| 正常 | `1 1 0 0 0`（11000） |
| 不 close 就再 open | `1 0 0 1 0`（10010） |
| 已在末尾，且下一次提取读不到值 | `1 0 0 1 1` |

判断本次提取是否成功，用 `if (f >> v)`。`eof()` 只表示读到末尾，不保证格式正确：读 `int` 时，`"42"` 成功、`"+"` 失败，但两者都可置 `eofbit`。

---

## 5. 流体系 & 泛型函数

```
ios_base → basic_ios → istream/ostream/iostream → ifstream/ofstream/fstream、istringstream/ostringstream/stringstream、cin/cout
```

- **接口在基类**，所以函数写 `std::istream&` 就能同时接 `cin`、`ifstream`、`istringstream`。
- **流不可拷贝**，必须按引用传（按值编译失败）。
- `operator<<` 必须返回 `ostream&`，否则 `cout << a << ", " << b` 断链。

```cpp
double read_data(std::istream &in) { double x; in >> x; return x; }

std::ostream &operator<<(std::ostream &os, const Point2D &p) {
    os << '(' << p.x << ", " << p.y << ')';
    return os;
}
```

---

## 6. 格式化

**模型**：值 → ①表示（进制/定点/科学）→ ②精度 → ③字段（宽/填充/对齐）。**`setw` 一次性，其余粘性。**

| 需求 | iomanip | printf | format |
| --- | --- | --- | --- |
| 两位小数 | `fixed << setprecision(2)` | `%.2f` | `{:.2f}` |
| 宽 8 补零 | `setfill('0') << setw(8)` | `%08d` | `{:08d}` |
| 左对齐宽 5 | `left << setw(5)` | `%-5d` | `{:<5}` |
| 十六进制 | `hex`（完了切回 `dec`） | `%x` / `%#x` | `{:x}` / `{:#x}` |
| 科学计数 | `scientific` | `%e` | `{:e}` |
- `setprecision`：一般格式 = 有效数字；`fixed`/`scientific` = 小数位数。
- `printf`：`%[flags][width][.precision][length]type`；`%s` 只吃 `char*`；类型不匹配是 UB。
- `std::format`：`{}` 自动类型，`{:>6}`、`{:.2f}`、`{:#x}`、`{:^8}`、`{:*>6}`；返回 `std::string`；需 C++20。
- 二进制输出用 `std::bitset<8>(n)`。

---

## 7. stringstream

```cpp
#include <sstream>
std::istringstream iss("42");        // 字符串 -> 值
std::ostringstream oss; oss << 42;   // 值 -> 字符串
oss.str();
```

**解析**（按字段顺序 `>>`；标点用 `char` 接住）：

```cpp
std::istringstream in("January 23, 1955");
std::string month; int day, year; char comma;
in >> month >> day >> comma >> year;
```

**按行再拆字段**：

```cpp
std::istringstream table("Alice 90\nBob 85\n");
std::string line;
while (std::getline(table, line)) {
    std::istringstream row(line);
    std::string name; int score;
    row >> name >> score;
}
```

**契约**：

- `>>` 是**前缀解析**：`"12abc"` 得 12（`fail()` false）；`"abc"` 失败且变量被**置 0**（C++11 起）。
- 复用：`str(s)` 换内容并**把读位置复位到开头**；必须 `clear()` 清状态位。`eofbit` 亮时 `tellg()` 返回 `-1`。
- 用 `peek()` 处理可选结构：`if (instr.peek() == ':') { instr.get(); ... }`。

---

## 8. 二进制 & 随机访问

```cpp
out.write(reinterpret_cast<const char*>(&x), sizeof x);   // 按字节写
in.read(reinterpret_cast<char*>(&x), sizeof x);           // 按字节读
```

- `reinterpret_cast`：地址不变，只换"怎么解释内存"（不改变数据）。
- 必须开 `ios::binary`；读写类型/大小必须成对。
- `std::string` 不能直接 write：先写长度再写内容，或 `write(s.c_str(), s.size()+1)` + `getline(in, s, '\0')`。
- POD 可以整块读写，但 `sizeof` 含 padding（`int+double+char[15]` 实测 32）。

| 位置 | 说明 |
| --- | --- |
| `seekg(pos, dir)` / `tellg()` | 读位置 |
| `seekp(pos, dir)` / `tellp()` | 写位置 |
| `dir` | `beg` / `cur` / `end` |
- **写在中间 = 覆盖**（文件不变长）；**写在末尾 = 追加**（变长）。
- `fstream` 两个位置共享；`stringstream` 两个位置独立。
- `ate` ≠ `app`；`out|ate` 仍会截断。
- 失败会传染：`failbit` 后再写无效，必须 `clear()`。

---

## 9. 命令行参数

```cpp
int main(int argc, char *argv[]) {
    // argc ≥ 1，含程序名；argv[0] 是程序名；argv[argc] == nullptr
}
```

```
.\b13_argv.exe -o 1 -p 3
argc = 5，argv[1..4] = "-o" "1" "-p" "3"
```

- 参数**全是字符串**，数字自己转（`istringstream` / `stoi`）。
- 选项解析：`-n` 后面取值要 `++i`，取值前检查 `i + 1 < argc`；未知选项/缺值 `return 1`。
- VS 里在项目属性 → Debugging → Command Arguments 填参数。

---

## 10. 高频易错表

| 坑 | 正确做法 |
| --- | --- |
| 以为 `"Hello"` 是 `std::string` | 它的类型是 `const char[6]` |
| `substr(7, 5)` 以为是 7 到 5 | 第二参是长度 |
| `find` 结果直接用下标 | 先判 `!= std::string::npos` |
| 两个字面量相加 | 至少一个操作数转成 `std::string` |
| `c_str()` 存起来长期用 | 只在当次调用内有效 |
| `%s` 直接传 `std::string` | `.c_str()`（或改用 `std::format`） |
| `>>` 后直接 `getline` | 先 `ignore(..., '\n')` |
| `fstream` 默认模式写新文件 | 不创建，会失败；要 `in|out|trunc` |
| `ate` 当追加用 | 追加用 `app` |
| 忘了 `clear()` 就继续读 | 失败后先 `clear()` |
| `hex` 用完不切回 | 后面所有整数都是十六进制 |
| stringstream 复用只 `str(s)` | 还要 `clear()`；`str(s)` 已复位读位置 |
| 二进制不开 `binary` | 换行会被翻译、定位错位 |
| 随机写以为会插入 | 只会覆盖 |
| `argv[i]` 不检查边界 | `argc` 必须先校验 |

---

## 11. 本讲易忘的实测数字

- `sizeof("Hello world") == 12`；`std::string("Hello, World!\n").size() == 14`。
- `npos` 打印为 `18446744073709551615`。
- `"green apple".compare("red apple") == -11`（只保证符号，别依赖数值）。
- `sizeof(MyClass{int,double,char[15]}) == 32`。
- 文本写 `12345678` 占 8 字节；二进制占 4 字节（`4e 61 bc 00`）。
- `s = s + x` 追加 200000 次 ≈ 393 ms，`s += x` ≈ 0.18 ms。

---