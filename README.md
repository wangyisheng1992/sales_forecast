# 销售预测系统 - 企业级项目

该项目包含：

- 数据生成 / 数据摄取（ingest）

- 数据处理（features）

- 机器学习模型训练 / 保存

- FastAPI 模型服务化部署

- 完整的企业级项目结构

- Makefile 自动化任务流

## 项目结构

```text
sales_forecast/
├── README.md
├── Makefile
├── requirements.txt
├── Dockerfile
├── scripts/
│   └── generate_synthetic.py
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── utils/
│   │   └── logging_config.py
│   ├── data/
│   │   ├── data_loader.py
│   │   └── ingest.py
│   ├── features/
│   │   └── feature_engineering.py
│   ├── models/
│   │   ├── train.py
│   │   ├── predict.py
│   │   └── model_utils.py
│   ├── eval/
│   │   └── evaluate.py
│   └── api/
│       └── app.py
├── tests/
│   └── test_feature_engineering.py
└── .github/
    └── workflows/
        └── ci.yml
```

## 技术栈

- Python 3.10+

- FastAPI — 企业级 ML 服务化框架

- Uvicorn — 高性能 ASGI 服务器

- Pydantic Settings v2 — 配置管理

- Pandas / NumPy — 数据处理

- LightGBM — 高性能梯度提升树模型

- Scikit-learn Pipeline — 标准化模型流水线

- Joblib — 模型持久化

- Makefile — 自动化命令

## 快速开始：
1. 安装依赖： `make install`
2. 生成数据： `make generate`
3. 训练模型： `make train`
4. 启动服务： `make serve`
5. POST 到 http://localhost:8000/predict
API: POST /predict 接受 JSON 数组，返回预测结果。

## 核心代码：

```python
model = LGBMRegressor(
    n_estimators=500,
    random_state=settings.RANDOM_STATE
)
```

## 说明：
- 可将 models/ 上传到对象存储（S3），在 config 中修改 MODEL_PATH。
- 可添加 MLflow 跟踪、Prometheus 指标、K8s 部署与自动化 CI/CD。

## 说明与扩展建议

1. 数据平台接入：把 scripts/generate_synthetic.py 替换为真正的 ETL（从数据库、Kafka、S3）读取，并在 ingest.py 中使用断言与数据契约（Great Expectations）。

2. 配置与密钥管理：将敏感配置移动到 Vault/Secrets Manager，通过 pydantic settings 加载。

3. 模型注册与追踪：集成 MLflow 或 Sagemaker Model Registry，记录参数、metrics、模型二进制与版本。

4. 监控：在 API 层暴露 Prometheus 指标，记录延迟、请求量、错误率、模型预测分布（输入漂移检测）。

5. 可重复训练与 CI/CD：训练脚本加入固定随机种子、训练容器化，以及 GitHub Actions → 镜像构建 → K8s 部署流水线。

6. 数据验证与漂移检测：生产环境定期运行批量评估，发现概念漂移/数据漂移，自动触发重新训练或告警。

7. A/B 或影子部署：发布新模型前做影子推理或流量灰度。

8. 安全、审计与合规：对数据访问做审计日志，模型推理加入访问控制。

## 许可证

MIT License



