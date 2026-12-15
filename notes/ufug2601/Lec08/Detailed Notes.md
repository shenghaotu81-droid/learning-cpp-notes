---
layout: default
title: Lec08 Detailed Notes
parent: Lec08
grand_parent: UFUG2601 Lecture 笔记
nav_order: 1
---

# Detailed Notes

# UFUG2601 Lec08 — String & Stream｜Detail Notes

## UFUG2601 Lec08 — String & Stream

### Detailed Notes / Learning Record

> **用途**：复习与回查。每个 API 给签名 + 语义 + 可抄骨架 + 坑；自包含，不引用页码。
**主线**：string 对象 → 文件流 → 流的状态 → 流类体系 → 格式化 → stringstream → 二进制与随机访问 → 命令行参数。
**标记**：`[Course Core]` 讲义内容；`[Supplement]` 为理解补充；`[Note]` 实现/版本提示。
**实现前提**：除特别注明，输出按 C++17 标准与通用实现陈述；其他实现可能不同处已标注。
> 

---

## 0. 本讲主线

讲义 P3 的目标清单给出了整讲顺序：用 `string` 库 → 读写文件 → 用 `stringstream` 在字符串与数字之间转换 → 处理命令行 → 理解顺序访问与随机访问 → 构造简单的随机访问文件。

一句话概括：**C++ 的 I/O 是一套"流"抽象，字符串、文件、内存字符串都能挂上去；`string` 是它的第一个对象类型，也是后面所有解析/生成的基础。**

---

## 1. string 基础：字面量、构造、长度、子串、拼接

### 1.1 四种构造

`std::string` 是"字符序列"的**对象**，不是"带方法的 char 数组"。P4 给了四种构造，区别只在"从什么来"：

```cpp
#include <string>
std::string s1;                 // 空串
std::string s2(s1);             // 拷贝构造
std::string s3("Hello");        // 从 const char* 构造
std::string s4(10, 'H');        // 10 个 'H'
```

实测：`s1.size()==0`、`s3=="Hello"`（长度 5）、`s4=="HHHHHHHHHH"`（长度 10）。

### 1.2 字面量 `"Hello world"` 的类型是 `const char[12]`

P5 的原话是 `The above string literal has a type of const char[12]`。这是本讲第一个反直觉点：**字面量不是 `std::string`，是数组类型**，长度 = 字符数 + 1（结尾的 `'\0'`）。

```cpp
sizeof("Hello world") == 12                       // 11 个字符 + '\0'
std::is_same<decltype("Hello world"), const char(&)[12]>::value == true
```

`[Supplement]` 这个 "+1" 是后面很多坑的根：`strlen`/`c_str()` 靠 `'\0'` 找结尾；二进制里存 string 要自己想长度；数组 `sizeof` 含 `'\0'` 而 `string::size()` 不含。

传参时字面量能进 `const std::string&` 形参，靠的是 `std::string(const char*)` 这个**非 explicit 构造函数**做的隐式转换（§4）。

### 1.3 raw string literal：前缀 `R`，不转义

```cpp
R"(\)"        // 1 个字符：反斜杠
R"(\n\n)"     // 4 个字符：\ n \ n（不是两个换行）
"\\"          // 1 个字符
"\n\n"        // 2 个字符
```

实测：`R"(\)"` 长度 1、首字节 92；`R"(\n\n)"` 长度 4；普通 `"\\"` 长度 1、`"\n\n"` 长度 2。写正则、Windows 路径、转义密集样例时用它省事。讲义注释 `// "\\"` 说的是"等价的普通字面量怎么写"，不是变量值。

### 1.4 长度、子串

| API | 签名 | 语义 |
| --- | --- | --- |
| `size()` / `length()` | `size_t size() const` / `size_t length() const` | 字符数（不含 `'\0'`）；两者等价 |
| `substr` | `string substr(size_t pos = 0, size_t len = npos) const` | 从 `pos` 起取 `len` 个字符（`len` 是**长度**，不是结束下标） |

```cpp
std::string s1 = "Hello, World!\n";
s1.size();               // 14
s1.substr(7, 5);         // "World"（下标 7..11）
s1.substr(7);            // "World!\n"（7 个字符）
```

边界 `[Supplement]`（本机实测）：

```
substr(size())   -> ""        （合法，返回空串）
substr(size()+1) -> 抛 std::out_of_range
```

即 `pos > size()` 抛异常，**不是**返回空串或 `npos`；`len` 超过剩余长度会自动截短。

### 1.5 拼接：至少一个操作数是 `std::string`

```cpp
std::string fname = "Harry", lname = "Potter";
std::string name  = fname + " " + lname;   // 合法
std::string name3 = "Harry" + lname;       // 合法（const char* + string）
std::string name2 = "Harry" + "Potter";    // 非法
```

非法那条的报错原文：`error: invalid operands of types 'const char [6]' and 'const char [7]' to binary 'operator+'`——两个字面量是数组/指针，`operator+` 对两个指针没有定义。规则里的 "string" 指的是 **`std::string` 对象**。

`[Supplement]` 循环里拼接用 `+=` / `append` / `push_back`，别写 `s = s + x`：后者每轮新建临时对象并整份拷贝旧内容，200000 次实测比 `+=` 慢约 2157 倍（392.7 ms vs 0.18 ms）。

### 1.6 常见坑

- `size()` 不含 `'\0'`，`sizeof(数组)` 含；两套长度概念别混。
- `substr` 第二参是长度，越界抛异常。
- 讲义里常写 `string` 省略 `std::`，作业里要写全或 `using`。

---

## 2. 比较、查找、替换

### 2.1 比较运算符：按 ASCII 逐字符比

`==  !=  <  <=  >  >=` 都有，顺序是 ASCII 码序，因此**大小写敏感**。P9 的链条 `"AA" < "AB" < "BA" < "ab"` 要这样理解：`'A'=65 < 'B'=66`，第二个字母分出 AA/AB；`'B'=66 < 'a'=97`，首字母分出 BA/ab。`[Supplement]` 推论：`"Z" < "a"`、`"10" < "9"`（逐字节比，不是数值比）。

### 2.2 `compare`：返回三态符号，不是 bool

| 签名 | 语义 |
| --- | --- |
| `int compare(const string& str) const` | 整体比较：`<0` 表示 `*this < str`，`0` 相等，`>0` 表示 `>` |
| `int compare(size_t pos, size_t len, const string& str) const` | 拿 `[pos, pos+len)` 与 `str` 比 |
| `int compare(size_t pos, size_t len, const string& str, size_t subpos, size_t sublen) const` | 两边各取子串比 |

```cpp
std::string str1("green apple"), str2("red apple");
str1.compare(str2) != 0;                 // 不相等
str1.compare(6, 5, "apple") == 0;        // 从 6 取 5 个 = "apple"
str2.compare(str2.size()-5, 5, "apple") == 0;
str1.compare(6, 5, str2, 4, 5) == 0;     // 两边各取子串
```

`[Supplement]` 标准只保证**符号**，不保证具体数值（libstdc++ 返回首字符差值，实测 `"green apple".compare("red apple") == -11`）。所以永远写 `!= 0` / `< 0`，不要写 `== -1`。

### 2.3 查找：`find` / `rfind` / `find_first_of` / `find_last_of`

| 签名 | 语义 |
| --- | --- |
| `size_t find(const string& str, size_t pos = 0) const` | 从 `pos` 起找**整段**首次出现，返回下标或 `npos` |
| `size_t find(const char* s, size_t pos, size_t n) const` | 只比较 `s` 的**前 n 个字符**，从 `pos` 起 |
| `size_t rfind(...)` | 从右往左找（最后一次出现） |
| `size_t find_first_of(const string& set, size_t pos = 0) const` | 找**集合里任一字符**首次出现 |
| `size_t find_last_of(...)` | 同上，从右往左 |

`npos` 是 `static const size_t npos = size_t(-1)`，打印出来是 `18446744073709551615`。

```cpp
std::string str("There are two needles in this haystack with needles.");
std::string str2("needle");
size_t found = str.find(str2);                          // 14
found = str.find("needles are small", found + 1, 6);    // 从 15 起只比前 6 个字符 "needl" -> 44
found = str.find(str2, found + 1);                      // 从 45 起找不到 -> npos
```

实测输出与讲义一致：`14`、`44`、`18446744073709551615`。三条规则：

1. **必须 `!= npos` 判断后再用下标**，`str[npos]` 是 UB。
2. 继续往后找用 **`found + 1`**（`+0` 原地死循环）。
3. 带 `n` 的重载只比前缀，这是第二次能找到 44 的原因。

`find_first_of` 是"字符集合任一命中"，用于逐字符扫描：

```cpp
std::string s("Replace the vowels by asterisks.");
size_t f = s.find_first_of("aeiou");
while (f != std::string::npos) {
    s[f] = '*';
    f = s.find_first_of("aeiou", f + 1);   // 必须推进，否则死循环
}
// R*pl*c* th* v*w*ls by *st*r*sks.
```

同样大小写敏感（`R` 没被换）。`[Supplement]` 空串语义：标准库 `find("")` 返回 `pos`（`pos<=size` 时），`find_first_of("")` 返回 `npos`；手写版本通常一律返回 `npos`（§3）。

### 2.4 `replace`：替换的是"从 pos 起的 len 个字符"

| 签名 | 语义 |
| --- | --- |
| `string& replace(size_t pos, size_t len, const string& str)` | 删掉 `[pos, pos+len)` 换成 `str` |
| `string& replace(size_t pos, size_t len, const string& str, size_t subpos, size_t sublen)` | 换成 `str` 的子串 |
| `string& replace(size_t pos, size_t len, size_t n, char c)` | 换成 n 个字符 c |

```cpp
std::string str = "this is a test string.";
str.replace(9, 5, "n example");        // this is an example string.
str.replace(19, 6, "sample phrase", 7, 6);  // 换成 "phrase" -> this is an example phrase.
str.replace(8, 10, "just a");          // this is just a phrase.
str.replace(8, 6, "a shorty", 7);      // 取前 7 个 "a short" -> this is a short phrase.
str.replace(22, 1, 3, '!');            // 1 个 '.' 换 3 个 '!' -> this is a short phrase!!!
```

返回 `string&`，可链式；长度随替换变化。

---

## 3. 手写 find / find_first_of / replace

### 3.1 三个契约（从签名读出来）

```cpp
size_t find(const string &src, const string &pattern, int start);
size_t find_first_of(const string &src, const string &pattern, int start);
string replace(const string &src, const string &pattern, int start, int size);
```

- 返回 `size_t`：找不到只能用 `npos` 表示。
- `src` 是 `const &`：不能原地改 → `replace` 必须返回新串。
- `start`/`size` 用 `int`：为了让"传负数 = 非法"可以检查；若用 `size_t`，`-1` 会变成 18446744073709551615，无法检查。

### 3.2 `find` 骨架与无符号下溢

```cpp
std::size_t find(const std::string &src, const std::string &pattern, int start) {
    if (start < 0 || (std::size_t)start >= src.size() ||
        src.size() < pattern.size() || pattern.empty())
        return std::string::npos;
    for (std::size_t i = start; i <= src.size() - pattern.size(); ++i) {
        bool flag = true;
        for (std::size_t j = 0; j < pattern.size(); ++j)
            if (src.at(i + j) != pattern.at(j)) { flag = false; break; }
        if (flag) return i;
    }
    return std::string::npos;
}
```

关键不是"双重循环"，而是**循环上界 `src.size() - pattern.size()` 之前必须先挡 `src.size() < pattern.size()`**：`size_t` 做减法，pattern 比 src 长时会下溢成 `18446744073709551615`（实测），循环上界变成天文数字，直接越界。

`at()` 越界抛 `out_of_range`（`basic_string::at: __n (which is 100) >= this->size() (which is 6)`），`[]` 不检查。`[Note]` 本机 MSYS2 UCRT64 的 libstdc++ 开了 `_GLIBCXX_ASSERTIONS`，`s[100]` 会直接 abort 并打印 `Assertion '__pos <= size()' failed`。

### 3.3 `find_first_of`：命中即返回

```cpp
for (std::size_t i = start; i < src.size(); ++i)
    for (std::size_t j = 0; j < pattern.size(); ++j)
        if (src[i] == pattern[j]) return i;
return std::string::npos;
```

不需要 `flag`；外层上界也只是 `i < src.size()`（它只看自己的字符，不要求 pattern 整体放得下）。

### 3.4 `replace`：三段拼接

```cpp
std::string replace(const std::string &src, const std::string &pattern, int start, int size) {
    if (start < 0 || (std::size_t)start >= src.size() || size < 0) return src;
    const std::size_t end_pos = std::min((std::size_t)(start + size), src.size());
    std::string result = src.substr(0, start);   // 前缀
    result += pattern;                            // 新内容
    result += src.substr(end_pos);                // 后缀
    return result;
}
```

实测：`replace("this is a test string.", "n example", 9, 5) == "this is an example string."`（与 P13 的 (1) 一致）；`replace("abcdef", "XY", 4, 100) == "abcdXY"`（超出结尾截到末尾）。

### 3.5 讲义笔误：P17 原样编译不过

P17 写的是 `size_t end_pos = std::min(start + size, src.size());`，`start+size` 是 `int`、`src.size()` 是 `size_t`，`std::min` 模板推导冲突：

```
error: no matching function for call to 'min(int, std::__cxx11::basic_string<char>::size_type)'
note: deduced conflicting types for parameter 'const _Tp'
```

修法：`std::min((std::size_t)(start + size), src.size())`。

---

## 4. 字符串作参数：隐式转换、`c_str`、`string_view`

### 4.1 形参类型决定"能收什么"

| 实参 ＼ 形参 | `const std::string&` | `const char*` |
| --- | --- | --- |
| `std::string` | ✅ | ❌ |
| `s.substr(...)`（返回 string） | ✅ | ❌ |
| `s + "x"`（返回 string） | ✅ | ❌ |
| `const char*` | ✅（隐式构造临时 string） | ✅ |
| `char*` | ✅ | ✅（限定转换） |
| `"literal"` | ✅（隐式构造） | ✅ |
| `s.c_str()` | ✅ | ✅ |

右列三个 ❌ 的实测报错：`error: cannot convert 'std::string' ... to 'const char*'`。左列的"隐式构造"有代价：给 `const string&` 传字面量会**现场构造一个临时 `std::string`**（一次堆分配），函数内安全（活到调用结束）。

### 4.2 `c_str()`：借出内部缓冲区的指针

```cpp
const char* c_str() const noexcept;
```

- **不是拷贝**：指针指向 string 自己的缓冲区。
- **会被失效**：任何非 const 成员调用（`+=`、`replace`、`resize`…）都可能让旧指针失效，尤其扩容时旧缓冲区被释放。
- 失效后解引用是**未定义行为**（可能看起来"正常"，不代表代码对）。
- 正当用途：传给 C API（`fopen`、`printf("%s")`）；`(s + "!").c_str()` 在本次调用内安全，但不能把指针存起来。

`[Supplement]` 现代替代：`string_view`（不要求 `'\0'`）或 `std::format`。

### 4.3 `string_view`：不拥有字符的切片

```cpp
std::string_view sv = s;      // 隐式构造，零拷贝
sizeof(std::string_view) == 16
sv.substr(1, 2)               // 返回 string_view（O(1)），不是 string
```

特点（原文：slice in an existing buffer / does not require a memory allocation / usually pass by value / does not require a string object）：

- 只记"指针 + 长度"，**传值**很便宜（16 字节）。
- 形参写 `string_view` 时，`const char*`、字面量、`std::string` 都能传，且不构造临时 string。
- `substr` 返回视图（改两个数），所以回文递归不复制字符：

```cpp
bool is_palindrome(std::string_view s) {
    if (s.length() <= 1) return true;
    if (s[0] != s[s.length() - 1]) return false;
    return is_palindrome(s.substr(1, s.length() - 2));
}
```

实测：`"racecar"`/`"abba"` → true，`"abc"` → false；`sv.substr(1,2).data() - s.data() == 1`。

### 4.4 三个坑

1. **不拥有内存**：底层 string 被销毁/修改/扩容后视图悬空；不能从临时 string 构造后保存。
2. **不保证 `'\0'` 结尾**：直接喂 `printf("%s")`/`fopen` 不安全。
3. **按字节比较**：`[Supplement]` 中文回文「上海自来水来自海上」实测返回 false（首字节 `0xE4` vs 末字节 `0x8A`），ASCII 专用。

---

## 5. 文件读写基础

### 5.1 模型：文件流就是绑在文件上的 `cin`/`cout`

`#include <fstream>`；读用 `ifstream`、写用 `ofstream`、读写同文件用 `fstream`。`>>`/`<<`/`getline` 的用法与 `cin`/`cout` 完全一致，只是介质换了。

### 5.2 打开与关闭

```cpp
std::ifstream fin("in.txt");   // 构造时打开
std::ifstream fin2;
fin2.open("in.txt");           // 先声明再打开（等价）
fin2.close();                  // 用完关
```

`close()` 会刷缓冲、释放句柄。**写完不 close/flush 就换一个流读同一文件，可能读到空**（实测：只写不 flush 时另一个流读到 `[]`，`endl` 后读到内容）。

### 5.3 四类读法：选哪个只看你要"字段""行"还是"字节"

| 写法 | 契约 | 用途 |
| --- | --- | --- |
| `fin >> x` | 跳过前导空白；遇空白停；**分隔符留在流里** | 结构化字段：数字、单词 |
| `getline(fin, s)` | **不**跳前导空白；读到行尾；**吃掉 `\n`** | 一行一条记录 |
| `fin.get(ch)` | 一个字符都不跳，读 1 个 | 精确控制 |
| `fin.read(buf, n)` | 按字节读固定 n 个（§11） | 二进制 |

签名补充：

```cpp
std::istream& getline(std::istream& is, std::string& str);
std::istream& getline(std::istream& is, std::string& str, char delim);  // 自定义分隔符，delim 被吃掉
int_type get();                      // 无参：读走 1 个字符并丢弃，返回其值
std::istream& get(char& c);          // 读进 c
std::istream& get(char* s, std::streamsize n, char delim);  // 读一段，最多 n-1 个，遇到 delim 停（不吃）
int_type peek();                     // 只看不取
std::istream& unget();               // 退回最近读的 1 个字符（老实现用 putback(ch)）
```

实测：`"a,b,c"` 用 `getline(is, f, ',')` → `[a][b][c]`（分隔符被吃掉）；`peek()` 不推进（`peek()->'H'` 后 `get()->'H'`）；`get()` 丢弃 `a`、`get(c)` 得 `b`。

### 5.4 最常踩的一脚：`>>` 与 `getline` 混用

`>>` 读完数字后换行符留在流里，下一次 `getline` 会把它当成一个空行：

```cpp
int v;
fin >> v;                                  // 读走 42，剩下 "\nhello\n"
std::string line;
std::getline(fin, line);                   // 读到空串（换行被吃掉）
```

修法：先 `ignore` 掉当前行剩余：

```cpp
fin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
std::getline(fin, line);                   // 现在读到 "hello"
```

实测：修法前 `getline` 得 `[]`，修法后得 `[hello]`。

### 5.5 两种读法骨架

```cpp
std::string line;
while (std::getline(fin, line)) { /* 一行一条 */ }

std::string name; int score;
while (fin >> name >> score) { /* 空格分隔的字段流 */ }
```

`while (流操作)` 能当条件用，是因为流有 `operator bool`（§6.6）。

### 5.6 写文件

```cpp
std::ofstream fout("out.txt");
fout << "Alice " << 90 << '\n';
fout.close();
```

- **默认清空**同名文件（truncate）；追加要 `ios::app`（§6）。
- `'\n'` 就够，不必 `std::endl`（`endl` 每行 flush，大文件慢）。
- `[Note]` Windows 文本模式把 `'\n'` 写成 `\r\n`（实测 6 字节 `41 0d 0a 42 0d 0a`）；二进制模式不翻译（§11）。

### 5.7 读之前先确认打开成功

```cpp
std::ifstream fin("maybe.txt");
if (!fin) { std::cerr << "打不开\n"; return 1; }
```

打开失败后所有读操作**静默无效**（不抛异常）。实测：读不存在文件 → `is_open=0 fail=1 good=0`。

---

## 6. 打开模式与流状态

### 6.1 模式是位标志

libstdc++ 的 `_Ios_Openmode` 是 `1<<0 … 1<<5`（图示），所以一个 `int` 能同时装多个设置，用 `|` 组合、用 `&` 检测：

```cpp
std::fstream datafile("employee.data", std::ios::in | std::ios::out);
```

### 6.2 六个模式

| 模式 | 语义 |
| --- | --- |
| `ios::in` | 打开来读（文件必须存在） |
| `ios::out` | 打开来写，**默认 trunc** |
| `ios::app` | 所有写都在末尾（追加） |
| `ios::ate` | 打开时把位置放到末尾（只定位，不改变写行为） |
| `ios::trunc` | 已有内容丢弃 |
| `ios::binary` | 不做文本转换 |

`[Note]` 官方文档（filebuf::open）明确：fopen 模式由 **`mode & ~ios::ate`** 决定，之后若 `ate` 位存在再 `fseek(..., SEEK_END)`。所以 **`out|ate` 仍然会截断文件**，`ate` 不是追加（追加用 `app`）。实测：原文件 `orig`，`out|ate` 写 `AB` 后内容为 `AB`。

### 6.3 三种流的默认模式（本机实测）

| 流 | 默认模式 | 文件不存在 | 已有内容 |
| --- | --- | --- | --- |
| `ifstream` | `in` | 打开失败 | 保留 |
| `ofstream` | `out`（隐含 `trunc`） | 自动创建 | 清空 |
| `fstream` | `in|out` | 打开失败 | 保留，从开头覆盖写 |

```
ofstream 默认写后 a.txt      = [XY]          （原 "0123456789" 被清空）
fstream 默认写后 b.txt       = [AB23456789]  （不截断，从开头覆盖）
fstream 打开不存在          : is_open=0 fail=1
fstream in|out|trunc 创建   : is_open=1
app 追加后                  = [AAABBB]
app + seekp(0) 后           = [12345XY]      （app 下 seekp 无效，仍写末尾）
```

### 6.4 常用组合

```cpp
std::ifstream fin("in.txt");                                   // 读
std::ofstream fout("out.txt");                                 // 覆盖写（不存在则创建）
std::ofstream log("log.txt", std::ios::out | std::ios::app);   // 追加
std::fstream rw("data.txt", std::ios::in | std::ios::out);     // 原地改写（必须已存在）
std::fstream rw2("data.txt", std::ios::in | std::ios::out | std::ios::trunc); // 读写 + 重建
std::fstream bin("data.bin", std::ios::in | std::ios::out | std::ios::binary);
```

### 6.5 状态位

| 位 | 含义 | 查询 |
| --- | --- | --- |
| `goodbit` | 无错误 | `good()` |
| `eofbit` | 读到文件末尾 | `eof()` |
| `failbit` | 逻辑错误（格式不对、打开失败） | `fail()` |
| `badbit` | 读写错误（设备/IO 故障） | `bad()` |
- **`fail` vs `bad`**：`fail` 可恢复（`clear()` 后继续）；`bad` 是流本身坏了，基本不能再用。
- **`eof` vs `fail`**：`eof` 不是错误；但格式化提取在 EOF 取不到数据时会**同时**置 `eofbit + failbit`。
- 常见组合：文件打开失败或读到 `"abc"` 无法提取整数时，可见 `fail=1 eof=0`。末尾提取失败时，`failbit` 和 `eofbit` 可以同时置位。

### 6.6 `operator bool` 与 `while` 惯用法

`basic_ios` 的 `operator bool()` 返回 **`!fail()`**。所以 `if (f)`、`while (f >> v)`、`while (getline(f, s))` 判的都是"没失败"。

```cpp
for (const char* input : {"42", "+"}) {
    std::istringstream in(input);
    int v = 0;
    bool ok = static_cast<bool>(in >> v);
    std::cout << input << ": " << ok << ' ' << in.eof() << '\n';
}
// 42: 1 1  （提取成功，也读到了末尾）
// +:  0 1  （没有读到合法整数，但也读到了末尾）
```

用 `while (fin >> v)` 只处理成功提取的值；循环退出后，不能只靠 `eof()` 区分正常结束与末尾格式错误。如果文件要求每个空白分隔的字段都是一个整数，可先把字段读成 `std::string`，再逐个验证（见 §10.3）。

### 6.7 状态位组合：P37 的 `00010 / 11000 / 10010`

按 `is_open good bad fail eof` 打印，实测：

```
打开不存在的文件                      : 00010
新文件写成功                          : 11000
读已存在文件                          : 11000
不 close 就再次 open 同一个流          : 10010
```

`10010` 的含义：`is_open` 还是 1（旧文件仍关联），但新 `open()` 失败、`fail=1`。所以**"is_open 为真"不等于"我要的那个文件打开成功"**，检查用 `if (!f)`。规则：**一个流对象同一时间只关联一个文件，换文件先 `close()`**。

`[Note]` `close()` 之后再查状态位：`is_open=0` 但 `fail` 可能仍是 1（状态位不会被 close 清掉）。

### 6.8 出错后继续：`clear()` + 定位

```cpp
int n;
fin >> n;
if (fin.fail()) {
    fin.clear();                       // 清状态位
    std::string junk;
    std::getline(fin, junk);           // 丢掉这一行坏数据（或按需处理）
}
```

`clear()` 把状态位复位；不清就一直失败。读文件流时失败还常伴随位置不确定，必要时再 `seekg`。

---

## 7. 完整文件程序骨架

### 7.1 读：统计行数与字符数（P35 的通用形态）

```cpp
void count_chars_and_lines(const std::string &filename) {
    std::ifstream file(filename);
    if (!file) { std::cout << "Fail to open " << filename << "\n"; return; }
    int line_count = 0, char_count = 0;
    std::string line;
    while (std::getline(file, line)) {
        ++line_count;
        char_count += static_cast<int>(line.length()) + 1;   // +1 是行尾换行
    }
    file.close();
}
```

实测（`Alice 90\nBob 85\nCarol 78\n`）：`lines=3 chars=25`。`[Supplement]` **差一错误**：文件最后一行没有结尾换行时，这个算法会多算 1（文件 `abc\ndef` 实际 7 字节，算法给 8）。要精确数字节就数字节。

### 7.2 写：覆盖还是追加

```cpp
std::ofstream out("result.txt");                            // 覆盖：清空重写
std::ofstream append("result.txt", std::ios::out | std::ios::app);  // 追加
```

### 7.3 读写同一文件的正确顺序（P34）

用两个独立流时，**先写完、关掉，再读**：

```cpp
{
    std::ofstream out_file("Hello.txt");
    out_file << "Hello, World!";
}
{
    std::ifstream in_file("Hello.txt");
    std::string buf;
    std::getline(in_file, buf);      // Hello, World!
}
```

三条规则：①写流不 close/flush 不保证落盘；②同时用 `ofstream`（trunc）和 `ifstream` 打开同一文件必错（构造即清空）；③真要原地改文件用 `fstream` 的 `in|out`（§12）。

`[Supplement]` 工程稳妥做法：写临时文件，成功后改名替换（避免写一半崩溃毁原文件）。

### 7.4 多文件拼接（P36）

```cpp
std::ofstream out("all.txt");
for (const auto &name : {"part1.txt", "part2.txt"}) {
    std::ifstream in(name);
    if (!in) { std::cerr << "skip: " << name << '\n'; continue; }
    std::string line;
    while (std::getline(in, line)) out << line << '\n';   // getline 吃掉了 '\n'，这里补回
}
```

**`getline` 返回的 `line` 不含换行，写回去要自己补 `'\n'`**，否则两个文件会粘成一行。

### 7.5 P37/P38/P39 的结论

- 只读：`ifstream` 打开 → 检查 `is_open` → 读 → close。
- 只写：`ofstream` 打开（默认 trunc）→ 写 → close；追加用 `out|app`。
- 读写：`fstream`；文件不存在会报错（除非 trunc）；已存在从开头覆盖；`in|out|app` 追加；`in|out|trunc` 丢弃。

---

## 8. 流类继承体系

### 8.1 继承树

```
ios_base        格式标志、状态位
  └ basic_ios   绑定 streambuf
      ├ istream ├ ifstream / istringstream / cin
      ├ ostream ├ ofstream / ostringstream / cout
      └ iostream ├ fstream / stringstream
```

**接口在基类，具体流只换缓冲区**——`ifstream` 有 `>>`、`getline`、`fail()` 是因为继承，不是因为它"是文件"。

### 8.2 泛型流参数

```cpp
double read_data(std::istream &in) { double x; in >> x; return x; }
```

实测同一个函数：从 `ifstream` 读到 `2.5`，从 `istringstream` 读到 `7.25`。**形参写基类引用，`cin` / 文件 / 字符串流都能传**；写成 `ifstream&` 就把另外两种挡掉了。

### 8.3 必须按引用传：流不可拷贝

```cpp
void by_value(std::istream in);   // 编译错误
// error: use of deleted function 'std::basic_istream<...>::basic_istream(const ...&)'
```

`[Supplement]` 即使可拷贝，按值传也会**切片**（丢掉派生类部分），所以引用是唯一正确选择。

### 8.4 `operator<<` 为什么返回 `ostream&`

`cout << p1 << ", " << p2` 展开为 `(((cout << p1) << ", ") << p2)`。每一步必须还能继续 `<<`：

```cpp
std::ostream &operator<<(std::ostream &os, const Point2D &p) {
    os << '(' << p.x << ", " << p.y << ')';
    return os;      // 关键
}
```

返回 `void` 时实测报错：`error: invalid operands of types 'void' and 'const char [3]' to binary 'operator<<'`。同一个 `operator<<` 既能写 `cout` 也能写 `ofstream`（形参是 `ostream&`）。

---

## 9. 格式化输出

### 9.1 流水线模型：所有格式选项都是三个旋钮

```
值 → ①表示（进制/定点/科学）→ ②精度（有效数字/小数位/截断）→ ③字段（宽度+填充+对齐）
```

- `setw` 一次性，因为宽度属于"这一次输出"；`hex`/`fixed`/`precision` 粘性，因为它们是"流的格式状态"。
- `printf`/`std::format` 不粘，因为格式写在这一次调用的参数里。

### 9.2 iomanip 操纵符（`#include <iomanip>`）

| API | 签名 | 语义 | 粘性 |
| --- | --- | --- | --- |
| `setw` | `std::setw(int n)` | 下一次输出的最小宽度 | **否** |
| `setfill` | `std::setfill(char c)` | 填充字符（默认空格） | 是 |
| `left`/`right` | 无参 | 对齐方式（默认 right） | 是 |
| `setprecision` | `std::setprecision(int n)` | 精度（含义随浮点格式变） | 是 |
| `fixed`/`scientific`/`defaultfloat` | 无参 | 浮点表示法 | 是 |
| `hex`/`dec`/`oct` | 无参 | 整数进制 | 是 |
| `showbase`/`noshowbase` | 无参 | `0x`/`0` 前缀 | 是 |
| `showpos`/`uppercase` | 无参 | 正数带 `+`；十六进制大写 | 是 |

等价写法：`std::cout.precision(6);` ≡ `std::cout << std::setprecision(6);`

### 9.3 `setprecision` 的两种含义（P44）

- **一般格式**：有效数字个数；
- **`fixed`/`scientific`**：小数点后位数。

```cpp
double a = 3.1415926534, b = 2006.0, c = 1.0e-10;
std::cout.precision(6);
std::cout << a << ' ' << b << ' ' << c << '\n';              // 3.14159 2006 1e-10
std::cout << std::fixed << a << ' ' << b << ' ' << c << '\n'; // 3.141593 2006.000000 0.000000
std::cout << std::scientific << a << ' ' << b << ' ' << c << '\n'; // 3.141593e+00 2.006000e+03 1.000000e-10
```

**`1e-10` 在 `fixed` 下变成 `0.000000`**：格式化不会凭空创造精度；数量级跨度大时用 general 或 scientific。

### 9.4 宽度、对齐、填充

```cpp
std::cout << '[' << std::setw(6) << 123 << "]\n";                       // [   123]
std::cout << '[' << std::setfill('0') << std::setw(6) << 123 << "]\n";  // [000123]
std::cout << '[' << std::setfill(' ') << std::left << std::setw(6) << 123 << "]\n"; // [123   ]
std::cout << '[' << std::setw(6) << std::string("abc") << "]\n";        // [   abc]
std::cout << "[" << std::setw(6) << 1 << "][" << 2 << "]\n";            // [     1][2]
```

**`setw` 只作用于下一个输出项**；`setfill` 是粘的；`setw` 对字符串同样有效。

### 9.5 进制

```cpp
int n = 70;
std::cout << std::dec << n << ' ' << std::hex << n << ' ' << std::oct << n << '\n'; // 70 46 106
std::cout << std::showbase << std::hex << n << ' ' << std::oct << n << '\n';        // 0x46 0106
#include <bitset>
std::cout << std::bitset<8>(70) << '\n';                                            // 01000110
```

C++ 没有内置二进制输出，用 `bitset`。**切走 `hex` 要手动切回 `dec`**。

### 9.6 `printf` 格式串解剖

结构：`%[flags][width][.precision][length]type`；读法从右往左。

| 部分 | 含义 | 例子 |
| --- | --- | --- |
| `type`（必需） | 参数按什么类型解释 | `d` 整数、`u` 无符号、`x/X` 十六进制、`o` 八进制、`f` 定点、`e` 科学、`g` 自动、`c` 字符、`s` 字符串、`%%` 字面 `%` |
| `width` | 字段最小宽度（**默认右对齐、空格填充**） | `%5d` →    `42` |
| `.precision` | 浮点=小数位数；字符串=最多字符数 | `%8.2f` →     `3.14` |
| flags | `-` 左对齐、`0` 补零、`+` 强制符号、`#` 进制前缀、空格=正数前留空 | `%08.3f` → `0003.142` |
| length | `l`/`ll` 对应 `long`/`long long`，必须与实参一致 | `%lld` |

```cpp
int n = 42; double x = 3.14159; char ch = 'A'; std::string s = "hi";
std::printf("%5d|%-5d|%05d|%.2f|%8.2f|%x|%#x|%c|%s\n",
            n, n, n, x, x, 255, 255, ch, s.c_str());
//    42|42   |00042|3.14|    3.14|ff|0xff|A|hi
```

坑：`%s` 只吃 `const char*`（`std::string` 要 `.c_str()`）；格式串与实参**类型不匹配不报错、行为未定义**；`printf` 不能输出二进制。

### 9.7 `std::format`（C++20，`<format>`）

`{}` 占位、类型自动推断；冒号后是排版 `{:[fill][align][sign][#][0][width][.precision][type]}`。

```cpp
std::format("{}", 42)                 // "42"
std::format("{:5}", 42)               // "   42"（数字默认右对齐）
std::format("{:<5}", 42)              // "42   "
std::format("{:05}", 42)              // "00042"
std::format("{:08.3f}", 3.14159)      // "0003.142"
std::format("{:<8}|{:>4}", "Alice", 90)  // "Alice   |  90"
std::format("{:*^8}", "ab")           // "***ab***"
std::format("{:b} {:#b}", 5, 5)       // "101 0b101"
std::format("{0} {1} {0}", "a", "b")  // "a b a"
```

与 `printf` 的实质差异：①格式化错误**编译期**报错；②`std::string` 可直接传；③返回 `std::string`（需要自己 `<<`）。`[Note]` 字符串默认对齐不同：`printf` 的 `%5s` 右对齐，`format` 的 `{:5}` 左对齐。`[Note]` `%` 百分比类型是更新的标准内容，本机 libstdc++ 16.2 实测不支持（`failed to parse format-spec`），不要用。

### 9.8 三套接口对照

| 需求 | iomanip | printf | format |
| --- | --- | --- | --- |
| 两位小数 | `fixed << setprecision(2)` | `%.2f` | `{:.2f}` |
| 宽 8 补零 | `setfill('0') << setw(8)` | `%08d` | `{:08d}` |
| 左对齐宽 5 | `left << setw(5)` | `%-5d` | `{:<5}` |
| 十六进制带前缀 | `showbase << hex` | `%#x` | `{:#x}` |
| 居中 | — | — | `{:^8}` |

### 9.9 坑

- `setw` 一次性，其余粘性；`hex`/`fixed` 用完切回。
- `precision` 两种含义；`fixed` 会丢小数量级信息。
- `printf` `%s` 传 `std::string` 是 UB；`%d` 传 `double` 也是。
- `std::format` 需 C++20，老编译器/老标准库可能没有。

---

## 10. stringstream

### 10.1 模型与三种用途

`#include <sstream>`；`basic_stringbuf` 把一段字符串当缓冲区，于是 `>>` 的解析能力和 `<<` 的格式化能力都能用在内存字符串上。

```cpp
std::istringstream iss("42");   // 只读：字符串 -> 值
std::ostringstream oss;         // 只写：值 -> 字符串
std::stringstream  ss;          // 读写
```

三种用途：①解析字符串（拆字段）；②生成字符串（拼消息）；③"先按行、再按字段"的两层拆解。

### 10.2 解析：按字段顺序 `>>`

```cpp
std::string input = "January 23, 1955";
std::istringstream instr(input);
std::string month;
int day, year;
char comma;
instr >> month >> day >> comma >> year;
// month=January day=23 comma=',' year=1955
```

标点用一个 `char` 接住即可，不需要特殊 API。

### 10.3 契约：前缀解析、失败置 0

| 行为 | 实测 |
| --- | --- |
| `>> int` 读 `"12abc"` | 得 12，`fail()` 为 false（后缀留在流里） |
| `>> int` 读 `"abc"` | `fail()` 为 true，变量被**置 0**（C++11 起；不是"保持原值"） |
| 读 `"abc 5"` 后再 `clear()` 继续读 | 得 `"abc"` |

```cpp
int stringToInt(const std::string &s, bool &ok) {
    std::istringstream instr(s);
    int n = 0;
    instr >> n;
    ok = !instr.fail();      // 成败靠状态位，不靠返回值
    return n;
}
```

若要求整串只包含一个整数（允许前后空白），先检查 `if (!(instr >> n))` 并拒绝失败的提取。若此时还没到末尾，用 `instr >> std::ws` 跳过尾部空白；最后只在 `instr.eof() &amp;&amp; !instr.bad()` 时接受。`"12abc"` 只成功读取前缀，不是合法的完整输入。

### 10.4 复用：`str(s)` 会重置读位置；必须 `clear()`

```cpp
std::istringstream iss("1 2 3");
int a = 0, b = 0;
iss >> a >> b;            // 1 2
iss.str("4 5 6");          // 换内容 + 读位置回到开头
iss.clear();               // 必须：清上一轮状态位
iss >> a >> b;            // 4 5
```

实测：`str()` 前 `tellg()==3`，`str()` 后 `tellg()==0`（**所以不需要 `seekg(0)`**）。`[Note]` 状态位属于流，不属于缓冲区：`eofbit` 亮着时 `tellg()` 返回 `-1`，不 `clear()` 后续读取失败。写位置在 `ate` 模式下会到末尾（`str()` 不改变这一点）。

### 10.5 用 `peek` 处理可选结构（P49）

```cpp
void read_time(const std::string &line, int &hours, int &minutes) {
    std::istringstream instr(line);
    instr >> hours;
    minutes = 0;
    if (instr.peek() == ':') {     // 先看，再决定吃不吃
        instr.get();               // 吃掉冒号（无参 get 丢弃 1 个字符）
        instr >> minutes;
    }
    std::string suffix;
    instr >> suffix;
    if (suffix == "pm") hours += 12;
}
```

实测：`"21:30"→21:30`、`"9:30 am"→9:30`、`"11 pm"→23:0`、`"12 pm"→24:0`。**最后一行是边界问题**：12 小时制里 `12 pm` 应是 12 点，`hours+12` 会变 24（讲义公式未处理，记入 §14 清单）。

### 10.6 生成字符串

```cpp
std::ostringstream os;
os << day << " " << month << ", " << year;
std::string s = os.str();      // 取内容
```

`<<` 的写法与 `cout` 完全一致（`setw`/`fixed` 等都能用）。

### 10.7 现代替代 `[Supplement]`

| 需求 | 推荐 |
| --- | --- |
| 单个数 ↔ 串 | `std::to_string(n)` / `std::stoi(s)`（`stoi` 失败抛 `std::invalid_argument`，实测 `stoi("abc")` 抛、`stoi("12abc")==12`） |
| 带格式的串 | `std::format`（§9.7） |
| 高性能 | `std::from_chars` / `to_chars` |
| 一行多字段解析 | `istringstream`（本讲最常用） |

---

## 11. 二进制文件

### 11.1 文本 vs 二进制：同一个整数

```
文本写 12345678 (8 字节): 31 32 33 34 35 36 37 38     （字符 '1'…'8'）
二进制写 12345678 (4 字节): 4e 61 bc 00               （小端序 0x00BC614E）
```

文本可读、可移植、跨机器通用，但要处理格式（`3600` vs `3.6e+3`）；二进制紧凑、快，但依赖字节序/类型大小/padding，**默认不可移植**。P50 的术语：serialization / deserialization。

### 11.2 `reinterpret_cast<char*>`：换类型标签，不换地址

- `&x` 的类型是 `int*`；`read`/`write` 要 `char*`。
- `reinterpret_cast<char*>(&x)`：地址不变，只把"怎么解释这块内存"从 `int` 换成字节。官方定义："Converts between types by reinterpreting the underlying bit pattern"；指针转换"the value of the pointer does not change"。

```cpp
int x = 12345678;
int *pi = &x;
char *pc = reinterpret_cast<char *>(&x);
// 实测：两个指针值相同；pc[0..3] = 4e 61 bc 00
```

对比 `static_cast<int>(3.9)`：那是**值转换**（数据变了）；`reinterpret_cast` 是**指针重解释**（数据没变，只是按字节看）。

### 11.3 `read` / `write`

```cpp
std::istream& read(char* s, std::streamsize n);          // 读 n 字节到 s
std::ostream& write(const char* s, std::streamsize n);   // 把 s 的 n 字节写出
```

官方语义：`read` 存字符到连续位置，直到读满 `count` 或遇到 EOF（这时 `setstate(failbit|eofbit)`），实际读到的字节数用 `gcount()`；`write` 插入 `count` 个字符，失败置 `badbit`（注意 `write` 失败不置 failbit）。

```cpp
std::ofstream out("data.bin", std::ios::out | std::ios::binary);
int x = 3; double pi = 3.14; char s[20] = "Hello World!";
out.write(reinterpret_cast<const char*>(&x), sizeof x);
out.write(reinterpret_cast<const char*>(&pi), sizeof pi);
out.write(s, sizeof s);

std::ifstream in("data.bin", std::ios::in | std::ios::binary);
int x2 = 0; double pi2 = 0; char s2[20] = {0};
in.read(reinterpret_cast<char*>(&x2), sizeof x2);
in.read(reinterpret_cast<char*>(&pi2), sizeof pi2);
in.read(s2, 20);   // x=3 pi=3.14 s=[Hello World!]
```

规则：**读的类型/大小必须与写完全一致**；必须开 `ios::binary`（否则文本模式会改 `\n`）。

### 11.4 二进制里存 string 与存对象

`std::string` 的对象里没有字符（字符在堆上），不能 `write(&str, sizeof str)`。两种解法：

**① 先写长度，再写内容（通用）**

```cpp
std::size_t len = str.size();
out.write(reinterpret_cast<const char*>(&len), sizeof len);
out.write(str.data(), static_cast<std::streamsize>(len));
// 读：先读 len，再 std::string back(len, '\0'); in.read(&back[0], len);
```

**② P52 的 trick**：`out.write(str.c_str(), str.size() + 1);` 再 `std::getline(in, str, '\0');`（利用 `c_str()` 末尾的 `'\0'`；只适合不含 `'\0'` 的文本）。

**POD 类可以直接整块读写**，但会把**对齐填充**也写进去：

```cpp
struct MyClass { int x; double y; char buf[15]; };
// sizeof(MyClass) == 32（4 + 4 padding + 8 + 15 + 1 padding）
out.write(reinterpret_cast<const char*>(&obj), sizeof(MyClass));
```

实测读回 `r1={1,3.14,Hello}`、`r2={2,2.71,World}`。含指针、`std::string`、虚函数的类**不能**这样存。

`[Supplement]` 三个跨平台坑：字节序、`sizeof` 差异（Windows 的 `long` 是 4）、padding。要可移植就写文本或显式序列化。

---

## 12. 随机访问

### 12.1 两个位置

- **get 位置**：下一次读从哪开始；**put 位置**：下一次写往哪写。
- `read`/`write` 都从当前位置开始，做完位置前移。
- **写在中间 = 覆盖**（文件不变长）；**写在末尾 = 追加**（变长）。

### 12.2 API

```cpp
std::ostream& seekp(std::streampos pos, std::ios_base::seekdir dir);  // 移动写位置
std::istream& seekg(std::streampos pos, std::ios_base::seekdir dir);  // 移动读位置
std::streampos tellp();   // 查写位置
std::streampos tellg();   // 查读位置
// dir: ios::beg（文件头）/ ios::cur（当前）/ ios::end（文件尾）
```

`tellg()`/`tellp()` 失败时返回 `-1`（例如状态位已脏）。

### 12.3 `fstream` 的两个位置共享，`stringstream` 的分开

实测：

```
fstream:      刚打开 0,0 → 写 5 字节 5,5 → 读 3 字节 8,8      （tellg == tellp）
stringstream: 写 10 字节 0,10 → seekg(3) 3,10 → 写 5 字节 3,15 （读/写位置独立）
```

### 12.4 四个例子的数据（P57–P60）

统一流程：建 10 字节内容 → 重新打开 → 打印 `tellg, tellp` → 写/读 → 再看最终内容。

| 打开方式 | 打开后 | 写 `"ABCDE"` 后 | 读 3 字节后 | 最终内容 |
| --- | --- | --- | --- | --- |
| `in|out` | `0, 0` | `5, 5` | `8, 8` | `ABCDE678ABCDE` |
| `in|out|ate` | `10, 10` | `15, 15` | `-1, -1`（失败） | `1234567890ABCDE` |
| `in|out` + `seekg(2)` | `2, 2` | `7, 7` | `10, 10`（读到 `890`） | `12ABCDE890ABCDE` |
| `stringstream` | `0, 10` | `3, 15` | — | `1234567890ABABCDE` |

**P58 的关键现象**：`ate` 打开后写成功（追加），但读已在 EOF → `read` 失败、`failbit` 置位 → **后面那句写完全无效**（最终内容只有第一次追加的 `ABCDE`）。失败是粘的，要继续先 `clear()`。

**P60 的关键现象**：`stringstream` 的 `seekp(-3, ios::end)` 只动写位置；第二次写把末尾 `CDE` 换成 `ABC` 再接 `DE`。

### 12.5 坑

1. 二进制/随机访问必须带 `ios::binary`（否则文本模式翻译换行，字节定位错位）。
2. 读写类型/大小必须成对。
3. 写只覆盖不插入；中间插入只能整体重写。
4. `read` 到末尾置 `failbit|eofbit`，用 `gcount()` 查真读到的字节数。
5. 写后另一处要读，先 `flush()`/`close()`。
6. `app` ≠ `ate`；随机改写用 `in|out`。
7. `[Supplement]` 标准要求同一文件流在"写后读/读后写"之间做一次定位或 flush（否则行为未定义）；例子在 libstdc++ 上没报错，但按标准写更稳。

---

## 13. 命令行参数

### 13.1 模型

```cpp
int main(int argc, char *argv[]) {   // 等价 char** argv
    // argc ≥ 1，含程序名
    // argv[0]：程序名（或启动时用的路径）
    // argv[1..argc-1]：用户参数
    // argv[argc] == nullptr（标准保证）
}
```

实测 `.\b13_argv.exe -o 1 -p 3`：

```
argc = 5
argv[0] = "D:\...\b13_argv.exe"
argv[1] = "-o"
argv[2] = "1"
argv[3] = "-p"
argv[4] = "3"
argv[argc] 是空指针吗: 1
```

不带参数时 `argc = 1`。参数切分由 shell 完成：`./prog "hello world"` 是一个参数。

### 13.2 解析：全是字符串，数字自己转

```cpp
int sum = 0;
for (int i = 1; i < argc; ++i) {
    std::istringstream ss(argv[i]);
    int v = 0;
    ss >> v;
    if (!ss.fail()) sum += v;
    else std::cerr << "跳过非数字参数: " << argv[i] << '\n';
}
```

实测：`2 3` → `5`；`1 2 3 4 5` → `15`；`1 abc 2` → 打印跳过提示、得 `3`。

### 13.3 选项 + 位置参数的骨架

```cpp
int repeat = 1;
bool verbose = false;
std::string name;
for (int i = 1; i < argc; ++i) {
    std::string arg = argv[i];
    if (arg == "-n") {
        if (i + 1 < argc) {                       // 越界检查
            std::istringstream ss(argv[++i]);     // ++i 吃掉选项值
            if (!(ss >> repeat)) { std::cerr << "-n 需要一个整数\n"; return 1; }
        } else { std::cerr << "-n 缺参数\n"; return 1; }
    } else if (arg == "-v") {
        verbose = true;
    } else if (!arg.empty() && arg[0] == '-') {
        std::cerr << "未知选项: " << arg << '\n';
        return 1;
    } else {
        name = arg;
    }
}
```

实测：`-n 3 -v alice` → `repeat=3 verbose=true name=[alice]`；`-n` 缺值 → 报错、返回码 1；`-x foo` → 未知选项、返回码 1。

### 13.4 坑

- `argc` 至少 1，检查写成 `if (argc < 2)`。
- `argv[argc]` 只能判空，不能解引用。
- 参数不校验就等于不设防；`++i` 与 `i+1 < argc` 缺一不可。
- 改 `argv[i]` 内容可以，但不能让它变长。
- `[Note]` IDE（VS）里在项目属性 → Debugging → Command Arguments 填参数；或直接在 exe 目录开终端运行。

---

## 14. 讲义笔误与边界清单（本讲）

| # | 位置 | 问题 | 处理 |
| --- | --- | --- | --- |
| 1 | P17 | `std::min(start + size, src.size())` 的 `int` 与 `size_t` 推导冲突，**按讲义原样编译不过** | 显式 `static_cast<std::size_t>`；本机实测报错原文见 §3.5 |
| 2 | P25 | `output_file << n << "" << x;` 的 `""` 应为 `" "`，否则 `12` 与 `4.5` 拼成 `124.5`（再按 int 读只得 124） | 按 `" "` 理解 |
| 3 | P49 | `if (suffix == "pm") hours += 12;` 对 `12 pm` 得 24 点（12 小时制边界） | 正确应为 `hours % 12 + 12`；本讲只要求知道有边界 |
| 4 | P46 | `%5d: int with width 5, left padding with 0` 描述不准确：`%5d` 是空格填充，`%05d` 才是补零（实测 `%5d`→   `42`、`%05d`→`00042`） | 以实测为准 |
| 5 | P23 | 题目要求 `get(ch2)` 成功，隐含前提是 `test.txt` 有第二行；单行文件时 `getline` 撞 EOF，后续失败（实测 `eof=1 fail=0`，紧接着 `get()` 失败） | 笔记按"两行"理解题意 |

其他边界结论（实测）：

- `substr(pos>size())` 抛 `out_of_range`；`pos==size()` 返回空串。
- `find("")`（标准库）返回 `pos`；`find_first_of("")` 返回 `npos`。
- 流不可拷贝，按值传参编译失败。
- 字符串流复用时 `str()` 重置读位置、`clear()` 清状态；`eofbit` 亮时 `tellg()` 为 `-1`。
- 解析失败（`>> int` 遇非数字）会把目标变量**置 0**（C++11 起）。
- 文本模式写 `'\n'` 在 Windows 落盘为 `\r\n`；`endl` 立刻 flush，裸 `'\n'` 不会。
- `out|ate` 仍会截断文件（fopen 模式由 `mode & ~ate` 决定）。
- `std::format` 的 `%` 百分比类型在本机 libstdc++ 16.2 不可用。

---

## 15. 考场速查

| 主题 | 考法 | 陷阱 |
| --- | --- | --- |
| string 构造/字面量 | 判断类型、`sizeof` / `size()` | 字面量是 `const char[N]`，N 含 `'\0'` |
| `substr` | 写一段截取、求输出 | 第二参是长度；越界抛异常 |
| `+` 拼接 | 判断哪句编译不过 | 两个字面量不能相加 |
| `compare` | 判断返回值含义 | 只保证符号，别和 `-1` 绑 |
| `find` / `find_first_of` | 写查找循环、预测输出 | `npos` 判空、`found+1` 推进、`find` 与 `find_first_of` 语义不同 |
| `replace` | 预测替换结果 | `len` 是旧内容长度；返回 `string&` |
| 手写 find | 写函数 | `size_t` 减法下溢；`src.size()<pattern.size()` 守卫 |
| string 作参数 | 判断能否传 | `const char*` 收不了 `string`，要 `c_str()` |
| `c_str` | 判断是否悬空 | 修改 string 后旧指针失效（UB） |
| `string_view` | 判断行为 | 不拥有内存、不保证 `'\0'`、按字节比 |
| 文件读法 | 预测变量内容 | `>>` 跳空白留分隔符；`getline` 吃 `\n` 不跳空白 |
| 混用 | 预测读到什么 | `>>` 后的 `\n` 被 `getline` 吃掉，要 `ignore()` |
| 打开模式 | 判断文件是否清空/创建 | `out` 隐含 trunc；`fstream` 默认不创建不截断；`app` 写末尾；`ate` 只定位且不阻止 trunc |
| 状态位 | 给 `is_open/good/bad/fail/eof` 组合 | 打开失败 `00010`；重复 open `10010`；EOF 时 `eof+fail`；失败后后续操作静默无效 |
| `operator bool` | 判断循环 | 只等于 `!fail()`，不区分原因 |
| 先写后读 | 判断读不到的原因 | 没 close/flush；`ofstream` 一构造就清空 |
| 流继承 | 参数类型选择 | 用 `istream&`/`ostream&`；流不可拷贝 |
| `operator<<` | 判断链式为何失败 | 必须返回 `ostream&` |
| 格式化 | 预测输出 | `setw` 一次性；`precision` 两种含义；`hex` 粘性；`%s` 要 `char*` |
| stringstream | 写转换/解析 | `>>` 只解析前缀；失败置 0；`str()` 重置读位置但要 `clear()` |
| 二进制 | 判断字节数/可移植性 | `sizeof` 含 padding；类型大小必须成对；字节序 |
| 随机访问 | 预测 `tellg/tellp` 与内容 | `fstream` 两位置共享；`stringstream` 分离；失败传染 |
| 命令行 | 预测 `argc/argv` | `argv[0]` 是程序名；参数全是字符串；越界检查 |

### 考试信息

- 期中（已考）：Lec01–Lec07，纸笔卷，25%，可带 A4 双面小抄。
- 期末：占 45%，syllabus 说是**机考**；范围与形式待老师通知（本讲 Lec08 属于期末范围，具体以通知为准）。