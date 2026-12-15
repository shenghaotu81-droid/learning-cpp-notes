---
layout: default
title: Log Query System
nav_exclude: true
---

# Log Query System

难度：中等
知识点：字符串与流；解析；映射

## 题意

有 `N` 条系统日志，每行格式：

```
<timestamp> <user_id> <activity> [<bytes>] [<duration>]
```

- `timestamp` 格式固定为 `YYYY-MM-DD:hh:mm:ss`，零填充；
- `activity` 为 `LOGIN`、`UPLOAD` 或 `DOWNLOAD`；
- `LOGIN` 没有 `bytes` 和 `duration`；
- `UPLOAD`/`DOWNLOAD` 一定有 `bytes`，`duration` 可能缺省，缺省按 0。

日志按时间非降序给出。查询给出起始时间 `T` 和活动类型 `type`，只统计 `timestamp >= T` 且 `activity == type` 的日志，按 `user_id` 升序输出：

- `type` 为 `UPLOAD` 或 `DOWNLOAD`：`user_id count sum_bytes sum_duration`；
- `type` 为 `LOGIN`：`user_id count`；
- 没有匹配记录时输出 `No records found.`。

## 输入

第一行 `N`。

接下来 `N` 行日志。

最后一行：`T type`。

约束：`N ≤ 1000`，`1 ≤ user_id ≤ 9999`，`bytes`/`duration` 不超过 1,000,000。

## 输出

按 `user_id` 升序输出统计，或 `No records found.`。

## 样例

输入：

```
6
2025-10-25:10:00:00 1001 UPLOAD 120 30
2025-10-25:10:05:00 1001 UPLOAD 100 10
2025-10-25:10:10:00 1002 LOGIN
2025-10-25:10:10:00 1001 DOWNLOAD 200 40
2025-10-25:10:15:00 1003 UPLOAD 90 10
2025-10-25:10:20:00 1002 DOWNLOAD 150
2025-10-25:10:00:00 UPLOAD
```

输出：

```
1001 2 220 40
1003 1 90 10
```

## 思路

- `parse_log` 用 `istringstream` 依次读时间、用户、活动；非 `LOGIN` 再读 bytes，尝试读 duration，失败则置 0；
- `find_start` 线性扫描第一个 `timestamp >= T` 的下标（时间格式可直接字典序比较）；
- `print_report` 从 `start` 开始遍历，用 `map<int, ...>` 按用户聚合，最后按 key 升序输出。

## 标准答案（C++17）

```cpp
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>

struct LogEntry {
    std::string timestamp;
    int user_id;
    std::string activity;
    int bytes;
    int duration;
};

LogEntry parse_log(const std::string& line) {
    std::istringstream iss(line);
    LogEntry entry{};
    iss >> entry.timestamp >> entry.user_id >> entry.activity;
    entry.bytes = 0;
    entry.duration = 0;

    if (entry.activity != "LOGIN") {
        iss >> entry.bytes;
        if (!(iss >> entry.duration)) entry.duration = 0;
    }
    return entry;
}

int find_start(const std::vector<LogEntry>& logs, const std::string& t) {
    for (int i = 0; i < static_cast<int>(logs.size()); ++i) {
        if (logs[i].timestamp >= t) return i;
    }
    return static_cast<int>(logs.size());
}

void print_report(const std::vector<LogEntry>& logs, int start, const std::string& type) {
    struct Stat { int count = 0; int bytes = 0; int duration = 0; };
    std::map<int, Stat> by_user;

    for (int i = start; i < static_cast<int>(logs.size()); ++i) {
        if (logs[i].activity != type) continue;
        Stat& s = by_user[logs[i].user_id];
        ++s.count;
        if (type != "LOGIN") {
            s.bytes += logs[i].bytes;
            s.duration += logs[i].duration;
        }
    }

    if (by_user.empty()) {
        std::cout << "No records found.\n";
        return;
    }

    for (const auto& [user_id, s] : by_user) {
        if (type == "LOGIN") {
            std::cout << user_id << ' ' << s.count << '\n';
        } else {
            std::cout << user_id << ' ' << s.count << ' '
                      << s.bytes << ' ' << s.duration << '\n';
        }
    }
}

int main() {
    int n;
    std::cin >> n;
    std::cin.ignore();

    std::vector<LogEntry> logs;
    for (int i = 0; i < n; ++i) {
        std::string line;
        std::getline(std::cin, line);
        if (line.empty()) { --i; continue; }
        logs.push_back(parse_log(line));
    }

    std::string t, type;
    std::cin >> t >> type;

    int start = find_start(logs, t);
    print_report(logs, start, type);
    return 0;
}
```

## 复杂度

- 时间 `O(N log N)`（map 聚合）；
- 空间 `O(N)`。

## 易错点

- `LOGIN` 行误读 bytes/duration；
- duration 缺省没有按 0；
- 时间比较不用字符串（格式固定，可直接比较）；
- 用户顺序没有按升序输出；
- 忘记输出 `No records found.`。