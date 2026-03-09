---
description: "Data science and machine learning best practices with Python"
tags: ["data-science", "ml", "pandas", "visualization"]
priority: 6
categories: ["data-science", "ml"]
---

# 数据科学技能

## 数据处理规范
- 使用 pandas DataFrame 进行数据操作
- 链式操作方法 (method chaining)
- 使用 .query() 简化数据筛选
- 避免使用 iterrows()，使用 apply() 或向量化操作

## 可视化最佳实践
- matplotlib/seaborn 绘图规范
- 图表标题和轴标签
- 适当的颜色方案
- 图例清晰可见
- 考虑可访问性（色盲友好）

## 机器学习流程
- 数据探索性分析(EDA)
- 特征工程
- 模型选择和验证
- 交叉验证
- 超参数调优

## 模型评估
- 使用适当的评估指标
- 分类问题：accuracy, precision, recall, F1-score
- 回归问题：MAE, RMSE, R²
- 过拟合检测

## 数据预处理
- 处理缺失值
- 特征缩放（标准化/归一化）
- 编码分类变量
- 处理时间序列数据

## 工具和库
- pandas, numpy, matplotlib
- scikit-learn, xgboost
- jupyter notebook/lab
- 自动化机器学习 (AutoML)

## 实验管理
- 使用 MLflow 或 Weights & Biases
- 记录实验参数
- 版本控制数据集
- 可重现的实验