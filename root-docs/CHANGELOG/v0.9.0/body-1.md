>>>>> lang=en
## [0.9.0] — 2026-12-22

Diagnostic addendum, [`versions/0.9/README.md`](versions/0.9/README.md). The language is the unchanged 0.8.1 specification: no grammar, value-inference or canonical-output rules are added.

- Source locations: offsets refer to raw input bytes, without normalizing BOM or line endings. `UnclosedCompound` anchors the innermost unclosed opener and spans to EOF. For `InvalidUtf8`, the start of the span MUST be the first invalid sequence.
- Corpus: 427 fixtures, up from 340 — 75 new `invalid` diagnostic fixtures and 12 new `valid` regression fixtures. Invalid fixtures may carry an `expected_location` oracle, which runners must check.
- Supplemental API regression vectors under [`versions/0.9/regressions/`](versions/0.9/regressions/). They are not a sixth conformance category.

>>>>> lang=ru
## [0.9.0] — 2026-12-22

Диагностическое дополнение, [`versions/0.9/README.ru.md`](versions/0.9/README.ru.md). Язык — неизменённая спецификация 0.8.1: правила грамматики, вывода типов и канонического вывода не добавляются.

- Позиции в источнике: смещения считаются по сырым байтам входа, без нормализации BOM и концов строк. `UnclosedCompound` указывает на самый внутренний незакрытый открыватель и тянется до EOF. Для `InvalidUtf8` начало span MUST совпадать с первой невалидной последовательностью.
- Корпус: 427 fixtures вместо 340 — 75 новых диагностических `invalid` и 12 новых регрессионных `valid`. Невалидные fixtures могут содержать oracle `expected_location`, который runner обязан проверять.
- Дополнительные регрессионные векторы API в [`versions/0.9/regressions/`](versions/0.9/regressions/). Это не шестая категория соответствия.

>>>>> lang=zh
## [0.9.0] —— 2026-12-22

诊断附录，见 [`versions/0.9/README.zh.md`](versions/0.9/README.zh.md)。语言即保持不变的 0.8.1 规范：未新增语法、类型推断或规范输出规则。

- 源位置：偏移基于原始输入字节，不对 BOM 或换行符作规范化。`UnclosedCompound` 指向最内层未闭合的开启符，span 延伸至 EOF。对于 `InvalidUtf8`，span 起点 MUST 为首个无效序列。
- 语料库：由 340 增至 427 个 fixtures——新增 75 个 `invalid` 诊断用例和 12 个 `valid` 回归用例。无效用例可带 `expected_location` oracle，runner 必须检查。
- [`versions/0.9/regressions/`](versions/0.9/regressions/) 下的补充 API 回归向量，不构成第六个一致性类别。

