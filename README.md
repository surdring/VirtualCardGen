# VirtualCardGen

一个用于生成**虚拟银行卡信息**的 Python 小工具，主要用于测试、演示和占位数据场景，不用于真实支付。

目前支持两种模式：

- **新加坡模式 (sg)**：生成新加坡虚拟银行卡（Orchard 区地址）。
- **美国模式 (us)**：根据 BIN 模板生成美国风格卡号 + 美国姓名地址（与 `cursor-auto-fill.user.js` 逻辑一致）。

> 注意：所有卡号和信息均为虚构，仅保证格式和校验规则，不对应任何真实账户。

---

## 环境准备

在项目根目录执行：

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\activate

pip install -r requirements.txt
```

---

## 1. 使用现有 CLI 生成虚拟银行卡

入口脚本：`src/main.py`

### 1.1 新加坡模式（默认）

生成 10 张新加坡虚拟卡（默认，文本输出）：

```bash
python src/main.py
```

或显式指定：

```bash
python src/main.py --mode sg --count 5
```

以 JSON 形式输出：

```bash
python src/main.py --mode sg --count 5 --json
```

写入文件（如果 `--output` 是目录，则按当前时间自动命名）：

```bash
# 文本文件，文件名如 virtual_cards_YYYYMMDD_HHMMSS.txt
python src/main.py --mode sg --count 10 --output .

# JSON 文件，文件名如 virtual_cards_YYYYMMDD_HHMMSS.json
python src/main.py --mode sg --count 10 --json --output .
```

### 1.2 美国模式（us）

美国模式会使用一个 **BIN 模板字符串**，按 Luhn 规则补全卡号，并生成：

- 16 位卡号
- 有效期：`MM/YY`（未来 1–2 年）
- 3 位 CVV
- 随机美国姓名
- 美国地址（街道、城市、州、邮编）

示例（使用默认 BIN 模板）：

```bash
python src/main.py --mode us --count 3
```

自定义 BIN 模板（`x` 位置将随机填充数字）：

```bash
python src/main.py --mode us \
  --bin-mask 559888035xxxxxxx \
  --count 5 --json
```

同样支持写入文件：

```bash
python src/main.py --mode us --bin-mask 559888035xxxxxxx \
  --count 10 --json --output .
```

---

## 2. 直接使用 us_card_gen.py

如果你只想单独用“美国风格卡生成器”，可以直接调用根目录的 `us_card_gen.py`：

```bash
python us_card_gen.py --bin-mask 559888035xxxxxxx --count 5
```

JSON 输出：

```bash
python us_card_gen.py --bin-mask 559888035xxxxxxx --count 5 --json
```

---

## 3. 随机种子（可选）

为方便调试/复现，你可以通过环境变量固定随机种子：

```bash
# Windows PowerShell 示例
$env:VIRTUAL_CARD_SEED = 123
python src/main.py --mode sg --count 5
```

同一个种子 + 相同参数，生成结果会保持一致；不设置时，每次运行都会得到不同的数据。

---

## 4. 目录结构简介

```text
VirtualCardGen/
├── src/
│   ├── main.py                 # CLI 入口
│   └── virtual_card/
│       ├── __init__.py
│       ├── card_generator.py   # 新加坡卡号/有效期/CVV 生成
│       ├── address_generator.py# 新加坡 Orchard 区地址生成
│       ├── cli.py              # CLI 参数解析与输出
│       └── us_data.py          # 美国姓名/地址字典
├── us_card_gen.py              # 独立的美国卡生成脚本
├── specs/                      # Spec Kit 相关规范与任务
├── .specify/                   # Spec Kit 内部文件
├── requirements.txt
└── README.md
```

---

## 5. 再次强调

- 所有生成的银行卡信息 **仅供测试/演示** 使用，不可用于真实支付或任何违法用途。
- 卡号虽然通过 Luhn 等校验，但并不对应真实银行账户。
