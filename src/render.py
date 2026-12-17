"""把 cards.html 里的每张卡片渲染成 README 用的图片。

用法（在仓库根目录）：
    python3 src/render.py            # 渲染全部：中/英 × 浅色/深色
    python3 src/render.py --preview  # 只出一张整页预览图，看排版用

需要 Python 版 Playwright（pip install playwright && playwright install chromium）。
图片是 2 倍分辨率的 PNG，再转成 WebP（有 cwebp 就用，没有就保留 PNG）。
"""
import asyncio
import shutil
import subprocess
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "src" / "cards.html").as_uri()
OUT = ROOT / "assets"
SCRATCH = ROOT / "src" / ".render"


async def render_all(preview: bool) -> None:
    OUT.mkdir(exist_ok=True)
    SCRATCH.mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(viewport={"width": 1000, "height": 900}, device_scale_factor=2)
        page = await ctx.new_page()
        combos = [("zh", "light"), ("zh", "dark"), ("en", "light"), ("en", "dark")]
        for lang, theme in combos:
            url = f"{PAGE}?lang={lang}&theme={theme}" + ("&preview=1" if preview else "")
            await page.goto(url)
            await page.wait_for_load_state("networkidle")
            await page.evaluate("document.fonts.ready")
            await page.wait_for_timeout(300)
            if preview:
                path = SCRATCH / f"preview-{lang}-{theme}.png"
                await page.screenshot(path=str(path), full_page=True)
                print("preview", path)
                continue
            for el in await page.query_selector_all("section.shot"):
                name = await el.get_attribute("id")
                png = SCRATCH / f"{name}-{lang}-{theme}.png"
                await el.screenshot(path=str(png), omit_background=True)
                to_webp(png, OUT / f"{name}-{lang}-{theme}")
        await browser.close()


def to_webp(png: Path, stem: Path) -> None:
    cwebp = shutil.which("cwebp")
    if not cwebp:
        shutil.copy(png, stem.with_suffix(".png"))
        print(stem.with_suffix(".png").name)
        return
    out = stem.with_suffix(".webp")
    subprocess.run([cwebp, "-quiet", "-q", "90", "-alpha_q", "100", "-m", "6", "-sharp_yuv", str(png), "-o", str(out)], check=True)
    print(f"{out.name}  {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    asyncio.run(render_all("--preview" in sys.argv))
