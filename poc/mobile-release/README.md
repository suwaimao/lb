# LB 独立发布

在 poc/atomgit-mobile-pipeline 分支推送时，按前后提交的目录差异选包。每个改动应用单独构建、上传和验证。仅改文档或工作流不会发布应用。

| 目录 | ID | 用途 |
| --- | --- | --- |
| home | lb.home | 桌面和组件模板 |
| game | poc.tap-counter | 计数游戏 |
| clock | lb.clock | 时钟，首次单独发布时创建此目录 |

每个目录仅包含 manifest.json 和 index.html。发布时提高对应的三段版本号，客户端只接受更高版本。从本目录运行 python3 package.py dist home 可预检桌面，其他应用替换末尾目录名即可。

沿用仓库 Secret ATOMGIT_TOKEN 发布至私有 AtomGit。每个预发布含 MPK 和同名 .sha256，正文为 LB1、文件名和摘要，中间用单个空格分隔。验证包括附件回读和最新 30 条发布列表发现。手机只需本地只读令牌。失败时检查工作流日志，确认附件完整再测试。
