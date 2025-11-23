# VirtualCardGen Constitution

<!--
Sync Impact Report
Version change: (none) -> 1.0.0
Modified principles: defined 5 concrete principles for VirtualCardGen
Added sections:
- Core Principles (project-specific content)
- Additional Constraints & Safety Requirements
- Development Workflow & Quality Gates
- Governance
Removed sections:
- All placeholder-only sections from the original template (no functional content removed)
Templates requiring updates:
- .specify/templates/plan-template.md ✅ Constitution Check section now implicitly refers to the principles in this document
- .specify/templates/spec-template.md ✅ No direct conflicts; specs must respect data真实性、安全性和可测试性原则
- .specify/templates/tasks-template.md ✅ No direct conflicts; tasks should reference principles when adding tests或安全检查
- .specify/templates/checklist-template.md ✅ Generic, can generate items based on这些原则
- .specify/templates/agent-file-template.md ✅ 将在后续由 plan 输出自动聚合，无需手动调整
Deferred TODOs: None
-->

## Core Principles

### I. Data Authenticity & Plausibility（数据真实性与合理性）

- 程序生成的姓名、地址、邮编和银行卡号格式必须“看起来真实且自洽”，但不能指向任何真实的
  银行账户或个人。
- 地址必须基于新加坡真实存在的地区（例如 Orchard Road 一带），采用合理的门牌号与街道组合。
- 邮编必须与生成的地区匹配，避免明显虚构或错误格式。
- 银行卡号应当符合模拟的新加坡银行卡规则（例如长度、前缀模式和 Luhn 校验等），
  但不得直接复用真实发卡行的生产 BIN 清单，也不得导入任何真实生产数据。

### II. Clear & Readable CLI Output（输出清晰可读）

- 程序为命令行工具，所有信息必须以结构化、清晰的键值对或表格形式输出，方便人眼阅读。
- 每一条关键字段（姓名、国家、城市、地址、邮编、卡号、有效期、CVV）必须有明确的字段名，
  禁止只输出“裸值”让用户猜含义。
- 发生错误或异常时，输出必须简洁明了，说明问题原因和可能的解决方式，避免技术术语堆砌。

### III. Lightweight & Local-Only Implementation（轻量化与本地执行）

- 优先使用 Python 标准库完成功能，仅在确有明显收益时才引入少量第三方依赖（如 Faker）。
- 程序必须可以在离线环境下工作，不依赖任何外部 HTTP API 或远程服务。
- 启动速度应尽可能快，避免复杂框架或多进程架构；脚本单文件或简单模块结构为优先选择。

### IV. Safety: No Real Financial Transactions（安全：不进行真实金融交易）

- 本项目严格限定为“虚拟银行卡信息生成演示工具”，不得用于任何真实支付、开户或
  交易场景。
- 生成的信息必须带有明显的“虚拟/模拟”语义（在文档或界面中说明），避免误导用户认为
  这些卡片可以在真实银行或支付渠道中使用。
- 程序不得接入任何支付网关、银行 SDK 或第三方支付 API；如未来确有需要，必须先在宪章中
  修订安全要求并进行版本升级。

### V. Testability & Determinism Where Needed（可测试性与必要的可重复性）

- 关键生成逻辑（例如卡号算法、有效期生成规则）应当通过单元测试覆盖，确保不会产生明显
  错误或无效结果。
- 在需要复现实验结果或调试问题时，程序应支持通过固定随机种子实现可重复的输出。
- 在不指定种子的默认使用场景下，每次运行依然应生成不同的、合理的新数据，保持工具的实用性。

## Additional Constraints & Safety Requirements

- 所有示例、文档和 README 必须明确标注：这是一个模拟/测试用途的虚拟银行卡生成工具，
  生成的数据不能用于任何违法或金融欺诈用途。
- 如需展示示例输出，示例中的卡号和持卡人信息必须是明显虚构的，且与现实世界无可识别关联。
- 不得在代码仓库中保存任何真实用户数据、真实银行卡信息或可能被误认为真实的数据样本。
- 如未来新增功能涉及日志记录或历史记录缓存，必须确保不持久化用户输入的真实敏感信息。

## Development Workflow & Quality Gates

- 在新增或修改功能前，开发者必须检查是否符合“核心原则”与“安全约束”章节的要求，如果
  有冲突，需要先修改设计或在本宪章中通过正式流程更新原则。
- 对生成算法（姓名、地址、卡号、有效期、CVV）进行重大修改时，应：
  - 更新相应的单元测试或示例；
  - 进行一次人工抽样检查，确认结果依然合理且不涉及真实数据；
  - 在变更说明或提交信息中标注影响范围。
- 对外接口形式（命令行参数、输出字段）如有改变，必须保持向后兼容，或在 README 中清晰
  记录破坏性变更并提供迁移指引。

## Governance

- 本宪章是 VirtualCardGen 项目开发的最高行为准则，优先级高于个人习惯或临时约定。
- 任何对核心原则、安全约束或治理规则的实质性修改，都必须：
  - 在本文件中更新对应章节；
  - 根据变更影响选择合适的语义化版本号升级：
    - MAJOR：移除或根本性重写某个原则，导致既有实践需要大范围调整；
    - MINOR：新增原则或显著扩展现有原则的指导内容；
    - PATCH：文字澄清、错别字修正、不改变含义的小修改。
- 修改宪章时，需同步检查以下文件是否受影响：
  - `.specify/templates/plan-template.md` 中的 Constitution Check
  - `.specify/templates/spec-template.md` 中的约束与成功标准
  - `.specify/templates/tasks-template.md` 中的测试与安全相关任务示例
  - `.specify/templates/checklist-template.md` 生成的检查项
  - `.specify/templates/agent-file-template.md` 中的项目级开发指南
- 每次对宪章进行修改后，必须更新下方的版本号与日期字段，以便后续追踪。

**Version**: 1.0.0 | **Ratified**: 2025-11-22 | **Last Amended**: 2025-11-22

