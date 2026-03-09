---
description: "Web development patterns and best practices for modern web applications"
tags: ["web", "http", "api", "flask"]
priority: 8
categories: ["web", "backend"]
---

# Web开发技能

## Flask框架规范
- 使用蓝图(Blueprint)组织应用
- 配置使用类而不是字典
- 使用 Flask-Login 处理用户认证
- 使用 Flask-SQLAlchemy 管理数据库

## API设计原则
- RESTful API 设计
- 使用适当的HTTP状态码
- API版本控制 (v1, v2)
- 参数验证和类型检查
- 统一的错误响应格式

## 数据库操作
- 使用 ORM（SQLAlchemy或Django ORM）
- 事务管理
- 避免N+1查询问题
- 使用迁移工具（Flask-Migrate）

## 安全考虑
- 防止SQL注入（使用ORM参数化查询）
- 防止XSS攻击（转义输出）
- CSRF保护
- 用户输入验证和消毒
- 使用HTTPS

## 前端集成
- 模板继承
- 静态文件组织
- CSRF令牌管理
- 响应式设计

## 性能优化
- 缓存策略（Redis）
- 数据库查询优化
- 静态文件CDN
- 延迟加载

## 测试
- 单元测试（pytest）
- 集成测试
- API测试
- 端到端测试