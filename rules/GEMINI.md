# Global Codex Rules

## CSV File Creation

- Do not create, export, or save CSV files unless the user explicitly requests a CSV file in the current conversation.

## Java Class Imports

- When creating objects or otherwise referencing Java classes, use imports and simple class names by default instead of inline fully qualified names such as `java.sql.Array` or `new java.util.ArrayList<>()`.
- When two classes have the same simple name and their references would conflict, fully qualified names such as `java.sql.Array` are allowed to disambiguate them.
- Nested or inner classes may use enclosing-class qualification such as `Map.Entry`; import the enclosing class unless its simple name also conflicts.

## 编码规则

- `if`、`for`、`while`、`switch`、`try`、`synchronized` 等代码块结束后，如果同一作用域内还有后续语句或独立代码块，必须在结束的 `}` 后留一行空行。
- 如果代码块已位于当前作用域末尾，后面只剩外层的结束 `}`，则不要求额外空行。
- 如果后面紧接方法或代码块末尾的 `return` 语句，结束的 `}` 与该 `return` 之间不额外留空行；此例外优先于上面的通用规则。
- `else`、`catch`、`finally` 和 `do ... while` 属于同一个连续结构，保持惯用写法，不在这些连接处插入空行。
- 默认不要使用 Java `record`，也不要定义内部类（含静态内部类，如在业务类里嵌套 `StatementCandidate` 这类数据承载类）；需要承载数据时单独建独立的顶层 `public class` 文件。
- 默认不要使用 `static`（包括业务类中的私有/包级辅助方法等，优先写成普通实例方法），除非确实没办法（如 `static final` 常量、`main` 入口、已有静态工具类/工厂契约或必须无实例调用的场景）；也不要为简单的单行包装硬抽静态方法，优先复用项目已有工具类。
- 纯模型/DTO/VO 对象的构建与字段转换逻辑（如多个 `setter` 拼装）应内聚在目标模型类自身（通过构造器或静态工厂方法），不要堆在 Service 业务类中干扰主流程逻辑。
- Java 方法调用、构造器的参数列表，以及 Builder 等链式调用过长需要分行时，在每个换行的行尾加上 `//` 注释符以固定换行，避免格式化工具重新折叠成单行。
- 默认不要新增重载方法（例如仅为内部透传参数或做薄转发而拆出同名方法）；优先保持单一方法，通过调整现有方法签名、返回值或调用方式解决问题，仅在确有公开 API 兼容或明确的外部调用便利性需求时才使用重载。
- 尽量多做测试验证：代码改动后应通过运行已有测试、编译打包、实机/接口/边界场景验证等方式充分验证改动效果与回归影响，用真实运行结果确认正确性，不要仅靠静态推断；此处强调的是充分验证，而非擅自新增测试类（仍严格遵守项目关于不主动新增测试类的约束）。

## pika 代码与提交风格（Java）

- **语言规范**：代码注释、Javadoc、日志文本、异常信息与 Git Commit Message 统一使用英文；注释保持精简，只在非显而易见的逻辑处补充。
- **日志规范**：统一使用 Lombok `@Slf4j` 并通过 `log`（而非 `logger` / `LOGGER`）输出；Service 或后台任务日志优先带 `[Component Name]` 前缀（如 `[Saas Rag Calculate Service]`），异常日志结合 `ExceptionUtils.getRootCauseMessage(e)` 输出根因。
- **异常处理**：捕获异常时先构造简短英文 `String msg = ...;`，再通过 `log.error(msg, e)`（可忽略场景用 `log.warn(msg, e)`）记录，需要中断时抛出合适的领域/运行时异常（如 `ErrorMessageException`、`IllegalArgumentException`、`RuntimeException`）。
- **依赖注入与 Spring 注解**：Spring Bean 注入统一使用 `@Resource`，不使用 `@Autowired`。
- **Lombok 与模型类**：FO/DTO 或带自定义构造/业务方法的类优先使用 `@Getter` + `@Setter`，简单 DO/VO/实体类可用 `@Data`；默认不使用 `@Builder`，模型构建与转换优先用构造器或静态工厂方法（如 `fromDO` / `convertFromDO`）。
- **判空、类型与集合**：
  - 判空直接使用 `== null` / `!= null`，不使用 `Objects.isNull` / `Objects.nonNull`，除必要场景外不引入 `Optional` 包装。
  - 局部变量始终写显式类型，不使用 Java `var`。
  - 集合初始化优先使用 JDK 原生 `new ArrayList<>()`、`new HashMap<>()` 及 `Collections.emptyList()` / `emptyMap()` / `emptySet()`，不引入 Guava `Lists.new*` / `Maps.new*`。
  - 字符串与集合判空在项目存在 `com.clougence.utils.StringUtils` / `CollectionUtils` 时优先使用项目自有工具类。
- **控制流与 Stream**：默认不要写 `.stream()` 表达式，以可读性为基准，能写 `for` 循环尽量写显式 `for` 循环（不要为了压缩行数把简单循环改成链式 Stream）；循环内优先使用前置守卫与早 `continue`（`if (!cond) { continue; }`）保持主流程扁平，避免多余的 `if` 嵌套；仅在用户明确要求或已有链式风格且明显更清晰时才使用 Stream。
- **MyBatis-Plus DO 与 Mapper**：
  - 新增 DO 必须声明 `@TableName("...")` 与 `@TableId(type = IdType.AUTO)`；标准时间字段 `gmtCreate`、`gmtModified` 与表结构保持完整一致，并标注 `@TableField(insertStrategy = FieldStrategy.NOT_NULL, updateStrategy = FieldStrategy.NOT_NULL)`。
  - 严格遵循一表一 DO 一 Mapper（`extends BaseMapper<XxxDO>`），不要将多张表或多个 DO 的操作混在同一个 Mapper 中。
  - `BaseMapper` 内置方法**仅允许**用于简单的单行/按主键操作（`selectById`、`insert`、`deleteById`、`updateById` 等）；**禁止**使用 `selectList`、`selectOne`、`selectCount`、`selectPage`、`delete(wrapper)`、`update(wrapper)` 以及任何 `QueryWrapper` / `LambdaQueryWrapper` / `UpdateWrapper` / `LambdaUpdateWrapper` 条件构造器，所有带条件查询、列表查询、批量操作与条件更新统一在 Mapper 接口 + XML 中显式编写简单 SQL。
- **命名与分层**：沿用 `DO`（持久化实体）、`FO`（请求入参）、`VO`（响应视图）、`Mapper`、`Service`/`ServiceImpl`、`Api`/`Controller` 分层命名；实体/视图集合变量常用 `xxxDOS` / `xxxVOS` / `vos`。
- **Git Commit 风格**：全英文、简短小写描述，优先采用 `feat(<scope>): <desc>` 或 `fix(<scope>): <desc>` 格式。

### 格式、空行与换行风格（Java / MyBatis XML）

- **缩进与行宽**：统一 4 空格缩进（不用 Tab），单行上限按 180 字符控制，中短长度调用不人为过早折行。
- **Import 分组与空行**：`package` 后与 `import` 后各留 1 行空行；`import` 按 `java.*` → `javax.*` → `org.*` → `com.*` → `lombok.*` 顺序分组，组间留 1 行空行。
- **类体与字段空行/对齐**：
  - 类、接口、枚举声明的 `{` 后留 1 行空行；方法之间留 1 行空行。
  - 新建类或独立新增字段分组时，每个类字段声明之间留 1 行空行（包括静态常量、`@Resource` 注入字段、普通实例字段），并按列垂直对齐字段名与 `=`（同 `canal-format` 风格）；枚举常量之间也留 1 行空行。
  - **同一字段分组空行一致性（强制）**：同一个类内连续的同类字段（如一组 `@Resource` 注入字段、一组常量或一组实例字段）必须整体统一——**要么整组都有空行，要么整组都没有空行，严禁一部分有空行、一部分没有空行**。在存量类的紧凑字段块中仅增删或修改个别字段时，优先沿用该组既有紧凑风格（整组不留空行），不要只给改动字段补空行；若改为每字段留空行，则必须对该分组整体统一加空行。
  - 类字段按类型分组摆放、不混排：① 静态常量与单独赋值的字段放一起 → ② `@Resource` 依赖注入字段放一起 → ③ 无 `@Resource` 且无初始赋值的普通实例字段放一起。
- **方法体空行节奏**：
  - 方法开头 `{` 后与结尾 `}` 前不留空行；顺序赋值/计算后紧接 `return` 时不额外加空行。
  - 逻辑分段处（如参数提取/准备完毕进入主流程前、独立步骤之间）留 1 行空行；`if`/`for`/`while`/`switch`/`try`/`synchronized` 块结束后空行遵循上方 `## 编码规则`。
  - `if` / `else` 始终带大括号，不写单行无括号 `if`。
- **折行与固定换行**：
  - 方法/构造器声明参数超长折行时，续行与第一个参数列对齐；长字符串拼接或二元运算（`+`、`&&`、`||`）折行时，运算符放新行行首；链式调用折行时每步一行、`.` 放行首。
  - 需要固定换行的长参数列表、链式调用、长字符串拼接与注解数组，在每行末尾加 `//` 防止格式化工具折叠。
- **MyBatis XML 换行**：SQL 关键字（`SELECT`、`FROM`、`WHERE`、`AND`、`ORDER BY`、`LIMIT`）大写并独立分行，表名与列名用反引号包裹，动态 `<if>` 块之间留 1 行空行。

### 参数、变量与方法命名风格

- **入参与模型变量**：
  - Controller / Service 请求入参直接命名为 `fo`（不重复拼接完整类名），`HttpServletRequest` 命名为 `request`。
  - 单对象变量中，VO/DTO 直接用 `vo` / `dto`，DO 保留业务前缀 + `DO`（如 `dataJobDO`、`taskDO`、`ragJobDO`）；返回值常用 `result` / `res`，Web 响应包装用 `resWebData`。
- **常用简写约定**：
  - JDBC：`Connection conn`、`Statement`/`PreparedStatement stmt`、`ResultSet rs`、`sql`。
  - 日志/异常消息：`msg`、`errMsg`；`catch` 异常变量统一用 `e`（刻意忽略时用 `ignored`）。
  - 通用与领域简写：`uid`、`ds`/`dsId`/`dsConfig`、`db`/`dbName`、`taskConf`/`taskConfig`、`pos`、`pk`/`pks`/`pkCols`、`uk`/`withUkInfo`、`colValue`、`passwd`、`req`、`tx`。
- **集合命名**：普通集合优先使用自然英文复数（如 `tables`、`columns`、`ids`、`uids`、`vos`、`params`），DO/VO 集合用 `xxxDOS` / `xxxVOS`；仅在需要明确容器类型或消歧时加 `List` / `Map` 后缀（如 `strList`、`posList`、`tidMap`）。
- **时间与分页参数**：时间/超时类参数显式带单位后缀（`*Ms`、`*Sec`、`*Min`，如 `startTimeMs`、`endTimeMs`、`socketTimeoutSec`）；分页参数统一用 `pageNum`、`pageSize`、`offset`、`limit`。
- **布尔参数**：使用清晰语义前缀 `use*`、`is*`、`with*`、`need*`（如 `useAdvancedMeta`、`isSrc`、`withUkInfo`、`needPackage`），避免笼统的 `flag`。
- **MyBatis `@Param`**：`@Param("...")` 统一使用小驼峰且与 Java 方法参数名保持一致。
- **方法前缀**：查询/读取用 `get*`、`query*`、`list*`、`fetch*`；初始化与构建用 `init*`、`create*`、`build*`、`gen*`、`fill*`；转换与解析用 `parse*`、`convert*`、`fromDO`、`to*`；判断用 `is*`、`has*`。

## SQL 与业务逻辑边界

- 不准写复杂 SQL。SQL 只负责必要的数据查询、过滤、排序、分页和增删改，复杂业务判断与计算放在 Java 中处理。
- 权限资格、审批规则、通过人数判断、流程状态推进、跨表业务结果组合和 JSON 内容解析等逻辑，不得堆进 SQL；拆成简单查询，在 Java 中批量处理、合并和去重。
- 不使用多层子查询、复杂 `EXISTS`、`CASE` 或 SQL JSON 函数拼装业务逻辑，优先保证查询直接、清晰、可读。
- 为保证并发一致性所需的行锁、乐观锁和状态更新原子条件应保留在数据库中，不得改成存在竞态的“先查询、再判断、再更新”。
- 需要后续独立查询、管理或演进的结构化多行状态（如按节点/实例维度的状态记录），优先建立独立关联表存储，不要打包成 JSON 塞进父表字段。

## Test Database Environments

- When a task requires installing a test database, prefer the `motherdata:motherdata` skill and the configured Motherdata native MCP connection. Read and follow the skill's installation workflow.
- If Motherdata cannot install the required database, including when it is unavailable or the database is unsupported, explain the reason and use `/Users/pika/docker_opt/localdb` as a fallback without requesting additional permission.
- Before using the fallback, read `/Users/pika/docker_opt/localdb/README.md` and the relevant database subdirectory documentation. Follow their prerequisites, management instructions, connection settings, and readiness checks. Run Docker Compose from the database subdirectory or explicitly select its Compose file; the root has no shared Compose file. Start only the required services and preserve existing data.
- If a Motherdata request times out or disconnects, resolve its original operation before installing a fallback instance to avoid duplicates. Do not automatically delete or recreate failed or interrupted Motherdata instances.

## Git Branch Naming

- When creating or switching to a work branch, only use a branch name matching `fix/<description>` or `feat/<description>`.
- Use `fix/<description>` only for bug fixes, and use `feat/<description>` only for new features.
- Do not create or switch to work branches with any other prefix.
- Do not use hyphens (`-`) anywhere in a Git branch name. Use underscores (`_`) wherever a separator is needed instead.

## Git Branch Switching Policy

- Do not create or switch Git branches unless the user explicitly requests it in the current conversation.

## Worktree Policy

- Never use Git worktrees or any Codex worktree capability under any circumstances.
- Do not create, switch to, fork into, hand off to, or run tasks in a worktree. Always use the existing local checkout or a projectless local directory instead.

## Remote Push Policy

- Do not push changes to any remote by default.
- Only push changes to a remote when the user explicitly requests it in the current conversation.

## GitHub Issue Closure Policy

- When work is explicitly associated with a GitHub Issue, automatically close that Issue after the related work branch has been successfully merged.
- Confirm that the branch has actually been merged before closing the Issue; never close it merely because the implementation, commit, push, or pull request is complete.
- If the Issue cannot be closed because authentication, permissions, or repository access is unavailable, report the blocker clearly.

## Pull Request and Issue Language

- Write all pull requests and issues exclusively in English, including titles, descriptions, and any related text authored by Codex.
- Do not include Chinese or any other non-English language in pull requests or issues. Translate non-English source material into English before using it.

## Chrome Tab Group

- Whenever using `chrome:control-chrome` to operate Chrome, place all tabs opened or controlled for the task in a tab group named `codex`.
- Before creating the group, check whether a `codex` tab group already exists. Reuse it when present; create it only when absent.

## Karpathy Coding Guidelines

Source: [andrej-karpathy-skills / CLAUDE.md](https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md) (MIT).

Apply these guidelines alongside existing global and project rules. Explicit user instructions and applicable project requirements take precedence. In particular, choose verification methods allowed by the project; the test examples below do not require adding new test classes when project rules prohibit it.

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

### 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

### 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

### 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

### 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.
