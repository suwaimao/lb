# 发布验证记录

2026-12-22，测试分支 poc/atomgit-mobile-pipeline，GitHub Actions 云端执行。

- 第 5、6 次运行创建 Release 返回 400。第 6 次确认目标分支数为零。
- [第 7 次运行](https://github.com/suwaimao/lb/actions/runs/50984182615) 创建初始说明文件、预发布 mobile-poc-50984182615-1 和两个附件均成功。
- poc.tap-counter-0.1.0.mpk 共 1243 字节，SHA-256 为 c28742f10cf7f18f81407422631a72073a175a4d841a30f50fa570ca5638d9ec。校验文件 92 字节。
- 匿名下载两个附件各两次均收到 403。授权下载均收到 200，两个文件均与原件逐字节一致。因匿名验收未通过，工作流按设计报告失败。
- 未测 Android 真机、国内移动网络、Wi-Fi 或第二版热更新。当前测试标签为预发布，不依赖 latest 接口。
