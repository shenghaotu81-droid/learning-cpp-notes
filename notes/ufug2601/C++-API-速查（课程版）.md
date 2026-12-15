---
layout: default
title: C++ API 速查（课程版）
nav_order: 5
---

# C++ API 速查（课程版）

本页按**头文件**分类，标题即库名（省略尖括号）。每条只列常用签名、一句话语义和关键坑；完整讲解见对应 Lec 笔记。只收课程涉及接口，不追求标准库全集。

## basics

头文件：`<cstddef>`、`<limits>`、`<type_traits>`

- `sizeof(T)` / `sizeof expr` — 编译期字节数；数组名得到整个数组大小，指针得到指针大小。
- `static_cast<T>(expr)` — 显式类型转换；算术转换、`void*` 转回、向上转型；不做运行时检查。
- `const T` — 只读对象；`constexpr` 表示编译期常量。
- `auto` — 自动推导类型；会丢掉顶层 `const` 和引用，避免拷贝用 `const auto&`。
- `enum class E : int { A, B };` — 作用域枚举；使用 `E::A`，不能隐式转 int。
- `using alias = type;` / `typedef type alias;` — 类型别名。
- `std::size_t` — 无符号大小类型；`<cstddef>`。
- `std::nullptr_t` — `nullptr` 的类型；`<cstddef>`。
- `std::numeric_limits<T>::max()` / `min()` / `lowest()` — `<limits>`；`min()` 对浮点是最小正数，不是最小负数。
- `std::is_same<T, U>::value` — `<type_traits>`；编译期判断两类型是否相同。

## iostream

头文件：`<iostream>`

- `std::cin >> x` — 按类型读取，自动跳过前导空白；类型不匹配或 EOF 时失败。
- `std::cout << x` — 按类型输出；不自动加换行。
- `std::cerr << x` — 无缓冲错误输出。
- `std::getline(std::istream&, std::string&)` — 读一整行，保留空格，丢弃换行；`getline(is, s, delim)` 可自定义分隔符。
- `std::ws` — 吞掉前导空白，常放在 `getline` 前清掉上一行残留换行。
- `std::endl` — 输出换行并 flush；普通换行用 `'\n'` 即可。
- `std::cin.ignore(n, delim)` — 跳过最多 n 个字符，直到 delim；清行尾常用 `ignore(max, '\n')`。
- `std::cin.clear()` / `eof()` / `fail()` / `good()` — 清状态、检查 EOF/失败/正常。
- `std::cin.get()` / `get(char&)` / `peek()` / `putback(ch)` — 读取单字符、查看下一个字符、放回字符。
- `std::cin.read(char* s, std::streamsize n)` / `std::cout.write(const char* s, std::streamsize n)` — 无格式二进制读写。

## iomanip

头文件：`<iomanip>`

- `std::fixed` / `std::scientific` — 固定/科学计数输出。
- `std::setprecision(n)` — 精度；在 `fixed` 下表示小数位，默认表示有效数字。
- `std::setw(n)` — 下一次输出的字段宽度；只对下一次有效。
- `std::setfill(c)` — 填充字符；常与 `setw` 搭配。
- `std::left` / `std::right` — 字段左/右对齐。
- `std::boolalpha` / `std::noboolalpha` — 布尔输出为 `true/false` 或 `1/0`。
- `std::hex` / `std::dec` / `std::oct` — 十六/十/八进制输出。
- `std::showbase` / `std::noshowbase` — 是否显示进制前缀（`0x`、`0`）。
- `std::setbase(int base)` — 设置进制（8/10/16，其他值恢复默认）。

## format

头文件：`<format>`（C++20；本课程环境为 C++17，libstdc++ 可能不支持）

- `std::format("{}", value)` — 类型安全的格式化字符串；返回 `std::string`。
- `std::format_to(OutputIt out, "{}", value)` — 格式化写入输出迭代器。
- `std::formatted_size("{}", value)` — 计算格式化后的长度。
- 格式说明符：`{:d}`、`{:x}`、`{:.2f}`、`{:>10}` 等；具体支持取决于标准库版本。

## sstream

头文件：`<sstream>`

- `std::istringstream iss(str)` — 把字符串当输入流；`iss >> x` 逐个解析。
- `std::ostringstream oss` — 把输出写进字符串；`oss.str()` 取结果。
- `std::stringstream ss` — 同时支持读写。
- `void str(const string& s)` / `string str() const` — 重设/取出内部字符串。
- `void clear()` — 清除流状态；复用 stringstream 时常配合 `str("")`。

## fstream

头文件：`<fstream>`

- `std::ifstream in("file.txt");` / `std::ofstream out("file.txt");` / `std::fstream io("file.txt");` — 输入/输出/读写文件流。
- `void open(const char* filename, ios_base::openmode mode)` / `void close()` / `bool is_open() const` — 打开/关闭/检查。
- 打开模式：`std::ios::in`、`out`、`app`、`trunc`、`binary`；`out` 默认截断，追加用 `app`。
- `in >> x` / `out << x` — 格式化读写；`std::getline(in, line)` — 读整行。
- `bool good() const` / `eof() const` / `fail() const` / `bad() const` / `void clear()` — 流状态检查与清除。
- `istream& seekg(pos_type pos)` / `pos_type tellg()` / `ostream& seekp(pos_type pos)` / `pos_type tellp()` — 定位/获取位置。
- `istream& seekg(pos_type pos, seekdir dir)` — `dir` 可取 `std::ios_base::beg`、`cur`、`end`。
- `istream& read(char* s, streamsize n)` / `ostream& write(const char* s, streamsize n)` — 二进制读写，配合 `std::ios::binary`。
- `std::streampos` / `std::streamoff` — 文件位置/偏移类型。
- 文件打开失败后流状态为 fail；使用前检查 `is_open()` 或 `if (!in)`。

## charconv

头文件：`<charconv>`（C++17）

- `std::from_chars(const char* first, const char* last, T& value)` — 无本地化、无异常的数值解析；返回 `std::from_chars_result`。
- `std::from_chars_result` — 包含 `ptr`（停止位置）和 `ec`（错误码）。
- `std::to_chars(char* first, char* last, T value)` — 数值转字符；返回 `std::to_chars_result`。
- 不支持浮点的实现/版本要注意；整数解析最常用。

## string

头文件：`<string>`、`<string_view>`

- `std::string s;` / `std::string s("abc");` / `std::string s(n, ch);` / `std::string s(other);` — 构造。
- `size_type size() const noexcept` / `size_type length() const noexcept` — 字符数；两者等价。
- `bool empty() const noexcept` — 是否为空。
- `size_type capacity() const noexcept` / `void reserve(size_type n)` / `void shrink_to_fit()` — 容量相关；`reserve` 只改容量。
- `void resize(size_type n)` / `void resize(size_type n, char ch)` — 改变长度；变长补默认字符/指定字符。
- `reference operator[](size_type pos)` / `reference at(size_type pos)` — 下标/带检查访问；`at` 越界抛 `out_of_range`。
- `reference front()` / `reference back()` — 首/尾字符；空串调用是未定义行为。
- `const char* c_str() const noexcept` / `const char* data() const noexcept` — C 风格视图；生命周期跟随原 string。
- `size_type find(const string& str, size_type pos = 0) const noexcept` / `find(char ch, size_type pos = 0)` — 查找；找不到返回 `string::npos`。
- `size_type rfind(...)` / `find_first_of(...)` / `find_last_of(...)` / `find_first_not_of(...)` — 反向/字符集合查找。
- `string substr(size_type pos = 0, size_type count = npos) const` — 取子串；`pos > size()` 抛 `out_of_range`。
- `int compare(const string& str) const noexcept` — 字典序比较，返回负/零/正。
- `string& append(const string& str)` / `string& operator+=(const string& str)` / `void push_back(char ch)` / `void pop_back()` — 追加/尾插/尾删。
- `string& insert(size_type pos, const string& str)` / `string& erase(size_type pos = 0, size_type count = npos)` / `string& replace(size_type pos, size_type count, const string& str)` — 插入/删除/替换。
- `string& assign(const string& str)` / `void swap(string& other)` — 重新赋值/交换。
- `string operator+(const string& lhs, const string& rhs)` / `==`、`!=`、`<`、`<=`、`>`、`>=` — 拼接与字典序比较。
- `int stoi(const string& str, size_t* pos = nullptr, int base = 10)` / `long stol(...)` / `double stod(...)` — 字符串转数值；非法输入抛异常。
- `std::string to_string(int/long/long long/float/double)` — 数值转字符串。
- `std::string_view sv(s)` — C++17 只读视图；不拥有内存，原 string 销毁后失效；`sv.substr()` 仍返回 view。

## vector

头文件：`<vector>`

- `std::vector<T> v;` / `std::vector<T> v(n);` / `std::vector<T> v(n, value);` / `std::vector<T> v{...};` / `std::vector<T> v(other);` — 构造。
- `size_type size() const noexcept` / `size_type capacity() const noexcept` / `bool empty() const noexcept` — 元素数/容量/判空。
- `void reserve(size_type n)` — 只预留容量，不改变元素个数。
- `void resize(size_type count)` / `void resize(size_type count, const T& value)` — 改变元素个数；变大时补默认值/指定值。
- `void shrink_to_fit()` — 请求释放多余容量，不保证一定生效。
- `reference operator[](size_type pos)` / `reference at(size_type pos)` — 下标/带检查访问；`operator[]` 不检查越界。
- `reference front()` / `reference back()` / `T* data()` — 首/尾/底层数组指针。
- `void push_back(const T& value)` / `void push_back(T&& value)` / `template<class... Args> reference emplace_back(Args&&... args)` — 尾部插入/原地构造。
- `void pop_back()` — 删除尾部；空容器调用是未定义行为。
- `iterator insert(const_iterator pos, const T& value)` / `iterator emplace(const_iterator pos, Args&&... args)` / `iterator erase(const_iterator pos)` / `iterator erase(const_iterator first, const_iterator last)` — 中间插入/删除，可能移动后续元素。
- `void clear() noexcept` — 清空元素，容量通常不变。
- `void assign(size_type count, const T& value)` / `void assign(InputIt first, InputIt last)` — 重新赋值。
- `void swap(std::vector& other) noexcept` — 交换两个 vector。
- `iterator begin()` / `iterator end()` / `const_iterator cbegin() const` / `const_iterator cend() const` — 迭代器区间。
- 扩容会使指针/引用/迭代器失效；`reserve` 可减少扩容。

## array

头文件：`<array>`

- `std::array<T, N> a{};` — 固定大小数组；大小是编译期常量。
- `size_type size() const noexcept` / `bool empty() const noexcept` — 元素数/判空。
- `reference operator[](size_type pos)` / `reference at(size_type pos)` — 下标/带检查访问。
- `reference front()` / `reference back()` / `T* data()` — 首/尾/底层数组指针。
- `void fill(const T& value)` — 全部填同一个值。
- `iterator begin()` / `end()` — 迭代器区间。

## deque

头文件：`<deque>`

- `std::deque<T> d;` — 双端队列；头尾插入删除都快。
- `void push_front(const T& value)` / `void push_back(const T& value)` / `void pop_front()` / `void pop_back()` — 头尾增删。
- `reference front()` / `reference back()` — 首/尾元素。
- `reference operator[](size_type pos)` / `reference at(size_type pos)` — 随机访问。
- `iterator insert(const_iterator pos, const T& value)` / `iterator erase(const_iterator pos)` — 中间插入/删除。
- `size_type size()` / `bool empty()` / `void clear()` — 大小/判空/清空。

## list

头文件：`<list>`

- `std::list<T> l;` — 双向链表；插入删除不使其他迭代器失效。
- `void push_front(const T& value)` / `void push_back(const T& value)` / `void pop_front()` / `void pop_back()` — 头尾增删。
- `iterator insert(const_iterator pos, const T& value)` / `iterator erase(const_iterator pos)` — 插入/删除。
- `void sort()` / `void sort(Compare comp)` — 链表专用排序。
- `void remove(const T& value)` / `void remove_if(Pred p)` — 删除指定值/满足条件的元素。
- `void unique()` — 删除相邻重复。
- `void splice(const_iterator pos, list& other)` — 把另一个链表节点接过来，不拷贝。
- `void merge(list& other)` / `void reverse()` — 合并有序链表/反转。

## forward_list

头文件：`<forward_list>`

- `std::forward_list<T> fl;` — 单向链表；只支持前向迭代。
- `iterator before_begin()` — 首元素前的位置；插入/删除常用。
- `iterator insert_after(const_iterator pos, const T& value)` / `iterator erase_after(const_iterator pos)` — 在 pos 后插入/删除。
- `void push_front(const T& value)` / `void pop_front()` — 头部增删。
- `void sort()` / `void remove(const T& value)` / `void reverse()` — 排序/删除/反转。

## stack

头文件：`<stack>`

- `std::stack<T> s;` — 后进先出；底层默认 `deque`。
- `void push(const T& value)` / `void pop()` / `reference top()` — 入栈/出栈/栈顶。
- `bool empty() const` / `size_type size() const` — 判空/大小。
- 不支持迭代器和随机访问；`pop()` 不返回元素。

## queue

头文件：`<queue>`

- `std::queue<T> q;` — 先进先出；底层默认 `deque`。
- `void push(const T& value)` / `void pop()` — 入队/出队。
- `reference front()` / `reference back()` — 队首/队尾。
- `bool empty() const` / `size_type size() const` — 判空/大小。
- `std::priority_queue<T> pq;` — 默认大顶堆；`push/pop/top/empty/size`。
- `std::priority_queue<T, std::vector<T>, std::greater<T>> pq;` — 小顶堆；自定义比较器需满足严格弱序。

## set

头文件：`<set>`

- `std::set<T> s;` / `std::multiset<T> ms;` — 有序集合；`set` 键唯一，`multiset` 允许重复。
- `pair<iterator, bool> insert(const value_type& value)` / `template<class... Args> pair<iterator,bool> emplace(Args&&... args)` — 插入。
- `iterator erase(const_iterator pos)` / `size_type erase(const key_type& key)` — 按位置/键删除。
- `iterator find(const key_type& key)` — 找到返回迭代器，否则 `end()`。
- `size_type count(const key_type& key) const` — 键出现次数；`set` 为 0/1。
- `iterator lower_bound(const key_type& key)` / `upper_bound(...)` / `pair<iterator, iterator> equal_range(...)` — 有序区间查找。
- `bool empty() const noexcept` / `size_type size() const noexcept` / `void clear() noexcept` — 判空/大小/清空。
- `iterator begin()` / `end()` — 按升序遍历。

## map

头文件：`<map>`

- `std::map<K, V> m;` / `std::multimap<K, V> mm;` — 有序键值容器；`map` 键唯一，`multimap` 允许重复。
- `V& operator[](const K& key)` — 键不存在时插入默认值；只想查询用 `find`。
- `V& at(const K& key)` — 不存在抛 `out_of_range`。
- `pair<iterator, bool> insert(const value_type& value)` / `template<class... Args> pair<iterator,bool> emplace(Args&&... args)` — 插入。
- `iterator find(const K& key)` / `size_type count(const K& key) const` — 查找/计数。
- `iterator erase(const_iterator pos)` / `size_type erase(const K& key)` — 删除。
- `iterator lower_bound(const K& key)` / `upper_bound(...)` / `equal_range(...)` — 有序查找。
- `bool empty() const` / `size_type size() const` / `void clear()` — 判空/大小/清空。
- `iterator begin()` / `end()` — 按键升序遍历；元素类型 `pair<const K, V>`。

## unordered

头文件：`<unordered_set>`、`<unordered_map>`

- `std::unordered_set<T>` / `std::unordered_map<K, V>` — 哈希容器；平均 `O(1)` 查找，最坏 `O(n)`。
- `insert` / `erase` / `find` / `count` — 与有序版本同名同义。
- `void reserve(size_type n)` / `float load_factor() const` / `void rehash(size_type n)` — 桶容量与负载因子。
- 自定义键类型需提供 `std::hash` 特化和 `operator==`；迭代顺序不保证。
- `std::hash<T>{}(value)` — 计算哈希值；`<functional>`。

## iterator

头文件：`<iterator>`

- `container.begin()` / `end()` / `cbegin()` / `cend()` / `rbegin()` / `rend()` — 迭代器区间；`c` 前缀返回 const 迭代器。
- `std::begin(c)` / `std::end(c)` — 对容器和原生数组都适用的自由函数。
- `std::back_inserter(c)` / `std::front_inserter(c)` / `std::inserter(c, pos)` — 插入迭代器；`back` 需要 `push_back`，`front` 需要 `push_front`。
- `std::distance(first, last)` / `std::advance(it, n)` / `std::next(it, n)` / `std::prev(it, n)` — 迭代器距离/前进/后移；`advance` 原地修改，`next/prev` 返回新迭代器。
- `std::ostream_iterator<T> out(os, sep)` — 输出迭代器；常与 `copy` 配合输出区间。
- `std::istream_iterator<T> in(is)` — 输入迭代器；读到 EOF 结束。

## algorithm

头文件：`<algorithm>`

- `template<class InputIt, class T> InputIt find(InputIt first, InputIt last, const T& value)` — 线性查找，返回首个匹配或 `last`。
- `template<class InputIt, class UnaryPred> InputIt find_if(InputIt first, InputIt last, UnaryPred p)` / `find_if_not(...)` — 按谓词查找。
- `template<class InputIt1, class InputIt2> InputIt1 find_first_of(...)` / `find_end(...)` / `search(...)` — 查找子序列/字符集合。
- `template<class ForwardIt> ForwardIt adjacent_find(ForwardIt first, ForwardIt last)` — 找第一对相邻相等元素。
- `template<class InputIt, class T> difference_type count(InputIt first, InputIt last, const T& value)` / `count_if(...)` — 计数。
- `template<class InputIt, class UnaryPred> bool all_of(...)` / `any_of(...)` / `none_of(...)` — 全满足/存在/全不满足。
- `template<class InputIt, class UnaryFunction> UnaryFunction for_each(...)` — 对每个元素调用函数。
- `template<class InputIt, class OutputIt> OutputIt copy(InputIt first, InputIt last, OutputIt d_first)` / `copy_if(...)` — 复制区间。
- `template<class ForwardIt, class T> void fill(ForwardIt first, ForwardIt last, const T& value)` / `fill_n(OutputIt first, Size n, const T& value)` — 填充。
- `template<class ForwardIt, class T> void replace(ForwardIt first, ForwardIt last, const T& old_value, const T& new_value)` / `replace_if(...)` / `replace_copy(...)` / `replace_copy_if(...)` — 替换/替换并复制。
- `template<class InputIt, class OutputIt, class UnaryOperation> OutputIt transform(...)` — 逐元素变换。
- `template<class RandomIt> void sort(RandomIt first, RandomIt last)` / `sort(first, last, comp)` — 排序，平均 `O(n log n)`。
- `template<class RandomIt> void stable_sort(...)` — 稳定排序。
- `template<class RandomIt> void partial_sort(first, middle, last)` — 只保证前 `middle-first` 个有序。
- `template<class RandomIt> void nth_element(first, nth, last)` — 使 `nth` 位置为第 n 小，左侧不大于它。
- `template<class BidirIt> void reverse(BidirIt first, BidirIt last)` — 反转区间。
- `template<class ForwardIt, class UnaryPred> ForwardIt partition(ForwardIt first, ForwardIt last, UnaryPred p)` — 按谓词分区，不保证稳定。
- `template<class ForwardIt> ForwardIt unique(ForwardIt first, ForwardIt last)` — 只删除相邻重复；通常先 `sort`。
- `template<class ForwardIt, class T> ForwardIt remove(ForwardIt first, ForwardIt last, const T& value)` / `remove_if(...)` — 把不删除的元素前移，返回新逻辑尾；不改变容器大小。
- `std::erase_if(container, pred)` — C++20；由各容器头文件提供，删除满足条件的元素并返回删除个数；C++17 用 erase-remove。
- `template<class ForwardIt, class T> ForwardIt lower_bound(ForwardIt first, ForwardIt last, const T& value)` — 已排序区间第一个 `>= value` 的位置。
- `template<class ForwardIt, class T> ForwardIt upper_bound(...)` — 第一个 `> value` 的位置。
- `template<class ForwardIt, class T> pair<ForwardIt,ForwardIt> equal_range(...)` — 等价区间。
- `template<class ForwardIt> ForwardIt max_element(ForwardIt first, ForwardIt last)` / `min_element(...)` — 最大/最小元素位置。
- `std::min(a, b)` / `std::max(a, b)` / `std::min({a,b,c})` — 两值/初始化列表的最值；参数类型必须一致。
- `template<class InputIt1, class InputIt2> bool equal(...)` — 两区间逐元素相等。
- erase-remove 惯用法：`v.erase(std::remove(v.begin(), v.end(), value), v.end());`。

## numeric

头文件：`<numeric>`

- `template<class InputIt, class T> T accumulate(InputIt first, InputIt last, T init)` — 求和/累积；可传自定义操作。
- `template<class ForwardIt, class T> void iota(ForwardIt first, ForwardIt last, T value)` — 连续填充递增序列。
- `template<class InputIt, class OutputIt> OutputIt partial_sum(InputIt first, InputIt last, OutputIt d_first)` — 前缀和。

## functional

头文件：`<functional>`

- `std::greater<T>` / `std::less<T>` / `std::equal_to<T>` — 比较器/相等谓词。
- `std::function<ReturnType(Args...)>` — 通用可调用对象包装；可存函数、lambda、函数对象。
- `std::bind(f, args...)` / `std::placeholders::_1`、`_2`… — 绑定部分参数，生成新可调用对象。
- `std::hash<T>{}(value)` — 哈希函数对象。
- `std::ref(x)` / `std::cref(x)` — 让 `bind`/`function` 按引用保存对象。

## memory

头文件：`<memory>`

- `std::unique_ptr<T> p(new T(args...));` / `std::make_unique<T>(args...)` — 独占所有权；move-only，不能拷贝。
- `p.get()` / `p.reset()` / `p.release()` — 取裸指针/替换管理对象/放弃所有权并返回裸指针。
- `std::shared_ptr<T> p = std::make_shared<T>(args...);` — 共享所有权；拷贝增加引用计数；`use_count()` 查看当前计数。
- `std::weak_ptr<T>` — 不增加引用计数的弱引用；`lock()` 提升为 `shared_ptr`。
- `std::dynamic_pointer_cast<T>(sp)` / `std::static_pointer_cast<T>(sp)` / `std::const_pointer_cast<T>(sp)` — 智能指针类型转换；`dynamic` 失败返回空指针。
- `std::bad_alloc` — `new` 失败抛出的异常；`<new>`。

## utility

头文件：`<utility>`

- `std::pair<A, B>` / `std::make_pair(a, b)` — 两个值的组合；`.first` / `.second`。
- `std::move(x)` — 转为右值，触发移动构造/移动赋值；被移动对象仍有效，但值未指定。
- `std::forward<T>(x)` — 模板中的完美转发，保持实参的值类别。
- `std::swap(a, b)` — 交换两个同类型对象。
- `std::exchange(obj, new_value)` — 用新值替换并返回旧值（C++14）。
- `std::rel_ops` — 用 `==`/`<` 自动生成其他比较运算符的命名空间（了解即可）。

## cmath

头文件：`<cmath>`

- `std::abs(x)` / `std::fabs(x)` — 绝对值；整数/浮点重载。
- `std::sqrt(x)` / `std::pow(x, y)` — 平方根/幂。
- `std::ceil(x)` / `std::floor(x)` / `std::round(x)` — 向上/向下/四舍五入取整。
- `std::trunc(x)` — 向零截断。
- `std::fmod(x, y)` — 浮点取余。

## cstdlib

头文件：`<cstdlib>`

- `std::rand()` / `std::srand(unsigned seed)` — C 随机数；质量有限。
- `std::abs(int)` / `std::labs(long)` — 整数绝对值。
- `std::malloc(size_t)` / `std::free(void*)` — C 动态内存；C++ 中优先 `new/delete`。
- `std::atoi(const char*)` / `std::atof(const char*)` — C 风格字符串转数值；错误处理弱。

## cctype

头文件：`<cctype>`

- `std::isspace(int ch)` / `std::isdigit(int ch)` / `std::isalpha(int ch)` / `std::isalnum(int ch)` — 字符分类；参数用 `unsigned char` 或 EOF。
- `std::tolower(int ch)` / `std::toupper(int ch)` — 大小写转换。

## cstring

头文件：`<cstring>`

- `std::strlen(const char*)` — 字符串长度，不含 `'\0'`。
- `std::strcmp(const char*, const char*)` — 字典序比较，返回负/零/正。
- `std::strcpy(char* dest, const char* src)` / `std::strncpy(...)` — 复制字符串；注意目标缓冲区大小。
- `std::strcat(char* dest, const char* src)` — 拼接字符串。
- `std::memset(void* dest, int ch, size_t count)` / `std::memcpy(void* dest, const void* src, size_t count)` — 按字节填充/复制。

## cstdio

头文件：`<cstdio>`

- `std::printf(const char* format, ...)` / `std::scanf(const char* format, ...)` — C 风格格式化 I/O；类型必须与格式串匹配。
- `std::fopen(const char* filename, const char* mode)` / `std::fclose(FILE*)` — 打开/关闭 C 文件。
- `std::fgets(char* s, int n, FILE*)` / `std::fputs(const char* s, FILE*)` — C 风格读写一行/写字符串。
- `std::FILE` / `stdout` / `stdin` / `stderr` — C 流类型与标准流。

## tuple

头文件：`<tuple>`

- `std::tuple<A, B, ...>` / `std::make_tuple(...)` — 多个异类型值的组合。
- `std::get<i>(t)` / `std::get<T>(t)` — 按下标/类型取元素。
- `std::tie(a, b, ...)` — 把变量绑定成 tuple，常用于解包。
- `std::tuple_size<T>::value` — 元组元素个数（编译期）。

## bitset

头文件：`<bitset>`

- `std::bitset<N> b;` / `std::bitset<N> b(0b1010);` — 固定长度位集。
- `bool operator[](size_t pos) const` / `reference operator[](size_t pos)` — 访问某一位。
- `size_t count() const` — 1 的个数。
- `bitset& set()` / `set(size_t pos, bool value)` / `reset()` / `flip()` — 置位/复位/翻转。
- `bool test(size_t pos) const` — 带检查访问。
- `std::string to_string() const` — 转二进制字符串。

## exception

头文件：`<exception>`

- `std::exception` — 标准异常基类；`what()` 返回描述。
- `std::terminate()` — 终止程序；未捕获异常、析构中抛异常等场景会调用。
- `std::current_exception()` / `std::rethrow_exception()` — 捕获/重新抛出当前异常（了解即可）。

## typeinfo

头文件：`<typeinfo>`

- `std::bad_cast` — `dynamic_cast` 到引用类型失败时抛出的异常。
- `std::type_info` / `typeid(expr)` — 运行时类型信息；对多态类型使用 `typeid` 才取动态类型。

## stdexcept

头文件：`<stdexcept>`

- `std::logic_error` / `std::runtime_error` — 逻辑错误/运行时错误基类。
- `std::invalid_argument` / `std::out_of_range` / `std::overflow_error` — 参数非法/越界/溢出。
- `const char* what() const noexcept` — 异常描述。

## new

头文件：`<new>`

- `new T` / `new T[n]` — 动态分配；失败默认抛 `std::bad_alloc`。
- `new (std::nothrow) T` — 失败返回 `nullptr`，不抛异常。
- `delete p` / `delete[] p` — 释放单个/数组；必须与 `new` 形式配对。
- `std::bad_alloc` — 内存分配失败异常。
- `std::nothrow` — 不抛异常的 `new` 标记。