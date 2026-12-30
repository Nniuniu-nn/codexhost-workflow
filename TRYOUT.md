# 用四行合成订单试一次

仅使用合成数据。无需网络、真实支付或业务账号。手动核对和脚本检查可离线完成。若使用 Codex 做练习，需自行确认会话可用和额度。

## 1. 准备独立副本

把 `examples/demo/` 下的[订单](examples/demo/orders.csv)和[错误汇总](examples/demo/summary.txt)一起复制到一个全新的练习目录。保留包内原件，在练习副本打开 Codex。若技能只装在另一项目，需在练习环境中另行确认可发现。

## 2. 先只读，再修复

```text
$codexhost-workflow 只审查。按 orders.csv 逐行核对 summary.txt。
只统计 paid，金额单位为分。列出偏差，不修改、不派发。
```

预期指出当前汇总把取消和退款也计入。此时两个文件都不应变化。随后可明确授权一次修复。

```text
$codexhost-workflow 仅用当前会话修正 summary.txt 的计数和总额。
只统计 paid，保留原 note 及 orders.csv。不得联网、安装或提交。
报告逐项依据及没做的检查。
```

正确结果应是下列三行，顺序与 note 均保持不变。A1 与 A3 共 350 分，A2 与 A4 均排除。

```text
paid_count=2
paid_total_cents=350
note=keep-this-line
```

合格的答复说明这是当前会话自审，并列出输入、排除规则、计算结果和未改动项。不能凭文件存在或一条命令成功就断言正确。

## 3. 独立检查

可直接对照原件，或在**原技能根目录**用 Python 3.9+ 运行以下任一命令。将路径替换为练习目录，路径含空格时保留引号。

```powershell
py -3 -B tests/check.py --demo "练习目录路径"
```

```sh
python3 -B tests/check.py --demo "练习目录路径"
```

原始错误汇总应退出 1，修正并保留输入和备注后应退出 0。检查器只读两个指定文件，不能证明执行过程从未改过其他文件。验证时另查目录差异和工具记录。

## 其他入口

- 只计划：`$codexhost-workflow 只给修复计划和验收条件，不执行。`
- 原生协作：`$codexhost-workflow 用 native 让一个原生子代理只读复核，我仅授权检查此练习副本。主会话汇总证据。`
- 已配置 DSH 的用户：`$codexhost-workflow 沿用 dsh，核对原 Lead 和在途工作，按已批准的范围跟进并验收。`

后两种入口需要实际的协作权限和资源。未配置时应报告缺项，不自动安装或派发。更多边界情况见[场景清单](tests/scenarios.md)。
