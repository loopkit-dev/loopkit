# Launch Readiness v3.4

```yaml
workflow: launch_readiness
external_first_steps:
  - product-capability / product-manager
  - architecture-diagram + frontend-patterns + backend-patterns + api-design / fullstack-developer
  - coding-standards + code-review-excellence / code-review
```

检查范围包括：上线范围、关键路径、环境变量、依赖、数据库迁移、API 风险、安全、性能、测试覆盖和回滚方案。

## Architecture Output Convention

涉及架构、技术方案、模块划分、部署、数据库/API、信息架构或代码结构时，先输出 ASCII 架构图，再展开说明。


## v3.4 Brand Designer

Add `brand-designer` before detailed UI or graphic design whenever brand identity, VI, logo direction, brand page, campaign KV, or brand deck is part of the task.
