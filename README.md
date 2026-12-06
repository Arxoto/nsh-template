# wom-nsh

基于 nsh 的桌面端应用， UI 实现在 `src/lib.rs`

项目有两个入口：
- `nsh run` 默认 rust 入口 (no JS runtime) ，通过 `nsh.json` 指定根 (`"root": "App"`)
- `nsh run --target web App.tsx` 指定 tsx 入口，运行于 QuickJS ，支持热更新、用于快速迭代

其他参考命令
```sh
# 根据 nsh.json 自动生成 .tailwind\intellisense.css
uv run ./scripts/generate_tailwind_intellisense.py

# 格式化并分析 rust 代码
cargo fmt && cargo clippy

nsh check      # 类型检查，为 Rust 中的组件生成对应的 TS 类型
nsh build      # 构建应用
nsh package    # 以 release 模式构建可安装的应用 --target macos, linux, windows
```
