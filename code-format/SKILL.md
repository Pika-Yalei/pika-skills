---
name: code-format
description: Review or format Java and MyBatis mapper XML using the applicable AGENTS.md coding rules. Use for Java formatting, changed-file style checks, or CloudCanal canal-format reviews and IDEA reformatting.
---

# Java 与 MyBatis 代码格式

先读目标仓库及文件路径上适用的 `AGENTS.md`，并确认相关格式化配置。按用户明确要求和项目规则处理。当前的 `~/.codex/AGENTS.md` 是下列本地约定的维护来源。

## 确认范围

- 单独调用 `$code-format` 或只要求检查格式时，检查当前 checkout 中已暂存、未暂存和未跟踪的 Java 与 MyBatis mapper XML，列出文件和带行号的问题。用户指定文件或比较范围时按指定范围检查。
- 用户明确要求修改格式时，在授权范围内修改并检查差异。若要另外运行 IDEA **Reformat Code** 或对更多文件执行批量格式化，先展示涉及的文件、选区和拟议差异，明确范围后再执行。仅整理格式时保持行为与接口契约，涉及业务或结构调整的发现留在审查结果里。

## 注释语言

- 新增或修改注释时只用英文，禁止写中文注释。此规则适用于 Java 行注释、块注释、Javadoc、MyBatis XML 注释和 SQL 注释。
- 检查时报告新增或修改的中文注释所在的文件和行号。保留与本次改动无关的已有注释。

## CloudCanal 自动检查

在每个目标 CloudCanal 仓库中运行。使用当前本地 checkout。

```sh
python3 -B ~/.codex/skills/code-format/scripts/check_java_format.py
```

- 检查 PR 提交范围时加 `--base <ref>`，需要指定提交时再加 `--head <ref>`。也可用 `--repo <path>` 指定 checkout。
- Java 布局和参数检查用项目支持的 JDK，脚本要求 JDK 17 或更新版本。Eclipse 格式预览使用项目的 `canal-format` 配置和 IDEA Eclipse Formatter。如果脚本找不到已安装的 `eclipse.jar`，可用 `CC_ECLIPSE_FORMATTER_JAR` 指定路径。
- 对照项目规则和本地约定逐条核实输出。尤其要复核终止 `return` 前的空行，同时检查脚本遗漏的块间距和结构规则。报告实际检查结果及因环境缺失而跳过的检查。其他项目使用其自身的检查器和团队规则。

## 本地 Java 约定

- 顶层类必须显式声明为 `public`，默认不加 `final`。例如写作 `public class PendingRollbackRows`。确有禁止继承的设计约束时，说明理由再保留 `final`。
- 接口中声明的公开方法（包括抽象方法、`default` 方法和 `static` 方法）必须省略 `public`。检查时报告显式声明的 `public`，格式化时删除它。保留顶层接口声明的 `public`。接口私有方法仍须显式写 `private`。
- MyBatis 和 MyBatis-Plus 的 Mapper 接口只允许声明直接对应 SQL 映射的抽象方法。禁止在接口中编写 `default`、`static`、`private` 或其他带方法体的方法，即使只是转调另一个 Mapper 方法。参数处理、调用封装、结果转换和业务逻辑放在调用方或 Service 层。检查时逐个核对 Mapper 方法，报告违规方法的文件、行号和迁移建议。
- 其他方法（包括实现类中的接口实现方法）必须显式声明 `public`、`protected` 或 `private`，按调用范围选择最小可用权限。检查生产代码和测试代码，覆盖静态、抽象、泛型和多行方法声明。构造函数按下方构造规则处理，注解元素不按普通方法检查。
- 每次 Java 检查均使用本技能的 `check_java_format.py` 复核上述声明规则。非 CloudCanal 项目仅采用适用的检查项。涉及可见性或继承约束的修改需复核调用关系，禁止机械地把所有方法改成 `public`。

- Lombok 只允许使用 `@Getter`、`@Setter` 和 `@Data`。同一类中多个字段使用相同的访问器时，在类上统一标注一次，避免逐字段重复标注。合并前检查访问范围，特别留意内部资源和可变状态。
- 所有手写构造函数必须显式声明 `public`、`protected` 或 `private`，不得省略访问修饰符。枚举构造函数显式写 `private`。已有明确访问级别的构造函数保留原权限，缺失时按调用范围选择，保持参数顺序和初始化逻辑。无需为隐式默认构造函数额外生成代码。禁止使用 Lombok 生成构造函数，包括通过 `@Data` 隐式生成所需参数构造函数。只需要访问器时优先使用 `@Getter` 和 `@Setter`。

- 引用类时用 import 和简单类名，遇到同名冲突才使用限定名。内部类型可写为 `Map.Entry`，通常导入外部类。
- `if`、`for`、`while`、`switch`、`try`、`synchronized` 等结构结束后，如果同作用域还有语句或独立代码块，在右花括号后留一行空行。位于作用域末尾时无需额外空行。紧接当前方法或代码块末尾的 `return` 时不留空行，这条优先。`else`、`catch`、`finally` 和 `do ... while` 内部的连接处不插空行。
- 类内连续的同类字段（如 `@Resource` 注入字段、常量或实例字段）空行风格必须整体一致：要么整组都有空行，要么整组都没有空行，不可只给新增/改动字段补空行导致混排。在存量紧凑字段块中局部增改字段时，优先跟随该组既有紧凑风格；若统一加空行，则对该分组全部字段一起调整。
- 使用独立的顶层 `public class` 承载数据，避免新增 `record` 或内部类。优先使用实例方法，保留常量、`main` 和已有静态契约等必要的 `static`。简单单行调用优先复用项目工具。
- 遍历、筛选、转换、分组和汇总数据时，能用 `for` 循环清楚表达的，优先用 `for` 循环。用前置判断和 `continue` 跳过无需处理的元素，减少嵌套。
- 不要写复杂的 Stream 表达式。遇到嵌套 Stream、多层收集器或在 Lambda 中处理多个业务分支时，用 `for` 循环分步处理。检查时指出这类写法并建议改法，仅做格式整理时保留原有逻辑结构。
- 优先调整现有签名或调用方式。为保留公开 API 兼容性或满足明确的外部调用需求时，可以新增重载。

## SQL 与验证

- SQL 负责必要的查询、过滤、排序、分页与增删改。审批、权限资格、状态推进、跨表结果组合和 JSON 解析使用简单查询，再在 Java 中批量处理、合并或去重。避免用多层子查询、复杂 `EXISTS`、`CASE` 或 SQL JSON 函数拼装业务逻辑。保留数据库侧保证并发一致性的行锁、乐观锁和原子更新条件。
- CloudCanal 的 MyBatis XML 按适用的项目规则在 CDATA 中写 SQL 比较符。
- 修改后检查实际差异，按改动范围运行已有测试、编译或相关运行验证。新增测试类遵循用户和项目规定。
