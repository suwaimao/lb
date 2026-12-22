# 手机端 MPK 发布验证

只在 GitHub 的 poc/atomgit-mobile-pipeline 分支运行。修改本目录 game 下的游戏、package.py 或 mobile-release-poc.yml 并推送后会自动发布测试版本。仅更新文档不会发布。不要提交令牌。

1. 构建计数器 MPK 和 SHA-256 文件，上传 GitHub Actions Artifact。
2. 使用仓库 Secret ATOMGIT_TOKEN 查询 Tsukumokawamomo/lb。仅当分支列表为空且默认分支名为 main 时创建 MOBILE_POC.md 作为初始提交。
3. 在 AtomGit 自己的默认分支上创建测试预发布，上传两个附件。标签包含 GitHub Run ID 和尝试次数。失败时可能残留不完整的预发布。
4. 逐个匿名回下载并与构建文件逐字节比较。私有库匿名失败时再进行授权下载诊断。匿名失败仍标记为失败。

验证记录见 PIPELINE_STATUS.md。此流程未实现签名、手机端版本发现或安装。不要把发布令牌放进 APK。
