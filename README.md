# CodexHost Workflow

**v1.0.0-rc.1 · 预发布版** · [MIT](LICENSE) · [更新记录](CHANGELOG.md)

用一个 Codex 会话完成项目任务。修改前保护已有工作，交付时说明改了什么、如何验证、哪些条件还没满足。任务中断后，先核对已有成果再继续。

默认使用 **Solo**，只需支持 Agent Skills 的 Codex。无需额外模型账号、CodexHost、DeepSeek Harness（DSH）或辅助技能。具体任务仍依赖项目自身的工具和授权。

## 快速开始

1. 下载本版本的源码 ZIP 并解压。找到直接包含 `SKILL.md` 和 `references/` 的文件夹。如果 GitHub 自动加了版本后缀，将该文件夹改名为 `codexhost-workflow`。
2. 从下表选一个安装位置，复制整个文件夹。可以使用文件管理器，不需要 Git 或目录联接。目标已存在时先读[迁移说明](docs/migration.md)，不要覆盖。
3. 在目标项目打开 Codex CLI 或 IDE，输入 `/skills` 或 `$`，确认只有一个同名技能。若未出现，核对目录层级、作用域和当前用户，再重新打开会话。

| 安装范围 | Windows 原生 | macOS / Linux |
|---|---|---|
| 仅当前项目 | `<项目根>\.agents\skills\codexhost-workflow\` | `<项目根>/.agents/skills/codexhost-workflow/` |
| 当前用户 | `%USERPROFILE%\.agents\skills\codexhost-workflow\` | `~/.agents/skills/codexhost-workflow/` |

WSL 中运行的 Codex 使用对应 Linux 环境的目录。项目安装会增加文件，须有修改权限并避免误提交。已有全局旧版时，另一个项目也可能发现同名技能。

先在有 README 的练习项目里试一条只读指令。

```text
$codexhost-workflow 只审查当前项目的 README.md。
列出两条新用户可以实际验证的安装条件，指出还缺什么证据。不要改文件或派发。
```

接着可用[四行合成订单](TRYOUT.md)练习一次修复。实际模型会话可能消耗账号额度。

## 按需协作

| 模式 | 如何选择 | 额外条件 |
|---|---|---|
| Solo（默认） | 调用技能并描述目标 | 当前会话自审，不能声称独立复核 |
| [Native](references/native.md) | 明确要求使用 Codex 原生多代理 | 客户端支持，允许并行与相应资源消耗 |
| [DSH](references/orchestration.md) | 明确要求沿用 DSH 调度并由 Codex 验收 | 可用的 CodexHost CLI、codexhost-delegation、DSH 及已获批准的模型资源和数据范围 |

只讨论、只计划、只审查均不自动执行。三种模式共用[核心规则](SKILL.md)，复杂工作可按需读[交接字段](references/artifacts.md)。技能仅提供指引，权限、文件隔离、预算和通知由宿主控制。

## 验证范围

- **已通过**　Linux 离线检查。先前在独立会话中手动读取本版技能后，合成订单修复通过了两项测试。
- **仅确认发现**　实测 Windows 客户端能正确列出 RC1。该测试环境因应用包身份问题无法执行本地命令，未完成自动调用和默认 Solo 的端到端验收。此现象仅限已测环境。
- **未验证**　Windows 和 macOS 托管 CI、原生多代理与 DSH 完整联调、实际额度节省。包中仅附未启用的 CI 示例。

可在技能根目录运行 `python3 -B tests/check.py`，Windows 可用 `py -3 -B tests/check.py`。检查器只需 Python 3.9+ 标准库，不启动模型或外部服务。日常使用技能无需 Python。

[验收场景](tests/scenarios.md) · [贡献指南](CONTRIBUTING.md) · [第三方说明](docs/licensing.md) · [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)
