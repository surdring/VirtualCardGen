# Implementation Plan: SG Virtual Card CLI

**Branch**: `001-virtual-card-cli` | **Date**: 2025-11-22 | **Spec**: ./spec.md
**Input**: Feature specification from `/specs/001-virtual-card-cli/spec.md`

## Summary

构建一个用于生成新加坡虚拟银行卡信息的 Python 命令行工具。用户在终端运行一次命令，即可得到一整套“看起来真实但完全虚构”的银行卡数据，包括：持卡人姓名、16 位卡号（符合预设规则）、有效期、CVV、国家、城市、详细地址和邮编。工具不依赖任何外部 API，完全本地运行，可选使用 Faker 等轻量依赖提升姓名/地址的真实感。

## Technical Context

**Language/Version**: Python 3.11（或当前项目默认 Python 3 版本）  
**Primary Dependencies**:
- 标准库：`random`, `datetime`, `textwrap`, `argparse`（可选）
- 可选第三方：`Faker`（用于姓名、地址等更真实的生成；如未安装则降级为内置简单列表）  
**Storage**: N/A（不持久化数据，不写入数据库或文件，仅在内存中生成并打印）  
**Testing**: `pytest`（推荐），也可使用标准库 `unittest`  
**Target Platform**: 跨平台命令行（Windows / macOS / Linux 终端）  
**Project Type**: single（单一小工具项目）  
**Performance Goals**:
- 单次运行从执行命令到看到完整输出的时间 < 1 秒（在普通开发机上）  
- 连续生成 100 张虚拟卡时，程序整体运行时间可接受（< 数秒级）  
**Constraints**:
- 严禁调用任何真实银行/支付相关外部 API 或 SDK；
- 不使用真实生产环境 BIN 列表或真实用户数据；
- 工具必须可在离线环境正常运行；
- 生成的数据必须“看起来真实”但不可用于真实交易或违法用途；
**Scale/Scope**:
- 单人或小团队维护的轻量工具；
- 预期场景为测试、演示或占位数据生成；
- 当前范围仅支持“单张卡一次性输出”的命令行模式。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

对照 `VirtualCardGen Constitution`：

- **数据真实性与合理性**：
  - 计划采用：
    - 卡号：自定义前缀 + Luhn 校验，保证长度与格式看起来像新加坡银行卡，但不复用真实 BIN 列表；
    - 地址/邮编：从一小组手工整理的 Orchard Road 区域示例中随机组合，或通过 Faker 的新加坡本地化配置生成，并做人工抽样检查；
  - Gate 结论：✅ 设计上可满足该原则，需在实现后通过单元测试和示例输出验证。

- **输出清晰可读**：
  - 计划采用固定标签 + 对齐格式，例如：`Card Number: xxxx`，`Expiry: MM/YY` 等；
  - 不输出原始 JSON（除非未来新增参数），默认模式以人类可读文本为主；
  - Gate 结论：✅ 计划明确，后续在 quickstart.md 中给出示例输出。

- **轻量化与本地执行**：
  - 仅依赖 Python + 可选 Faker；无数据库，无外部网络调用；
  - 主入口脚本尽量保持单文件或少量模块；
  - Gate 结论：✅ 完全符合。

- **不进行真实金融交易**：
  - 不集成任何支付/银行 SDK；
  - 在 README 与 quickstart 中强调“虚拟/模拟”用途与禁用场景；
  - Gate 结论：✅ 计划阶段无违反项，需在文档阶段落实明确声明。

- **可测试性与必要的可重复性**：
  - 计划为：
    - 卡号生成算法（含 Luhn 校验）写成独立函数并编写单元测试；
    - 将随机数种子暴露为可选命令行参数，用于调试与重复实验（不在默认场景中要求用户设置）；
  - Gate 结论：✅ 设计上满足，可在 tests/ 中实现。

综合 Gate 结论：
- 当前规划未发现与宪章冲突的设计；
- 需要在实现阶段特别注意“地址/邮编数据来源”和“示例输出/文档中的法律与道德声明”。

## Project Structure

### Documentation (this feature)

```text
specs/001-virtual-card-cli/
├── spec.md              # 功能规范（已生成）
├── plan.md              # 本文件（实现计划）
├── research.md          # Phase 0 研究结论（预留）
├── data-model.md        # Phase 1 数据模型设计（预留）
├── quickstart.md        # Phase 1 快速上手文档（预留）
├── contracts/           # 预留（本功能为本地CLI，无对外API，可为空）
└── checklists/
    └── requirements.md  # 规范质量检查清单（已生成）
```

### Source Code (repository root)

采用 **单项目结构**：

```text
src/
├── virtual_card/
│   ├── __init__.py
│   ├── card_generator.py      # 卡号、有效期、CVV 生成逻辑
│   ├── address_generator.py   # 新加坡地址与邮编生成逻辑
│   └── cli.py                 # 命令行入口与输出格式
└── main.py                    # 顶层入口，转发到 cli.main()

tests/
├── unit/
│   ├── test_card_generator.py
│   └── test_address_generator.py
└── integration/
    └── test_cli_output.py     # 端到端检查输出格式与字段完整性
```

**Structure Decision**: 采用单项目结构（src/ + tests/）。
- 所有核心逻辑放在 `virtual_card` 包中，便于将来作为库复用；
- `main.py` 仅负责命令行入口，保持尽量薄；
- 单元测试与集成测试分目录存放，便于日后扩展更多用例。

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

当前规划未发现违反宪章的复杂性引入，不需要在此表格中记录额外 justification。如未来引入更多模块或外部依赖，再在此处补充说明。

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
