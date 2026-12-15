# H9 负结果与零模型公开登记库 · 千界花园（H 系）


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-13 · 39 次提交 · **千界花园 H9 系**
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

把 FLORA 的「假设—匹配随机零模型—判 null 锁死」做成**跨领域公开登记系统**：注册假设、预注册零模型与判定规则、公开 null 结果——阴性结果与阳性同等可发现、可引用。

**文档**：docs/立项说明书.md、docs/数据纪律.md、docs/复用矩阵.md、templates/、ledger/。**专利**：patents/ 专利判定：不立 —— 登记制度与判null流程属智力活动规则与组织方法，不满足专利客体要求；保持公共品属性更有价值

## 仓库档案

| 项 | 值 |
|---|---|
| 一句话定位 | 负结果与零模型公开登记库 |
| 所属体系 | 千界花园 H9 系 |
| 主语言 | Python |
| 提交 / 最近推送 | 39 次提交 / 2026-12-13 |
| 当前状态 | 🟢 活跃 |
| 根目录内容 | `LICENSE` `NOTICE.md` `docs/` `ledger/` `patents/` `records/` `schema/` `templates/` `tools/` |

> 本仓公开的是**方法、模板与可核对记录**，不是既成结论。判定与数字以带锚点的 `docs/` / `ledger/` 记录为准；未经外部复核的主张一律默认 **Suspended**，编译或自检通过不等于语义正确。

## 目录说明

| 目录 | 用途 |
|---|---|
| `records/` | 零模型 / 负结果登记条目（每条一个 JSON） |
| `schema/` | 登记 schema v1 与带 result_type 的审计结果 schema |
| `tools/` | 零依赖 JSON 校验器 |
| `docs/` | 立项说明书、数据纪律、复用矩阵等治理文档 |
| `templates/` | 预注册模板、阶段门评审表 |
| `ledger/` | 追加式台账：每条判定的五态结论与原始文件哈希，只追加不改写 |
| `patents/` | 专利判定说明（不立/模板/草案） |

## 复现命令

```bash
# 逐条校验 records/*.json（与 CI 一致）
python3 - <<'PY'
import glob, json, subprocess, sys
V1 = "schema/null-record-v1.schema.json"
RT = "schema/null-record-result-v1.schema.json"
files = sorted(glob.glob("records/*.json"))
failed = []
for f in files:
    rec = json.load(open(f, encoding="utf-8"))
    rule = RT if "result_type" in rec else V1
    if subprocess.run([sys.executable, "tools/validate.py", rule, f]).returncode:
        failed.append(f)
assert not failed, failed
print("records OK (%d files)" % len(files))
PY
```

未在本机验证：无。

## 🔗 关联项目

| 项目 | 关系 |
|---|---|
| [garden-stage-gate](https://github.com/yimeng2026/garden-stage-gate) | 预注册纪律 |
| [garden-fcf](https://github.com/yimeng2026/garden-fcf) | FCF schema |
| [garden-matfalsify](https://github.com/yimeng2026/garden-matfalsify) | null 来源 |
| [garden-sindy-null](https://github.com/yimeng2026/garden-sindy-null) | null 来源 |

**完整目录**：[garden-index](https://github.com/yimeng2026/garden-index)

---

**跨线连接层**：[映射表](https://github.com/yimeng2026/garden-crosswalk) · [领域模板](https://github.com/yimeng2026/garden-templates) · [端到端演示](https://github.com/yimeng2026/garden-demo) · [总索引](https://github.com/yimeng2026/garden-index)
