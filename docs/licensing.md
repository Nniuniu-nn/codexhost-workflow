# 许可与第三方项目

CodexHost Workflow 的技能、文档、示例和检查器使用 [MIT 许可](../LICENSE)。复制或分发本项目的全部或实质部分时，请保留版权声明及许可声明。

本项目独立维护。以下外部工具和资料各有自己的许可及使用条件，包中不含这些工具的实现、模型或账号。

| 项目 | 本项目中的作用 | 参考版本的许可 |
|---|---|---|
| [Codex CLI](https://github.com/openai/codex) | 技能发现和可选原生多代理 | [Apache-2.0](https://github.com/openai/codex/blob/main/LICENSE) |
| [CodexHost](https://github.com/BytePioneer-AI/codex-host) | 可选的跨工具调度与监听接口 | [LGPL-3.0](https://github.com/BytePioneer-AI/codex-host/blob/v0.68.1/LICENSE) |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 可选执行调度者 | [MIT](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.4.0-rc.1/LICENSE) |
| [Superpowers](https://github.com/obra/superpowers/tree/v7.1.0/skills) | 可选辅助技能及交付状态术语参考 | [MIT](https://github.com/obra/superpowers/blob/v7.1.0/LICENSE) |
| [Spec Kit](https://github.com/github/spec-kit) 与 [OpenSpec](https://github.com/Fission-AI/OpenSpec) | 可选扩展、维护及验收方法参考 | [Spec Kit MIT](https://github.com/github/spec-kit/blob/v1.5.1/LICENSE) · [OpenSpec MIT](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/LICENSE) |

[CI 示例](../tests/ci-example.yml)只引用固定提交的 [actions/checkout](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE) 和 [actions/setup-python](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/LICENSE)。两者均采用 MIT 许可。本仓库未启用该工作流。
