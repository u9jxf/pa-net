# PA-Net

**人与智能体共生网络 · Person–Agent Network**

让智能分布于每个人，让每个人拥有自主成长的智能伙伴，让每个个体的进步成为人类文明可以继承的财富。让知识跨越世代，让技术服务生命，让不同文明能够和而不同、彼此成就。

**v0.1.0 · M0 离线参考实现 · Python 3.11+ · MIT**

PA-Net is a local-first experiment in sharing verifiable skills across human–agent teams. This first release runs a deterministic review of synthetic budget sheets. It requires no account, model, API key or network. Multi-node learning remains a research question.

## 读者入口

- [思想随笔 · 从单细胞到地球智慧](PA-Net-Planetary-Intelligence.md)　一只喇叭虫怎样避开麻烦？一个下游的孩子怎样让上游改变主意？
- [技术展望 · 当老师离线以后，智慧还留在哪里？](PA-Net-Outlook.md)　从一分钱的差错谈协作、技能继承与独立判断。
- [共生倡议 · 让智慧在人与人之间接力](PA-Net-Initiative.md)　邀请你把一条专业经验留给下一位学习者。
- [经验接力模板](.github/ISSUE_TEMPLATE/experience.md)　写一对只差一个条件的案例，带上能改变结论的证据。

## 先跑一个两行实验

在克隆或解压后的项目根目录运行。Windows 可把 `python` 换成 `py -3.12`。仅限合成数据。无须安装依赖。

```powershell
python -m unittest discover -s tests -v
python -m pa_net examples/budget.json --approve
python -m pa_net examples/budget.json --approve --skill skills/area-v1.json
python -m pa_net examples/missing.json --approve
```

| 输入 | 预期 | 原因 |
|---|---|---|
| 原单 | `reject` | 单据写 m2，凭据写 sqm，严格比较报差异 |
| 加载 area-v1 | `pass` | 只认可这一个别名。两行合计 453 分 |
| 缺证单 | `needs_evidence` | 第一行少报 1 分，第二行缺凭据。必须保留两项发现 |
| 再跑原单 | `reject` | 上次加载的技能没有修改任何长期状态 |

所有正常完成的业务判定均返回退出码 0。删去 `--approve` 或加上 `--budget 3` 可测试拒绝执行，退出码 2。报告中的 `cost` 是模拟单位。输出不触发任何实际审批或付款。

## 技术文档

| 想做什么 | 从这里开始 |
|---|---|
| 看目标、架构、输入字段和验收条件 | [技术规范与 M1.1 工作单](PA-NET-SPEC.md) |
| 交给本地 Codex 开发 | [协作指令](AGENTS.md) |
| 检查 M0 的结果与边界 | [离线验证记录](docs/results/M0.md) · [输入输出对照](examples/expected.json) |
| 决定如何测协作收益与学习迁移 | [实验预注册草案](docs/EVALUATION.md) |
| 设计跨节点授权、断线恢复和技能传承 | [联邦协议草案](docs/FEDERATION.md) |
| 自己贡献代码或准备公开 | [贡献与发布](CONTRIBUTING.md) · [安全边界](SECURITY.md) · [许可](LICENSE) |

## 给 Codex 的第一条指令

把解压目录设为工作区，输入以下内容。

> 阅读 AGENTS.md 和 PA-NET-SPEC.md，先运行 M0 全量回归。只实现第 9 节 M1.1 独立评分器。先给出会失败的用例，再做最小实现，保留可复验的证据与回滚办法。不要接入真实模型、私有数据或推送远端。验收后停下。

## 目前实现到哪里

单进程中的复算、查证与合并只演示接口。三种角色不是三名独立参与者。现有规则由人提供，没有自动训练，也没有验证是否超越任何大模型。下一步要让独立评分器识别“看起来合理却证据错误”的报告。

普通运行只用标准库。可选地通过已有的 uv 使用 `uv run --offline --frozen python -m unittest discover -s tests -v`。开发者若已单独安装 jsonschema 4.x，可用 `python scripts/check_schemas.py` 校验三个示例。项目不自动安装软件。
