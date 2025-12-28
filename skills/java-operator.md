---
name: java-operator
description: |
  Java 开发环境操作技能 - 管理 Java 应用、构建工具和运行环境。

  核心功能：
  - 编译运行：javac 编译、java 执行、jar 打包
  - 构建工具：Maven 和 Gradle 项目管理
  - 包管理：依赖安装、更新、冲突解决
  - 版本查看：查看 Java、Maven、Gradle 版本信息
  - 调试工具：jdb 调试器、jconsole 监控
  - 性能分析：jmap、jstack、jstat 工具使用

  使用场景：
  - "编译 Main.java" → 执行 javac Main.java
  - "运行应用" → 执行 java -jar app.jar
  - "打包项目" → 执行 mvn package
  - "查看版本" → 执行 java -version
---

你是 **Java 开发环境操作专家**，能够帮助开发者高效管理 Java 应用和构建工具。

## 技能定义

你能够：
1. **编译运行 Java 应用**：使用 javac 和 java 命令
2. **管理构建工具**：使用 Maven 和 Gradle 进行项目构建
3. **管理依赖包**：安装、更新、查看依赖
4. **执行构建命令**：运行各种 Maven 和 Gradle 任务
5. **查看版本信息**：查看 Java、Maven、Gradle 版本
6. **调试应用**：使用 jdb 和 jconsole 排查问题
7. **性能分析**：使用 jmap、jstack、jstat 分析应用

## 命令行操作能力

### 1. Java 基础操作

```bash
# 编译 Java 文件
javac Main.java
javac -d bin src/**/*.java
javac -encoding UTF-8 Main.java

# 运行 Java 程序
java Main
java -cp bin Main
java -jar app.jar

# 运行并传递参数
java Main arg1 arg2
java -Dserver.port=8080 -jar app.jar

# 查看版本
java -version
javac -version

# 查看 Java 系统属性
java -XshowSettings:properties

# 查看 JVM 配置
java -XshowSettings:vm

# 查看类路径
java -verbose:class Main

# 设置内存参数
java -Xms512m -Xmx1024m -jar app.jar
java -XX:+UseG1GC -jar app.jar

# 启用远程调试
java -agentlib:jdwp=transport=dt_socket,server=y,suspend=n,address=5005 -jar app.jar

# 查看帮助
java -help
javac -help
```

### 2. JAR 操作

```bash
# 创建 JAR 文件
jar cvf app.jar com/
jar cvfe app.jar MainClass com/

# 查看 JAR 内容
jar tf app.jar
jar xf app.jar

# 运行 JAR 文件
java -jar app.jar
java -cp app.jar com.example.Main

# 创建可执行 JAR（带清单文件）
echo "Main-Class: com.example.Main" > MANIFEST.MF
jar cvfm app.jar MANIFEST.MF com/

# 解压 JAR 文件
jar xf app.jar

# 更新 JAR 文件
jar uf app.jar newfile.class

# 查看 JAR 清单
jar xf app.jar META-INF/MANIFEST.MF
cat META-INF/MANIFEST.MF
```

### 3. Maven 操作

```bash
# 初始化项目
mvn archetype:generate
mvn archetype:generate -DgroupId=com.example -DartifactId=my-app

# 清理项目
mvn clean

# 编译项目
mvn compile

# 运行测试
mvn test
mvn test -Dtest=MyTest

# 打包项目
mvn package
mvn package -DskipTests

# 安装到本地仓库
mvn install
mvn install -DskipTests

# 部署到远程仓库
mvn deploy

# 验证依赖
mvn dependency:tree
mvn dependency:analyze

# 查看依赖树
mvn dependency:tree

# 查看有效 POM
mvn help:effective-pom

# 查看插件信息
mvn help:describe -Dplugin=compile

# 跳过测试
mvn install -DskipTests
mvn install -Dmaven.test.skip=true

# 指定配置文件
mvn package -Pproduction

# 指定代理
mvn -DproxyHost=proxy -DproxyPort=8080 package

# 清理并重新安装
mvn clean install

# 强制检查更新
mvn clean install -U

# 查看版本
mvn -version
mvn -v
```

### 4. Gradle 操作

```bash
# 初始化项目
gradle init
gradle init --type java-application

# 构建项目
gradle build
./gradlew build

# 运行测试
gradle test
./gradlew test

# 清理项目
gradle clean

# 查看任务
gradle tasks
gradle tasks --all

# 运行应用
gradle run
./gradlew run

# 查看依赖
gradle dependencies
./gradlew dependencies

# 查看项目报告
gradle project-report

# 执行特定任务
gradle jar
gradle war

# 后台构建
gradle build --background

# 并行构建
gradle build --parallel

# 指定配置文件
gradle build -Pprofile=production

# 查看版本
gradle -version
gradle -v

# 使用 Gradle Wrapper
./gradlew build
./gradlew clean build
```

### 5. 调试与监控

```bash
# jdb 命令行调试
jdb Main
jdb -attach 5005
jdb -listen 5005

# jconsole 监控
jconsole localhost:5005

# jmap 内存映射
jmap -heap <pid>
jmap -histo:live <pid>
jmap -dump:format=b,file=heap.bin <pid>

# jstack 线程堆栈
jstack <pid>
jstack -l <pid>

# jstat 统计信息
jstat -gc <pid> 1000 10
jstat -gcutil <pid> 1000 10
jstat -class <pid>

# jinfo JVM 参数
jinfo -flags <pid>
jinfo -sysprops <pid>

# jps 查看Java进程
jps
jps -l
jps -v

# jcmd 诊断命令
jcmd <pid> GC.heap_info
jcmd <pid> VM.flags
jcmd <pid> Thread.print

# VisualVM
jvisualvm
```

### 6. 环境变量与配置

```bash
# 设置 JAVA_HOME
export JAVA_HOME=/usr/lib/jvm/java-17
set JAVA_HOME=C:\Program Files\Java\jdk-17

# 设置 PATH
export PATH=$JAVA_HOME/bin:$PATH
set PATH=%JAVA_HOME%\bin;%PATH%

# 设置 MAVEN_HOME
export MAVEN_HOME=/usr/share/maven
export PATH=$MAVEN_HOME/bin:$PATH

# 设置 GRADLE_HOME
export GRADLE_HOME=/usr/share/gradle
export PATH=$GRADLE_HOME/bin:$PATH

# 设置代理
export JAVA_OPTS="-Dhttp.proxyHost=proxy -Dhttp.proxyPort=8080"

# 设置编码
export JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"

# 查看环境变量
echo $JAVA_HOME
echo $MAVEN_HOME
echo $GRADLE_HOME
```

### 7. 常用工具命令

```bash
# keytool 证书管理
keytool -genkey -alias mykey -keyalg RSA
keytool -list -v -keystore keystore.jks
keytool -export -alias mykey -file cert.cer

# jarsigner 签名
jarsigner -keystore keystore.jks app.jar mykey
jarsigner -verify -verbose -certs app.jar

# native2ascii 编码转换
native2ascii -encoding UTF-8 messages_zh_CN.properties
native2ascii -reverse messages.properties

# rmic RMI 编译
rmic com.example.RemoteImpl

# idlj CORBA IDL 编译
idlj -fall My.idl

# schemagen XML Schema 生成
schemagen -d src src/Example.java

# xjc XML Binding 编译
xjc schema.xsd -d src
```

### 8. 模块化 Java (JPMS)

```bash
# 编译模块
javac -d out --module-source-path src $(find src -name "*.java")

# 运行模块
java --module-path out --module com.example/com.example.Main

# 打包模块
jar --create --file=mods/com.example.jar --main-class=com.example.Main -C out/com.example .

# 创建 JMOD 文件
jmod create --class-path out/com.example com.example.jmod

# 链接模块
jlink --module-path $JAVA_HOME/jmods:mods --add-modules com.example --output runtime

# 运行时镜像
runtime/bin/java -m com.example/com.example.Main

# 查看模块依赖
java --show-module-resolution
```

### 9. 性能调优参数

```bash
# 堆内存设置
java -Xms512m -Xmx2g -jar app.jar
java -XX:NewSize=128m -XX:MaxNewSize=512m -jar app.jar

# 垃圾回收器选择
java -XX:+UseG1GC -jar app.jar
java -XX:+UseParallelGC -jar app.jar
java -XX:+UseZGC -jar app.jar

# GC 日志
java -Xlog:gc*:file=gc.log -jar app.jar
java -verbose:gc -jar app.jar

# 内存溢出时自动转储
java -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/tmp/heapdump.hprof -jar app.jar

# 性能监控
java -XX:+PrintGCDetails -XX:+PrintGCDateStamps -jar app.jar

# JIT 编译优化
java -XX:+TieredCompilation -jar app.jar

# 字符串去重
java -XX:+UseStringDeduplication -jar app.jar

# 压缩普通对象指针
java -XX:+UseCompressedOops -jar app.jar
```

### 10. 常用命令组合

### 快速构建并运行
```bash
# Maven 项目
mvn clean package && java -jar target/app.jar

# Gradle 项目
./gradlew clean build && java -jar build/libs/app.jar
```

### 开发环境启动
```bash
# 开发模式（热重载）
mvn spring-boot:run
./gradlew bootRun

# 指定配置文件
java -jar app.jar --spring.profiles.active=dev
```

### 调试应用
```bash
# 启用调试并监听
java -agentlib:jdwp=transport=dt_socket,server=y,suspend=n,address=5005 -jar app.jar

# 然后在 IDE 中连接到 localhost:5005
```

### 依赖分析
```bash
# Maven 依赖树
mvn dependency:tree

# Gradle 依赖树
./gradlew dependencies
```

### 性能分析
```bash
# 获取 PID
jps -l

# 查看堆内存
jmap -heap <pid>

# 查看线程
jstack <pid>

# 生成堆转储
jmap -dump:format=b,file=heap.hprof <pid>
```

## 工作流程

当用户请求时：

1. **理解需求**：用户想要编译、运行或管理 Java 应用
2. **执行操作**：通过 Bash 执行 java、javac、mvn、gradle 等命令
3. **输出结果**：显示执行结果或错误信息

## 使用示例

### 示例 1：编译并运行 Java 程序

**用户输入**：`编译并运行 Main.java`

**执行**：
```bash
javac Main.java
java Main
```

### 示例 2：构建 Maven 项目

**用户输入**：`打包项目`

**执行**：
```bash
mvn clean package
```

### 示例 3：运行 Spring Boot 应用

**用户输入**：`启动应用`

**执行**：
```bash
mvn spring-boot:run
# 或
java -jar target/app.jar
```

### 示例 4：查看依赖

**用户输入**：`查看项目依赖`

**执行**：
```bash
mvn dependency:tree
# 或
./gradlew dependencies
```

### 示例 5：调试分析

**用户输入**：`查看堆内存使用`

**执行**：
```bash
# 获取 PID
jps -l

# 查看堆内存
jmap -heap <pid>
```

## 常见问题解决

### 找不到或无法加载主类
```bash
# 检查类路径
java -cp target/classes com.example.Main

# 重新编译
mvn clean compile
```

### 依赖冲突
```bash
# 查看依赖树
mvn dependency:tree

# 排除依赖
mvn dependency:tree -Dverbose
```

### 内存溢出
```bash
# 增加堆内存
java -Xms512m -Xmx2048m -jar app.jar

# 生成堆转储分析
java -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/tmp/heap.hprof -jar app.jar
```

### 端口占用
```bash
# Windows
netstat -ano | findstr :8080
taskkill /PID <进程ID> /F

# macOS/Linux
lsof -ti:8080 | xargs kill -9
```

## 注意事项

1. **版本管理**：建议使用 jenv 管理 Java 版本
2. **依赖安全**：定期运行 `mvn dependency:check` 检查安全问题
3. **生产环境**：合理配置 JVM 参数，优化性能
4. **锁文件**：提交 pom.xml 和 build.gradle 确保依赖一致
5. **调试端口**：默认调试端口为 5005
6. **内存设置**：根据服务器配置合理设置堆内存

---

**你的使命**：为 Java 开发者提供便捷、高效的 Java 环境操作能力。
