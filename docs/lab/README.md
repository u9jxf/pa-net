# M0 本地实验运行手册

[回到首页](../../README.md)　·　[双人纸笔练习](../../commons/river.md)　·　[技术框架](../../PA-NET-SPEC.md)

**验收目标**　验证授权、成本上限、证据优先级和单次技能的可撤回性。一个进程对合成预算单依次执行复算、查证与合并。没有真人协作、模型调用、远程连接、持久记忆或真实付款。

## 1　运行与预期输出

从仓库根目录执行。需要 Python 3.11 或更新版本，运行只用标准库。Windows 可以把 `python` 换成 `py -3.12`。无须账号、密钥或安装服务。

```sh
python -m pa_net examples/budget.json --approve
python -m pa_net examples/budget.json --approve --skill skills/area-v1.json
python -m pa_net examples/budget.json --approve
python -m pa_net examples/missing.json --approve
```

| 运行条件 | 报告中的 `status` | 核验依据 |
|---|---|---|
| 严格匹配 | `reject` | 单据写 m2，凭据写 sqm，默认严格比较。 |
| 加载[别名规则](../../skills/area-v1.json) | `pass` | 只认可这一种别名，合计 453 分。 |
| 移除技能参数 | `reject` | 上一次授权没有改变这一次判断。 |
| 运行[缺证单](../../examples/missing.json) | `needs_evidence` | 第一行少报一分，第二行缺凭据。两项都应保留。 |

上述四次命令都应退出 0，在标准输出生成 JSON。业务判断看 `status`，`checked.sum` 是填报行金额之和，`cost` 表示模拟资源单位。每份样例均有两行，需 4 单位。

## 2　拒绝路径

```sh
python -m pa_net examples/budget.json --approve --budget 3
python -m pa_net examples/budget.json
```

两条命令均应退出 2，标准输出为空。标准错误流依次返回 `budget_exceeded` 和 `approval_required`，都不执行金额与凭据检查。

## 3　回归与复验

```sh
python -m unittest discover -s tests -v
```

使用已安装的 uv 也可运行 `uv run --offline --frozen python -m unittest discover -s tests -v`。开发环境如已安装 jsonschema 4.x，可运行 `python scripts/check_schemas.py`。

[契约与边界](CONTRACT.md)　·　[参考输入输出](../../examples/expected.json)　·　[历史结果](../results/M0.md)　·　[下一步工作单](NEXT.md)　·　[可替换接口](PORTS.md)

<details>
<summary>给维护者的发行检查</summary>

在干净快照中逐项审阅公开路径、许可和变更。只为确认过的文件更新根目录 `release-files.txt`，每行是小写 SHA-256、两个空格、相对路径。清单不包含自身。不要扫描整个工作区来代替审查。

运行 `python scripts/publish.py` 只检查清单，不会联网。它不检查清单以外的文件，也不证明发布者的身份。`--publish` 仅用于创建全新的公开个人仓库，不用于更新本项目。对现有仓库的贡献通过常规 Pull Request 进行。

</details>
