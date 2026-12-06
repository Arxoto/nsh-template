#!/usr/bin/env python3
"""
读取 nsh.json 中的 tailwind 字段，生成 theme.generated.css 。
依据 https://nsh.dev/zh-CN/docs/tailwind/#theme

用法：
    python generate_theme.py [读取nsh.json路径] [输出css路径]
默认读取当前目录 nsh.json ，输出到当前目录 theme.generated.css 。
"""

import json
import sys
from typing import cast

NSH_JSON = sys.argv[1] if len(sys.argv) > 1 else "nsh.json"
OUTPUT_CSS = sys.argv[2] if len(sys.argv) > 2 else ".tailwind/intellisense.css"

DEFAULT = "DEFAULT"
# Tailwind v4 常用变量前缀映射
PREFIX = {
    "colors": "color",
    "spacing": "spacing",
    "breakpoints": "breakpoint",
    "container": "container",
    "fontSize": "text",
    "fontWeight": "font-weight",
    "fontFamily": "font",
    "tracking": "tracking",
    "leading": "leading",
    "radius": "radius",
    "shadow": "shadow",
    "insetShadow": "inset-shadow",
    "dropShadow": "drop-shadow",
    "blur": "blur",
    "perspective": "perspective",
    "aspect": "aspect",
    "ease": "ease",
}


# ---------- 工具函数 ----------
def var_line(prefix: str, name: str, value: str, indent="  "):
    return f"{indent}--{prefix}-{name}: {value};"


# ---------- 读取 nsh.json ----------
try:
    with open(NSH_JSON, "r", encoding="utf-8") as f:
        nsh = json.load(f)
except FileNotFoundError:
    print(f"❌ 无法读取 {NSH_JSON}: 文件不存在", file=sys.stderr)
    sys.exit(1)
except json.JSONDecodeError as e:
    print(f"❌ {NSH_JSON} 不是合法 JSON: {e}", file=sys.stderr)
    sys.exit(1)
except OSError as e:
    print(f"❌ 无法读取 {NSH_JSON}: {e}", file=sys.stderr)
    sys.exit(1)

tailwind = cast(
    dict[str, dict[str, dict[str, str] | str]],
    nsh.get("tailwind", {}) if isinstance(nsh, dict) else {},
)

# ---------- 生成 CSS 行 ----------
lines: list[str] = [
    "/* 基于 nsh.json 自动生成，可令 tailwindCSS 插件正确识别并进行代码提示 */",
    '@import "tailwindcss";',
    "",
]

if len(tailwind):
    lines.append("@theme {")

    for type_name, items in tailwind.items():
        prefix = PREFIX.get(type_name)
        if not prefix:
            continue
        for k, v in items.items():
            if isinstance(v, dict):
                for vk, vv in v.items():
                    name = k if vk == DEFAULT else f"{k}-{vk}"
                    lines.append(var_line(prefix, name, vv))
            else:
                lines.append(var_line(prefix, k, v))

    lines.append("}")
else:
    lines.append('/* 无 theme ，可在 nsh.json 的 "tailwind" 下扩展它 */')

# ---------- 写入文件 ----------
try:
    with open(OUTPUT_CSS, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
except OSError as e:
    print(f"❌ 无法写入 {OUTPUT_CSS}: {e}", file=sys.stderr)
    sys.exit(1)

print(f"✅ 已生成 {OUTPUT_CSS} @theme 变量声明")
