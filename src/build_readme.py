"""生成 README.md（中文）和 README.en.md（英文）。改文案或链接后重跑：python3 src/build_readme.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yihongchen772-alt.github.io"
GH = "https://github.com/yihongchen772-alt"
MAIL = "yihong.chen772@gmail.com"

# 卡片 id、链接、两种语言的替代文字
CARDS = {
    "hero": (SITE, "你好，我是陈奕宏：NUS 机械工程硕士，做运动控制和机器人强化学习，也写效率小工具。",
             "Hi, I'm Yihong Chen: MSc Mechanical Engineering at NUS, working on motion control and robot learning, and writing small tools."),
    "compass": (f"{GH}/careerplatform-local", "求职罗盘：秋招桌面软件，读邮件排日历、网申一键填写、投递看板",
                "求职罗盘 (careerplatform-local): job-hunting desktop app that reads emails into a calendar and fills application forms"),
    "qtimer": (f"{GH}/qtimer", "QTimer：macOS 菜单栏小工具，定时开启 AI 额度窗口、限额后自动续跑",
               "QTimer: macOS menu bar app that opens AI quota windows on schedule and resumes after limits"),
    "tokenfat": (f"{GH}/tokenfat", "tokenfat：查出 AI 编程助手把 token 花在哪儿，并压缩冗长输出",
                 "tokenfat: shows where AI coding agents burn tokens and trims noisy output"),
    "fitpilot": (f"{SITE}/fitpilot/", "FitPilot：AI 健身教练网页 App", "FitPilot: AI gym coach web app"),
    "offer": (f"{SITE}/offer-maker/", "给 TA 发一封 offer：生成“校招录用通知”样式的专属链接",
              "Offer Maker: a playful campus offer letter for your partner"),
    "pendulum": (f"{GH}/pendulum-ppo-sim2real", "PPO 控制真实倒立摆：硕士课题，Sim-to-Real",
                 "PPO on a real inverted pendulum: master's project, sim-to-real"),
    "peg": (f"{SITE}/#research", "机械臂精密插孔：Isaac Lab 小组项目", "Precision peg-in-hole with a Franka arm in Isaac Lab: team project"),
    "about": (SITE, "关于我：NUS 机械工程硕士，2027 年 2 月毕业；本科东南大学；方向运动控制、机器人强化学习、具身智能",
              "About me: MSc Mechanical Engineering at NUS, graduating Feb 2027; BEng Southeast University; motion control, robot RL, embodied AI"),
}

TEXT = {
    "zh": {
        "nav": f'<b>中文</b> &nbsp;·&nbsp; <a href="./README.en.md">English</a> &nbsp;·&nbsp; <a href="{SITE}">个人网站</a> &nbsp;·&nbsp; <a href="mailto:{MAIL}">发邮件</a>',
        "built": "我写的软件",
        "built_sub": "大多是被自己的麻烦逼出来的：找工作、用 AI、去健身房。",
        "research": "研究",
        "research_sub": "在 NUS 做的控制与机器人学习。",
        "about": "关于我",
        "more": f'还有：<a href="{SITE}/qiuzhao-study/">秋招刷题站</a>（运控算法岗的讲义和练习）&nbsp;·&nbsp; <a href="{GH}?tab=repositories">全部仓库</a> &nbsp;·&nbsp; <a href="mailto:{MAIL}">{MAIL}</a>',
    },
    "en": {
        "nav": f'<a href="./README.md">中文</a> &nbsp;·&nbsp; <b>English</b> &nbsp;·&nbsp; <a href="{SITE}">Website</a> &nbsp;·&nbsp; <a href="mailto:{MAIL}">Email</a>',
        "built": "Things I've built",
        "built_sub": "Most of them started as my own annoyances: job hunting, AI quotas, the gym.",
        "research": "Research",
        "research_sub": "Control and robot learning at NUS.",
        "about": "About me",
        "more": f'Also: <a href="{SITE}/qiuzhao-study/">a study site</a> for motion-control job interviews (Chinese) &nbsp;·&nbsp; <a href="{GH}?tab=repositories">all repositories</a> &nbsp;·&nbsp; <a href="mailto:{MAIL}">{MAIL}</a>',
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
