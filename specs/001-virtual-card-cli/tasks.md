---

description: "Task list for SG Virtual Card CLI implementation"
---

# Tasks: SG Virtual Card CLI

**Input**: Design documents from `/specs/001-virtual-card-cli/`  
**Prerequisites**: plan.md (required), spec.md (required for user stories); research.md, data-model.md, contracts/, quickstart.md (optional)

**Tests**: 根据宪章建议，对核心生成逻辑（卡号、有效期、CVV、地址/邮编）编写单元测试，并对 CLI 输出编写少量集成测试。

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and基本结构搭建

- [ ] T001 Create base project structure per implementation plan in `src/` and `tests/` directories
- [ ] T002 Initialize Python package for virtual card logic in `src/virtual_card/__init__.py`
- [ ] T003 [P] Create CLI entry point script `src/virtual_card/cli.py` and top-level launcher `src/main.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 核心基础设施完成后，才能开始实现各个用户故事

- [ ] T004 Create dependency definition file `requirements.txt` with optional `Faker` and basic testing dependency (e.g. `pytest`)
- [ ] T005 [P] Implement Luhn checksum helper and basic card number format constants in `src/virtual_card/card_generator.py`
- [ ] T006 [P] Implement random seeding utilities (including optional fixed-seed support for debugging) in `src/virtual_card/card_generator.py`
- [ ] T007 Setup Python test framework configuration (e.g. `pytest.ini` or `tests/__init__.py`) for the project

**Checkpoint**: Foundation ready - card/address 生成逻辑和测试框架已具备，可以开始围绕用户故事实现具体功能。

---

## Phase 3: User Story 1 - 生成一张新加坡虚拟银行卡 (Priority: P1) 🎯 MVP

**Goal**: 单次命令行调用即可生成一套完整的虚拟银行卡信息并打印到终端。

**Independent Test**: 运行一次 CLI，检查输出包含所有字段且格式正确；多次运行时结果有差异。

### Tests for User Story 1 (核心逻辑测试)

- [ ] T008 [P] [US1] Add unit tests for card number generation (length, numeric-only, passes Luhn) in `tests/unit/test_card_generator.py`
- [ ] T009 [P] [US1] Add unit tests for expiry date and CVV generation rules in `tests/unit/test_card_generator.py`
- [ ] T010 [P] [US1] Add unit tests for address and postal code basic structure in `tests/unit/test_address_generator.py`

### Implementation for User Story 1

- [ ] T011 [P] [US1] Implement card number, expiry and CVV generation functions in `src/virtual_card/card_generator.py`
- [ ] T012 [P] [US1] Implement Singapore Orchard Road area address and postal code generator (with optional Faker fallback) in `src/virtual_card/address_generator.py`
- [ ] T013 [US1] Implement CLI output formatting to print full virtual card info (all fields with labels) in `src/virtual_card/cli.py`
- [ ] T014 [US1] Wire top-level entry `src/main.py` to call `virtual_card.cli.main()` and exit with proper status codes

**Checkpoint**: User Story 1 is fully functional and可以独立测试：一次命令生成一套完整的虚拟银行卡信息。

---

## Phase 4: User Story 2 - 连续生成多套不同的虚拟卡 (Priority: P2)

**Goal**: 在多次运行 CLI 时，生成结果具有足够随机性，避免高度重复。

**Independent Test**: 编写脚本或测试用例连续运行 CLI 多次（例如 50~100 次），统计卡号/组合重复率是否在可接受范围内。

### Tests for User Story 2

- [ ] T015 [P] [US2] Add integration test to run CLI multiple times and assert low duplication rate of generated card numbers in `tests/integration/test_cli_output.py`

### Implementation for User Story 2

- [ ] T016 [US2] Ensure card and address generators use sufficiently large random space and avoid trivial patterns in `src/virtual_card/card_generator.py` and `src/virtual_card/address_generator.py`
- [ ] T017 [US2] Expose optional random seed configuration (e.g., via environment variable or internal function parameter) to allow reproducible test runs while keeping default behavior fully random

**Checkpoint**: 在默认情况下多次运行工具可获得显著不同的结果，同时可以通过固定种子复现实验。

---

## Phase 5: User Story 3 - 便于人工阅读与拷贝使用 (Priority: P3)

**Goal**: CLI 输出对首次使用者也一目了然，字段标签清晰，易于复制到其他程序中使用。

**Independent Test**: 让测试人员在未读文档的情况下查看一次输出，判断是否能理解各字段含义并顺利复制需要的内容。

### Tests for User Story 3

- [ ] T018 [P] [US3] Add integration test to verify CLI output contains clear field labels (e.g., `Card Number`, `Expiry`, `CVV`) and no unexpected control characters in `tests/integration/test_cli_output.py`

### Implementation for User Story 3

- [ ] T019 [US3] Refine CLI layout, labels and spacing to optimize readability in `src/virtual_card/cli.py`

**Checkpoint**: 输出格式满足可读性和可复制性要求，适合直接粘贴到其他工具或表单中。

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: 覆盖文档、性能和跨用户故事的改进。

- [ ] T020 [P] Create quickstart guide with installation and usage examples in `specs/001-virtual-card-cli/quickstart.md`
- [ ] T021 [P] Update project root `README.md` to document VirtualCardGen purpose, safety disclaimers and basic usage
- [ ] T022 [P] Add additional unit tests for edge cases (e.g., boundary years for expiry, invalid seed handling) in `tests/unit/` as needed
- [ ] T023 Perform code cleanup and minor refactors in `src/virtual_card/` for clarity and maintainability

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - 强依赖于 US1 的核心生成逻辑已经稳定
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - 轻度依赖于 US1 的输出字段已经确定

### Within Each User Story

- Tests for generators SHOULD be written before or与实现同步进行
- Models/生成函数 before CLI formatting
- Core implementation before integration-level随机性/可读性改进
- Story complete before moving to next priority

### Parallel Opportunities

- 所有标记为 [P] 的任务在文件和依赖不冲突的情况下可以并行执行。
- Setup 与 Foundational 中的部分任务（如依赖文件和测试配置）可以由不同开发者并行完成。
- US1 中针对 card/address 的单元测试与实现可以交叉并行（不同文件）。
- US2 和 US3 的测试任务可以在核心功能稳定后并行推进。

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. 完成 Phase 1: Setup
2. 完成 Phase 2: Foundational（核心生成基础设施和测试框架）
3. 完成 Phase 3: User Story 1（生成一张完整的虚拟银行卡并打印）
4. **STOP and VALIDATE**: 手动和自动测试 User Story 1 输出
5. 如果满足基本需求即可先行使用或分享初版工具

### Incremental Delivery

1. 完成 Setup + Foundational → 基础就绪
2. 添加 User Story 1 → 测试并验证 → 形成 MVP
3. 添加 User Story 2 → 提升多次运行时的随机性与稳定性
4. 添加 User Story 3 → 优化 CLI 可读性与可复制性
5. 最后执行 Polish 阶段，完善文档与额外测试

### Parallel Team Strategy

在多人协作时：

1. 小组先共同完成 Phase 1 + Phase 2
2. Foundational 完成后：
   - 开发者 A: 负责 US1 的生成逻辑与单元测试
   - 开发者 B: 负责 US1/US3 的 CLI 输出与可读性
   - 开发者 C: 负责 US2 的随机性测试与改进
3. 全部用户故事完成后，由任意一人执行 Polish 阶段，统一整理文档和小幅重构。
