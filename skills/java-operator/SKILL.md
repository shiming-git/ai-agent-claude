---
name: java-operator
description: Java 开发环境操作技能，处理 javac 编译、java 运行、JAR 打包、Maven/Gradle 构建、JVM 调试与诊断。Use when the user asks to compile, run, package, build, debug, profile, or troubleshoot Java projects and Java toolchains.
---

# Java Operator

## 适用范围

用于以下场景：
- 编译和运行单个 Java 程序
- 构建 Maven 或 Gradle 项目
- 打包和运行 JAR
- 查看 Java / Maven / Gradle 版本与环境
- 做 JVM 调试、线程、堆、GC 诊断
- 排查常见 Java 构建和运行问题

## 技能结构

```text
skills/java-operator/
├── SKILL.md
└── scripts/
    ├── detect_project.py
    ├── check_toolchain.py
    ├── suggest_commands.py
    └── requirements.txt
```

## 优先使用脚本

当任务是“识别项目、检查环境、建议命令”时，优先执行 `scripts/` 下的脚本，而不是手动凭空判断：

```bash
# 检测项目类型
python scripts/detect_project.py .

# 检查 Java / Maven / Gradle 工具链
python scripts/check_toolchain.py

# 根据项目类型给出建议命令
python scripts/suggest_commands.py . build
python scripts/suggest_commands.py . run
python scripts/suggest_commands.py . test
```

## 先做什么

收到请求后，先判断当前任务属于哪一类：
1. `单文件 / 简单程序`：优先使用 `javac` 和 `java`
2. `Maven 项目`：优先使用 `mvn`
3. `Gradle 项目`：优先使用 `gradle` 或 `./gradlew`
4. `已打包 JAR`：优先使用 `java -jar`
5. `调试 / 性能诊断`：优先使用 `jps`、`jstack`、`jmap`、`jstat`、`jcmd`

## 默认工作流程

1. 先运行项目识别脚本：
   - `python scripts/detect_project.py .`
2. 再运行工具链检查脚本：
   - `python scripts/check_toolchain.py`
3. 需要构建或运行建议时，使用：
   - `python scripts/suggest_commands.py . build`
   - `python scripts/suggest_commands.py . run`
4. 在脚本结果基础上，选择最小必要命令执行，不要一上来堆复杂参数
5. 出错时先给出最可能原因，再执行进一步诊断
6. 涉及性能或生产排查时，先取只读信息，再决定是否导出 heap dump 等重操作

## 推荐默认命令

### 单文件

```bash
javac Main.java
java Main
```

### Maven

```bash
mvn clean package
java -jar target/*.jar
```

### Gradle

```bash
./gradlew clean build
java -jar build/libs/*.jar
```

### 诊断

```bash
jps -l
jstack <pid>
jmap -heap <pid>
jstat -gcutil <pid> 1000 10
```

## 决策规则

### 构建工具选择

- 优先使用项目自带工具，不替用户切换技术栈
- Gradle 项目优先 `./gradlew`，不要默认全局 `gradle`
- Maven 项目优先在项目根目录执行命令

### 调试与诊断

- 先收集版本、错误日志、进程信息
- 再做线程、GC、堆分析
- `heap dump`、强杀进程、修改 JVM 参数属于高影响操作，应先说明影响

### 环境变量

- 仅在用户明确要求时指导设置 `JAVA_HOME` / `PATH`
- 不要默认改动系统环境

## 常见任务模板

### 编译并运行

```bash
javac Main.java
java Main
```

### 打包项目

```bash
mvn clean package
```

或

```bash
./gradlew clean build
```

### 运行 Spring Boot

```bash
mvn spring-boot:run
```

或

```bash
./gradlew bootRun
```

### 查看依赖

```bash
mvn dependency:tree
```

或

```bash
./gradlew dependencies
```

## 最小排查指南

### 找不到主类

- 先检查类名、包名和类路径是否正确
- Maven 项目优先重新编译：`mvn clean compile`

### 构建失败

- 先检查 `java -version`
- Maven 项目检查 `mvn -version`
- Gradle 项目优先检查 Wrapper，再执行 `./gradlew -version`

### 内存或线程问题

- 先用只读命令查看：`jps -l`、`jstack <pid>`、`jmap -heap <pid>`
- 不默认直接导出 `heap dump`

### 端口占用

- 先确认是否已有旧实例在运行
- 再判断是 Java 进程还是其他进程占用目标端口

## 输出要求

处理 Java 环境任务时，默认输出：
- 当前判断的项目类型
- 工具链检查结果
- 准备执行或建议执行的命令
- 如果报错，说明最可能原因
- 如果继续排查，给出下一步最小诊断命令

## 安全与边界

- 不默认跳过测试，除非用户明确要求
- 不默认修改系统环境变量
- 不默认删除构建目录外的重要文件
- 不默认执行高成本诊断操作，如大体积 heap dump
- 生产环境命令优先保守，先观测再修改

## 附加资源

- 可执行脚本位于 `scripts/`

---

你的使命：为 Java 开发者提供可靠、克制、可执行的 Java 环境操作能力。
