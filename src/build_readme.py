"""生成 README.md（中文）和 README.en.md（英文）。改文案或链接后重跑：python3 src/build_readme.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yihongchen772-alt.github.io"
GH = "https://github.com/yihongchen772-alt"
MAIL = "yihong.chen772@gmail.com"

# 卡片 id、链接、两种语言的替代文字
CARDS = {
    "hero": (SITE, "你好，我是陈奕宏。NUS，控制方向。毕设是用强化学习控制一台真的倒立摆，平时也写点小工具。",
             "Hi, I'm Yihong Chen. Controls at NUS. For my thesis I trained an RL policy to balance a real pendulum, and I write small tools."),
    "compass": (f"{GH}/careerplatform-local", "求职罗盘：秋招用的桌面软件，读招聘邮件排日历，帮你填网申表单",
                "求职罗盘 (careerplatform-local): job-hunting desktop app that reads emails into a calendar and fills application forms"),
    "qtimer": (f"{GH}/qtimer", "QTimer：macOS 菜单栏小工具，按时提前开好 AI 额度窗口，限额刷新后接着跑",
               "QTimer: macOS menu bar app that opens AI quota windows on schedule and resumes after limits"),
    "tokenfat": (f"{GH}/tokenfat", "tokenfat：看 Claude Code 的 token 都花在哪，并把太长的输出压短",
                 "tokenfat: shows where AI coding agents burn tokens and trims noisy output"),
    "fitpilot": (f"{SITE}/fitpilot/", "FitPilot：会带练的健身网页", "FitPilot: a gym web app that coaches each workout"),
    "offer": (f"{SITE}/offer-maker/", "给 TA 发一封 offer：生成一封仿校招录用通知的链接",
              "Offer Maker: a fake campus offer letter for your partner"),
    "pendulum": (f"{GH}/pendulum-ppo-sim2real", "PPO 控制真实倒立摆：毕设，Sim-to-Real",
                 "PPO on a real inverted pendulum: thesis, sim-to-real"),
    "peg": (f"{SITE}/#research", "机械臂精密插孔：Isaac Lab 小组项目", "Precision peg-in-hole with a Franka arm in Isaac Lab: team project"),
    "about": (SITE, "关于我：新加坡国立大学，本科东南大学，做控制",
              "About me: NUS, undergrad at Southeast University, controls"),
}

TEXT = {
    "zh": {
        "nav": f'<b>中文</b> &nbsp;·&nbsp; <a href="./README.en.md">English</a> &nbsp;·&nbsp; <a href="{SITE}">个人网站</a> &nbsp;·&nbsp; <a href="mailto:{MAIL}">发邮件</a>',
        "built": "写过的东西",
        "built_sub": "都是先写给自己用的，用着还行才放上来。",
        "research": "研究",
        "research_sub": "毕设，和一个小组项目。",
        "about": "关于我",
        "more": f'准备运控面试时还整理了一个<a href="{SITE}/qiuzhao-study/">刷题站</a>。其他仓库都在<a href="{GH}?tab=repositories">这里</a>，邮箱 <a href="mailto:{MAIL}">{MAIL}</a>',
    },
    "en": {
        "nav": f'<a href="./README.md">中文</a> &nbsp;·&nbsp; <b>English</b> &nbsp;·&nbsp; <a href="{SITE}">Website</a> &nbsp;·&nbsp; <a href="mailto:{MAIL}">Email</a>',
        "built": "Things I've made",
        "built_sub": "I wrote all of these for myself first.",
        "research": "Research",
        "research_sub": "My thesis, plus a team project.",
        "about": "About me",
        "more": f'I also made a <a href="{SITE}/qiuzhao-study/">study site</a> while preparing for control interviews (in Chinese). Everything else is <a href="{GH}?tab=repositories">on GitHub</a>, and my email is <a href="mailto:{MAIL}">{MAIL}</a>.',
    },
}


def card(cid: str, lang: str, width: str) -> str:
    href, alt_zh, alt_en = CARDS[cid]
    alt = alt_zh if lang == "zh" else alt_en
    return (f'<a href="{href}"><picture>'
            f'<source media="(prefers-color-scheme: dark)" srcset="./assets/{cid}-{lang}-dark.webp">'
            f'<img alt="{alt}" src="./assets/{cid}-{lang}-light.webp" width="{width}">'
            f'</picture></a>')


def readme(lang: str) -> str:
    t = TEXT[lang]
    full, half = "100%", "49.8%"
    return f"""<div align="center">

<sub>{t["nav"]}</sub>

<br><br>

{card("hero", lang, full)}

</div>

### {t["built"]}

{t["built_sub"]}

<p align="center">
{card("compass", lang, full)}
<br>
{card("qtimer", lang, half)}{card("tokenfat", lang, half)}
<br>
{card("fitpilot", lang, half)}{card("offer", lang, half)}
</p>

### {t["research"]}

{t["research_sub"]}

<p align="center">
{card("pendulum", lang, half)}{card("peg", lang, half)}
</p>

### {t["about"]}

<p align="center">
{card("about", lang, full)}
</p>

<p align="center"><sub>{t["more"]}</sub></p>
"""


if __name__ == "__main__":
    (ROOT / "README.md").write_text(readme("zh"), encoding="utf-8")
    (ROOT / "README.en.md").write_text(readme("en"), encoding="utf-8")
    print("README.md, README.en.md")
