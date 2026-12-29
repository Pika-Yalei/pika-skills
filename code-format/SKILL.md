---
name: code-format
description: Review or format Java and MyBatis mapper XML under project and local coding rules. Use for full repositories, files, working tree changes, staged or PR checks, optional MySQL lint, IDEA inspections, CloudCanal canal-format previews and confirmed IDEA Reformat Code.
---

# Java 与 MyBatis 代码格式

先读目标仓库及文件路径上适用的 `AGENTS.md`，确认项目格式化配置。遵循用户明确要求和项目规则。

## 确认范围并运行检查

单独调用 `$code-format` 或只要求检查时，仅读取并报告问题。每次 Java 检查都运行[本技能的检查器](scripts/check_java_format.py)。使用 Python 3.10+ 和项目支持的 JDK 17+，确保 `java` 与 `javac` 可用。在每个目标 Git 仓库中分别执行，或加 `--repo DIR` 指定仓库。其他项目同时使用自身检查器，只采纳适用的团队规则。

工作区有 Java 检查目标且仓库根目录存在 `.idea` 时，默认启动 IDEA 离线检查。**项目不可信或信任状态未知时，必须加 `--no-idea`**。用 `--help` 查看完整选项。

```sh
python3 -B ~/.codex/skills/code-format/scripts/check_java_format.py
```

| 检查范围 | 追加参数与注意事项 |
| --- | --- |
| 当前改动 | 默认检查工作区相对 HEAD 的最终内容，含已暂存、未暂存和未跟踪的 Java 与 MyBatis XML。 |
| 指定文件 | 每个文件追加一次 `--file PATH`，使用仓库相对路径或绝对路径。默认检查改动，检查整个文件用 `--all --file PATH`。 |
| 全仓检查 | `--all` 检查工作区中已跟踪和未被 Git 忽略的未跟踪文件，跳过已删除文件和符号链接。与暂存区、提交范围、格式预览互斥。 |
| 排除路径 | 可重复传入 `--exclude PATH`，也会读取对应工作区、暂存区或目标提交根目录的 `.java-format-ignore`。每行一个仓库相对文件或目录，按字面匹配，忽略空行和以 `#` 开头的注释。排除规则对显式 `--file` 也生效，不影响格式预览。 |
| 提交前 | `--staged` 只读暂存区。保留部分暂存，不重置或重新暂存文件。 |
| PR 或提交范围 | `--base REF` 从共同祖先比较至 HEAD，可用 `--head REF` 指定目标提交。 |
| 单表查询 | Pay 的 Mapper 默认检查。其他项目有单表要求时才加 `--single-table`，检查 JOIN 和子查询。 |
| MySQL 脚本 | 仅对 MySQL 输入加 `--mysql`，在所选范围内检查 `.sql` 文件并给出警告。混合方言仓库用 `--file` 限定目标。 |

## 格式化与 IDEA 预览

- 用户明确要求修改时，仅在授权范围内修改并检查差异。仅整理格式时保持行为和接口契约，业务或结构调整单独报告。
- 单独要求 Java 格式化时，先在工作区运行以下只读预览。多个文件重复 `--file`，展示 Eclipse 格式化、字段和语句间距调整的完整 diff，包括改动行之外的变化。该命令不替代常规检查。
  ```sh
  python3 -B ~/.codex/skills/code-format/scripts/check_java_format.py --format-preview --file PATH
  ```
- 核对项目的 `.idea/eclipseCodeFormatter.xml`、`codeformat.xml` 和所选配置（CloudCanal 通常使用 `canal-format`）。找不到 IDEA Eclipse Formatter 的 `eclipse.jar` 时可设 `CC_ECLIPSE_FORMATTER_JAR`。若 IDEA 使用不同的格式化器或脚本无法预览，执行 IDEA 格式化前先获取 IDEA 自身的预览。
- 逐处核对为固定参数换行而增加的 `//`，保留解释性注释。提取具名布尔变量、拆分复杂实参等代码修改单独审查。
- 运行 IDEA **Reformat Code** 或扩大批量格式化范围前，展示文件、选区和拟议差异，确认范围。对已确认整文件格式化的目标清除选区后逐个执行。用户限定选区或改动行时严格遵守。补齐 IDEA 遗漏的已确认空行调整，复跑预览和常规检查。

## IDEA 检查与结果复核

- 可信项目默认使用[内置配置](scripts/idea-default.xml)，可用 `IDEA_INSPECT` 指定 `inspect.sh`。IDEA 扫描整个项目，检查器按选定文件和行过滤报告。只需源码检查时使用 `--no-idea`。
- `--idea-profile PROFILE.xml` 指定自定义配置，`--idea-report PATH` 直接导入同一工作区最新的 XML 报告或报告目录。两者和 `--no-idea` 三选一。暂存区、提交范围和格式预览均不启动 IDEA，也不导入报告。
- 范围内的 IDEA 错误会导致检查失败。启动器缺失或执行失败时，继续完成源码检查并返回 `2`。报告 IDEA 未完成的原因，不能用跳过 IDEA 后的结果代替完整检查。
- 列出检查文件及问题的文件名和行号，区分失败项、警告和未完成项。常规检查退出码 `0` 表示无失败项，仍可能有警告或跳过项，`1` 表示发现违规，`2` 表示检查未完成。单独说明因环境缺失跳过的检查。预览退出码 `0` 只表示成功生成预览。
- 处理警告前核实框架隐式读写、动态 JSON 键和外部契约。无需 IDEA 即可提示变更顶层类中所有直接调用均丢弃返回值的私有方法。重载、接收者不明确或方法引用等情形需人工核实。
- 逐条核实脚本输出，尤其是控制块后的末尾 `return`、整个类的字段间距和访问修饰符。另行检查注释语言、Mapper 方法与 SQL 映射、Lombok 和复杂 Stream 等脚本未完全覆盖的规则。

## 注释语言

- 新增或修改注释时只用英文，禁止写中文注释。此规则适用于 Java 行注释、块注释、Javadoc、MyBatis XML 注释和 SQL 注释。
- 检查时报告新增或修改的中文注释所在的文件和行号。保留与本次改动无关的已有注释。

## 本地 Java 约定

- 顶层类必须显式声明为 `public`，默认不加 `final`。例如写作 `public class PendingRollbackRows`。确有禁止继承的设计约束时，说明理由再保留 `final`。
- 所有 Java 接口禁止声明 `default` 方法，生产代码和测试代码都适用。空实现、转发重载和带业务逻辑的默认实现均按错误处理。需要保留的方法只声明签名，由实现类提供行为。仅用于转发参数的重载应核对调用点，优先让调用方直接传参。检查时报告位置，单纯格式化时不自动改动接口契约。
- 接口中声明的公开方法（包括抽象方法和 `static` 方法）必须省略 `public`。检查时报告显式声明的 `public`，格式化时删除它。保留顶层接口声明的 `public`。接口私有方法仍须显式写 `private`。
- MyBatis 和 MyBatis-Plus 的 Mapper 接口只允许声明直接对应 SQL 映射的抽象方法。禁止在接口中编写 `default`、`static`、`private` 或其他带方法体的方法，即使只是转调另一个 Mapper 方法。参数处理、调用封装、结果转换和业务逻辑放在调用方或 Service 层。检查时逐个核对 Mapper 方法，报告违规方法的文件、行号和迁移建议。
- 检查器根据 `@Mapper`、MyBatis-Plus `BaseMapper`、包名和导入识别 Mapper 方法体，排除显式标注的 MapStruct 接口。使用自定义父接口或扫描配置时，人工核对实际归属和 SQL 映射。
- 其他方法（包括实现类中的接口实现方法）必须显式声明 `public`、`protected` 或 `private`，按调用范围选择最小可用权限。检查生产代码和测试代码，覆盖静态、抽象、泛型和多行方法声明。构造函数按下方构造规则处理，注解元素不按普通方法检查。
- 涉及可见性或继承约束的修改需复核调用关系，禁止机械地把所有方法改成 `public`。

- Lombok 只允许使用 `@Getter`、`@Setter` 和 `@Data`。同一类中多个字段使用相同的访问器时，在类上统一标注一次，避免逐字段重复标注。合并前检查访问范围，特别留意内部资源和可变状态。
- 所有手写构造函数必须显式声明 `public`、`protected` 或 `private`，不得省略访问修饰符。枚举构造函数显式写 `private`。已有明确访问级别的构造函数保留原权限，缺失时按调用范围选择，保持参数顺序和初始化逻辑。无需为隐式默认构造函数额外生成代码。禁止使用 Lombok 生成构造函数，包括通过 `@Data` 隐式生成所需参数构造函数。只需要访问器时优先使用 `@Getter` 和 `@Setter`。

- 引用类时用 import 和简单类名，遇到同名冲突才使用限定名。内部类型可写为 `Map.Entry`，通常导入外部类。
- `if`、`for`、`while`、`switch`、`try`、`synchronized` 等结构结束后，如果同作用域还有语句或独立代码块，在右花括号后留一行空行。位于作用域末尾时无需额外空行。紧接当前方法或代码块末尾的 `return` 时不留空行，这条优先。`else`、`catch`、`finally` 和 `do ... while` 内部的连接处不插空行。
- 相邻的 Java 字段声明之间必须恰好留一行空行，禁止紧凑排列。生产代码和测试代码均适用，包括常量、普通字段和注入字段。下一个字段有注解、Javadoc 或说明注释时，空行放在它们之前，注解与字段声明保持相连。枚举常量、record 组件和方法内局部变量不属于字段声明。
- 新增或修改任一字段时，统一整理该字段所在类的全部相邻字段间距，包括被方法或内部类隔开的各组字段。即使改动字段两侧已有空行，也要检查并补齐或删减其他字段之间的空行。增量检查按声明字段的类独立计算范围，只改方法时不扩大检查范围。只读检查仅报告问题。
- 使用独立的顶层 `public class` 承载数据，避免新增 `record` 或内部类。优先使用实例方法，保留常量、`main` 和已有静态契约等必要的 `static`。简单单行调用优先复用项目工具。
- 遍历、筛选、转换、分组和汇总数据时，能用 `for` 循环清楚表达的，优先用 `for` 循环。用前置判断和 `continue` 跳过无需处理的元素，减少嵌套。
- 不要写复杂的 Stream 表达式。遇到嵌套 Stream、多层收集器或在 Lambda 中处理多个业务分支时，用 `for` 循环分步处理。检查时指出这类写法并建议改法，仅做格式整理时保留原有逻辑结构。
- 优先调整现有签名或调用方式。为保留公开 API 兼容性或满足明确的外部调用需求时，可以新增重载。

## SQL 与验证

- SQL 负责必要的查询、过滤、排序、分页与增删改。审批、权限资格、状态推进、跨表结果组合和 JSON 解析使用简单查询，再在 Java 中批量处理、合并或去重。避免用多层子查询、复杂 `EXISTS`、`CASE` 或 SQL JSON 函数拼装业务逻辑。保留数据库侧保证并发一致性的行锁、乐观锁和原子更新条件。
- 新增独立的 MyBatis `resultMap` 时，若既无历史映射也找不到同目录中负责该表的 `*Mapper.xml`，手动对照表结构核实持久化列。无法取得表结构时说明缺少的验证。
- CloudCanal 的 MyBatis XML 按适用的项目规则在 CDATA 中写 SQL 比较符。
- 修改后检查实际差异，按改动范围运行已有测试、编译或相关运行验证。新增测试类遵循用户和项目规定。
