# OurPlay 和 U净的 GKD 规则

两份可独立管理的本地订阅。发布包面向 GKD 备份导入功能，自动更新默认关闭。

| 订阅 | 版本 | 规则组 | 用途 |
| --- | --- | --- | --- |
| [OurPlay](ourplay.gkd.json) | 17 | 12 | 关闭开屏、插屏和推广弹窗。实验性的权限弹窗规则默认关闭 |
| [U净](ujing.gkd.json) | 3 | 2 | 关闭首页推广弹窗，进入首页时自动打开扫一扫。两个功能可分别关闭 |

## 在手机上使用

1. 在 GKD 中备份当前订阅和配置。如果同 ID 的订阅已有自定义规则或版本更高，先核对差异。
2. 打开仓库的 Releases 页面，下载 `gkd-rules-update.zip`。可用同一版本的 `SHA256SUMS.txt` 核对 SHA-256。
3. 在 GKD 的备份导入功能中选择下载的 ZIP。无需解压。
4. 核对两份订阅和启用的规则组。只想关闭 U净 广告时，关闭「功能增强-自动打开扫一扫」。

ZIP 内只有两份规则和导入所需的 `db.json`。应用更新可能改变界面结构。遇到误触时请先禁用对应规则组。

## 构建和验证

在仓库根目录用 Python 3.9 或更高版本执行以下命令。打包只需要 Python 标准库。

```sh
python scripts/verify_upgrade.py
python build_import.py
```

第一条命令从保留的 OurPlay v14 规则重建 v17 并对比。第二条命令在 `dist/` 生成导入包和 SHA-256 校验文件。

使用 Node.js 和 npm 安装锁定版本的选择器解析器后，可以运行离线检查。

```sh
npm ci --prefix selector-check --ignore-scripts --no-audit --no-fund
node validate.mjs
```

验证脚本解析两份订阅的选择器。合成界面测试覆盖上滑广告的关闭按钮、无广告页面、按钮不可见和容器结构改变四种情形。测试不需要手机截图或界面导出数据。

## 许可

本仓库自编规则与脚本采用 [MIT 许可](LICENSE)。选择器解析器由 npm 单独安装，适用其自身许可。

