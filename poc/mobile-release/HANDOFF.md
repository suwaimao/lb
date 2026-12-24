# LB 桌面 · Codex 开发交接

2026-12-25 核对，代码基线 `f71cc62`。进入 [suwaimao/lb 的开发分支](https://github.com/suwaimao/lb/tree/poc/atomgit-mobile-pipeline/poc/mobile-release)，先看本目录的 `README.md` 和目标应用的 `manifest.json`。版本以分支最新文件和真机为准。

## 产品与现状

个人自用的 Android 小程序、小游戏平台。主要在手机上提需求，国内移动网络和 Wi-Fi 都要可用。沿用 GitHub Actions → 私有 AtomGit → 手机自动拉取，尽量免费，无自建服务或对象存储。

保留用户已确认的交互。首页初始空白，仅右下角「+」，首屏 4 列 × 6 行，向下连续滚动。空白处右滑打开菜单，长按编辑、拖动，点击组件进入应用。移除组件保留应用存档。

| 模块 | 当前基线 | 修改入口 |
| --- | --- | --- |
| 桌面 lb.home | 0.1.2 | `home/index.html`，含组件模板、菜单、布局 |
| 计数游戏 poc.tap-counter | 0.2.1 | `game/index.html` |
| 时钟 lb.clock | 0.1.0 内置 | 宿主源码包的 `clock.html`，首次独立发布时创建 `clock/`，改名为 `index.html` 并配清单 |
| Android 宿主 | 0.4，versionCode 4 | 用户文件库中的 `LB-Desktop-0.4-source.zip`，主要看 `Main.java` 和 `README.md` |

宿主是 Java + WebView，包名 `dev.lb.taplab`。源码包里的桌面是旧基线，改桌面以 GitHub 为准。若新会话无法访问文件库，仅在改宿主或提取时钟时请用户附上源码包。覆盖安装需原签名，源码包不含签名私钥。

## 开发与发布

1. 从 `poc/atomgit-mobile-pipeline` 拉取最新代码，在工作分支开发。每个应用目录只放 `manifest.json` 与自包含的 `index.html`。只提高改动应用的三段版本号，客户端忽略同版和低版。
2. 在 `poc/mobile-release/` 执行 `python3 package.py dist home`，末尾可换成 `game` 或 `clock`。用独立输出目录检查各包。宿主限制清单 4 KiB、HTML 512 KiB、整包 1 MiB。保留原有来源域名、布局键 `layout1` 和计数键 `tap-counter-count`。
3. **推送应用目录到上述发布分支会自动发布。** 工作流 `.github/workflows/mobile-release-poc.yml` 按目录选包。发布凭证只用 GitHub Secret `ATOMGIT_TOKEN`，手机仅用本机加密保存的只读令牌。
4. 查看 Actions 的构建、私有回下载和版本发现结果。每个 AtomGit 预发布包含 MPK 和同名 `.sha256` 附件，正文为 `LB1 文件名 SHA256摘要`。手机只扫描最近 30 条发布，前台约每 60 秒检查，后台由系统调度。应用重新打开生效，桌面更新可在首页加载。

## 潮汐邮局入口

桌面 0.1.2 的右滑菜单和小组件选择器中都有「潮汐邮局」。保留空桌面和用户现有布局。游戏在 home/index.html 的 tideApp 模板内，由同源 srcdoc 全屏加载，底部「回桌面」退出。更新游戏时递增桌面包版本。此入口没有新增宿主 ID。点击计数 0.2.1 恢复直接计数。如果 0.2.0 已有游戏存档，在计数页展开迁移选项，复制进度并在新入口首次开始前选择「旧进度」导入。原存档保留。不要将用户存档、原始截图或令牌提交到仓库。

## 早期验证记录

[桌面 0.1.1 发布验证](https://github.com/suwaimao/lb/actions/runs/51017289837)已通过，仅发布了桌面。**手机端是否自动切换尚未确认。** 右滑应看到「桌面 0.1.1 · 已添加 N 个组件」，检查原布局、计数存档和时钟是否正常。若仍为旧版，先查看「版本与更新」中的状态和令牌配置。

当前独立更新的最小单位是应用包。时钟卡片外观归桌面，秒表逻辑归时钟；应用内分包尚未实现。新增第四个应用需要扩展宿主的 ID 列表和路由、桌面组件注册、打包脚本和工作流。建议优先设计动态应用目录和组件声明协议，避免每加一个游戏都升级 APK。该方向待用户确定。
