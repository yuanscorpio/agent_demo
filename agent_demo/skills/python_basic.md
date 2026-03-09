---
description: "Python development best practices and coding standards"
tags: ["python", "beginner", "standards"]
priority: 7
categories: ["general", "python"]
---

# Python基础技能

## 编码规范
- 遵循 PEP 8 风格指南
- 使用有意义的变量名（避免单字母变量名，除了循环计数器）
- 函数和类名使用 snake_case
- 常量使用 UPPER_SNAKE_CASE

## 数据类型处理
- 使用类型注解 (Type Hints)
- 优先使用列表推导式而不是 map/filter
- 使用字典的 .get() 方法避免 KeyError
- 集合去重: list(set(my_list))

## 函数设计
- 单一职责原则：一个函数只做一件事
- 参数数量不超过4个（超过时考虑使用类或字典）
- 包含完整的文档字符串
- 处理边界条件和异常

## 文件操作
- 使用 with 语句进行文件操作
- 使用 pathlib 而不是 os.path
- 正确处理编码（通常使用 utf-8）

## 性能优化
- 使用生成器处理大数据集
- 避免在循环中重复计算
- 使用内置函数和库函数

## 调试提示
- 添加适当的日志记录
- 使用断言验证假设
- 编写可测试的代码