# Ktav 0.9 —— 规范诊断附录草案

> **Informative translation.** 本翻译仅供参考。本诊断附录草案的规范性
> 版本是同目录下的英文文件 [`README.md`](README.md)。如本中文翻译与
> 英文原文有冲突，以英文原文为准。

本目录用于准备 0.9.0，**并非已发布版本**。稳定版与最新发布版仍为 0.8.1。0.8 的源文件、用例和元数据保持不变。

**草案契约。** 0.9 的规范性草案契约是原样保留的已发布 [0.8.1 规范](../0.8/spec.zh.md)（0.8.1 的语法、语义、value-inference 与 canonical-output 行为均不变）加上本诊断附录（以引用方式纳入）；规范性以英文附录文件 [`README.md`](README.md) 为准。[一致性语料清单](tests/manifest.json) 声明共 427 个用例；该数量以 manifest 为准，本草案中未做本地验证。0.9 保持草案状态，未发布，无发布日期。

## 0.9 一致性声明的语料解析

对于 Ktav 0.9 的一致性声明，已发布 0.8.1 规范的 §8.1（[Parser-conforming](../0.8/spec.md#81-parser-conforming)）、§8.2（[Writer-conforming](../0.8/spec.md#82-writer-conforming)）、§8.3（Round-trip property）、§8.4（Claims）与 §8.5（[Conformance Runner Contract](../0.8/spec.md#85-conformance-runner-contract)）的要求继续适用，不作修改。这些章节所引用的 `versions/0.8/tests/` 下的每个语料路径或引用——包括 manifest 与 boundary 清单——在 0.9 声明中解析为 `versions/0.9/tests/` 下的对应路径。该替换**仅**适用于 0.9 一致性声明；不以任何方式改变 0.8.1 的一致性，0.8.1 声明继续使用已发布的 `versions/0.8/tests/`。

manifest 规范性引用的解析方式：[tests/manifest.json](tests/manifest.json) 中的 `spec.md Sec 8.5` 引用应理解为已发布的 0.8.1 规范的 §8.5，位于 [`../0.8/spec.md#85-conformance-runner-contract`](../0.8/spec.md#85-conformance-runner-contract)，并就 0.9 由本附录在其本地「[用例格式](README.md#fixture-schema)」一节所述的 runner 要求予以补充。此种解读不以任何方式修改已发布的 0.8.1 规范及其 §8.5。

`versions/0.9/tests/` 的语料清单、数量与布局校验预期由 `.github/workflows/corpus-validate.yml` 中的 CI 命令 `python scripts/validate_corpus.py versions/0.9/tests --require-unrepresentable --require-boundary --require-manifest` 执行。本草案不声称该命令已运行。

## 从 0.8.1 迁移

0.9 是在 0.8.1 基础上的文档与诊断语料增量。它**不新增语言语法规则和语义规则**。全部 value-inference 与 canonical-output 行为自 0.8.1 原样继承；正如 0.8.1 release note 所述，该版本未引入新的 value-inference 或 canonical-output 规则，0.9 亦然。

0.9 的变化是诊断义务的精确化，以及验证这些义务的测试语料：

1. **强化的诊断义务** — 见下文「源位置」。核心坐标要求（从 1 开始的行号、半开字节区间、`InvalidUtf8` 在语法解析之前检查并携带行号和区间）**继承自 0.8.1**；0.9 对其收紧并补全。
2. **规模更大的语料与机器可校验的位置 oracle** — 见下文「用例格式」。

## 源位置

源解析错误携带从 1 开始的行号及原始输入中的半开字节区间。该要求继承自 0.8.1 语言规范，并非 0.9 新增：源解析错误必须携带从 1 开始的行号和半开字节区间的一般要求见 [0.8.1 规范](../0.8/spec.md#6-errors) 的「6. Errors」一节；`InvalidUtf8` 的原始字节行坐标要求（语法解析之前检查、坐标基于原始字节）见同一 [规范](../0.8/spec.md#615-invalid-utf-8) 的「6.15 Invalid UTF-8」一节。

上述坐标规则适用于每一条诊断面；英文规范性文档中「Rust 参考实现与 C ABI 测试面」一节（[Rust reference implementation and C ABI test surfaces](README.md#rust-reference-implementation-and-c-abi-test-surfaces-contract-not-a-cross-language-api-requirement)）描述的 Rust 访问器/envelope 契约必须与之相符。这是**本未发布 0.9 草案的参考实现草稿性声明，并非经 CI 验证的事实**；Rust 章节本身带有同样的限定。

0.9 新增或收紧的内容：

- 偏移基于**原始输入字节**：计算偏移前不得删除 BOM，也不得规范化 LF、单独 CR 或 CRLF。CRLF 算一个换行符；换行符内部的位置属于该换行符结束的行。
- `UnclosedCompound` 指向最内层未闭合的起始标记：行号为起始标记所在行，区间从起始标记延伸到 EOF。多行值的起始位置为 `(`，不是键名。
- `InvalidUtf8` 检查优先于语法解析（继承自 0.8.1 规范 §6.15）。0.9 新增：`start` 必须指向第一个错误序列；区间必须至少覆盖一个原始字节且不越过输入末尾。精确宽度不作规定 — 不同实现可覆盖不同宽度的错误序列。这将 0.8.1 的建议（SHOULD，锚定首个错误字节）仅对 `start` 强化为 MUST；不将精确 span 宽度新增为义务。I/O 错误及 writer 拒绝不得携带虚构的源位置。

## 语料状态

0.9 manifest 共覆盖 **427 个用例**，分类如下：

| 分类 | 0.8 | 0.9 |
| --- | --- | --- |
| `valid` | 228 | 240 |
| `invalid` | 90 | 165 |
| `unrepresentable` | 5 | 5 |
| `parseable-unrepresentable` | 4 | 4 |
| `strict-lossy` | 13 | 13 |
| **合计** | **340** | **427** |

增量为 `invalid/diagnostics09/` 下的 75 个新增 `invalid` 诊断用例和 `valid/regressions09/` 下的 12 个 `valid` 回归用例。427 个用例的总数由 [tests/manifest.json](tests/manifest.json) 声明，本草案中未做本地验证。上述原始字节坐标义务（偏移基于原始输入字节，换行符不作规范化）适用于每一处诊断位置。现有 0.8 用例原样保留；本文不逐一列举用例。

## 用例格式

保留 `invalid/<name>.ktav` / `<name>.json` 文件对。Oracle 可以增加 `expected_location`，且只能采用以下一种结构：

```json
{"line": 2, "start": 12, "end": 27}
```

```json
{"line": 3, "start": 33, "minimum_end": 34}
```

`line` 为正整数，其余字段为非负字节偏移。`end` 要求精确终点；`minimum_end` 要求终点不小于该值且不大于输入长度。两种终点字段互斥。

Runner 义务（与上述语言层面的诊断义务相互区分）：

继承的语料 runner 要求 — 已由 [0.8.1 规范 §8.5「Conformance Runner Contract」](../0.8/spec.md#85-conformance-runner-contract) 规定，并在 0.9 中原样沿用：

- Runner 必须将每一份 `raw_bytes` 用例不加修改地送达实现（解码时不得替换错误字节）。
- Runner 必须拒绝 `schema_version` 指向比其已实现模式更新的 manifest，而不是猜测。
- Runner 必须校验封闭的用例类别集合，以及每个已声明类别的精确数量。

0.9 新增 — 位置 oracle 要求；这些检查是在继承的 manifest/计数/原始字节处理之上扩展，而非取代它：

- Runner 必须检查每个声明的位置，不能只检查错误类别。
- `invalid/diagnostics09/` 中的所有用例都必须声明位置 oracle。

## Rust 参考实现与 C ABI 测试面（契约，而非跨语言 API 要求）

以下义务仅约束 Rust 参考实现及其 native C ABI。它们**不是对其他语言实现的 API 要求**，其他实现可提供不同的 API。这些是未发布的 0.9 草案中的草稿性声明，不作为经 CI 验证的事实；下文出现的各测试面名称均不是 Ktav 语言本身的 API 名称或要求。

Rust 参考实现必须按如下方式用其测试面覆盖语料：owned parser、strict parser、thin event parser 与 formatter 检查有效 UTF-8 用例；文件入口（`from_file`）检查无效字节输入。manifest 记录全部新增用例，并将无效 UTF-8 标记为 `raw_bytes`。

Rust 参考实现中的直接错误访问器与公开 envelope 转换必须一致：对每条诊断，访问器返回的行号和区间必须与转换后 envelope 的源位置坐标相等。

现有十字段 error-envelope 格式在 0.9 中必须保持不变。此次迁移补全其源位置坐标，并使其与直接 Rust API 一致；不新增、删除或重命名任何 envelope 字段。

参考实现的 native C ABI 源操作必须遵循与上述语言层面坐标要求相同的位置契约。

上文语言层面的位置契约具有规范性。面向人的错误消息不是跨语言位置 oracle，也不具规范性。

## 发布状态

0.9 为草案，尚未发布。`versions.ktav` 仍以 0.8.1 为稳定版和最新版。本目录不产生发布元数据或生成的 spec 输出。

## 补充 API 回归用例

[这些数据](regressions/) 不构成第六类一致性测试。比较 UTF-8 字节时保留 BOM 和换行符。`remove` 行包含源文本、路径、路径段和预期结果。`edit` 提供操作参数：`reopened` 为源文本、路径、值、结果；`multiline` 为 Ktav 值、ABI JSON、结果。对每个 `transitions` 上下文（前缀、路径、后缀）测试所有新旧值组合（Ktav、ABI JSON）。`escapes` 从零开始计数。`wire` 使用原始 JSON 字符串保留重复键；深度行依次给出深度、普通叶和带标签叶是否可接受。`typed`、`strings` 和 `cli` 用于绑定和格式化测试。

`edges` 提供含 `##` 键的行内替换和插入结果、注释与空行标记、引号键和应拒绝的 ABI 输入。

`format_edit` 提供格式化前后的文本、插入路径及精确结果、错误转义序列和含重复键的 ABI 原始 JSON。

`layout_wire` 检查转义阈值附近字符串替换 `cfg.k` 的精确结果，以及 JSON 解码后 ABI 写入失败的原因和键路径。

`combined` 检查嵌套编辑、深度边界处的数字标签、重复键和数组中的写入错误。

`wire_order` 将源文本与按插入顺序排列的紧凑 JSON 配对，包括嵌套对象。
