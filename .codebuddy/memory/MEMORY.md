# Berry Dusk Theme — 项目长期记忆

## 项目概况
- 纯 Chrome Theme（manifest_version 3，内联 `theme` 字段，无 JS / 无权限）。
- 版本固定 1.0.0（首次上传商店不升版本）。
- 主题名：Berry Dusk Theme，描述 98 字符（≤132 合规）。

## 核心配色（必须体现在 UI 区域）
- Deep Berry #601D49 = frame / frame_inactive(衍生 #46201A=70,26,54) / tab_background_text / bookmark_text / ntp_text / ntp_header / toolbar_button_icon
- Berry Rose #BD5579 = button_background / control_background / ntp_link / omnibox_focused_border / tints buttons
- Soft Coral Pink #EA9D9D = toolbar / omnibox_border / tints background_tab
- Warm Cream #FFF4D9 = ntp_background / tab_text / omnibox_background（2026-08-27 由 #FFEBB8 调成 pastel 奶油白，向白混 25%；浅底深字对比）

## 可读性规则
- 深莓紫区域 → 浅奶油/近白文字图标
- 珊瑚粉/奶油浅底区域 → Deep Berry #601D49 文字（保证 AA 对比）

## 素材生成
- `scripts/generate-assets.py` 用 PIL 生成 icon(128) / promo(440x280 + 1400x560) / store-description.txt，颜色全部从 manifest.json 动态读取。
- **商店截图用无头浏览器方式**（用户 2026-08-27 明确要求并记住）：`scripts/generate-screenshot-headless.py` 用 Playwright Chromium 渲染真实 Chrome NTP mockup，颜色从 manifest.json 动态读取，NTP 用真实 `ntp_background`。输出 `store-assets/screenshots/en/screenshot-1-browser.png`(1280×800 RGB)。PIL 主脚本已移除 `make_screenshot()`。
- 素材全英文（Chrome 主题规则）。截图 mockup 内**禁止出现中文**——本机无中文字体，PIL 默认字库会把中文渲染成方块；所有 UI 元素（标签/书签/按钮）一律用英文占位。
- 截图 mockup 必须**像素级对齐真实浏览器装上的效果**：顶栏深莓紫 frame → 工具栏 Coral → 书签栏深莓紫 → NTP 暖奶油；Google logo 用 6 字母逐字符品牌色（蓝红黄蓝绿红），不应用 `ntp_logo_alternate` 单色。NTP 下方留白不画额外色块。
- promo 背景用 `cream_soft` = 真实 `ntp_background`（2026-08-27 起不再向白混，与主题装上色一致）。
- 重生成：跑 `scripts/generate-assets.py`（icon+promo+desc）再跑 `scripts/generate-screenshot-headless.py`（截图）。本机中文路径需 ASCII 启动器 + cwd= 模式，避免 GBK 损坏。
- icon 设计：深莓紫→莓玫瑰圆角方渐变底 + 两瓣 coral 莓果 + 奶油色叶子，无字母缩写。

## 发布前用户需手动准备
- Chrome Web Store 开发者账号与 $5 一次性注册费
- 商店列表截图/宣传图可上传 store-assets/ 内产物
- 隐私政策：纯本地主题、不收集数据，商店表单可声明"无数据收集"，无需托管隐私政策页
- 打包：chrome://extensions → Pack extension，或 zip 此目录
