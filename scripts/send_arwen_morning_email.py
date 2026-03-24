from __future__ import annotations

import json
import random
import smtplib
import ssl
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / ".openclaw" / "private" / "arwen_mail_config.json"
LOG_PATH = ROOT / ".openclaw" / "logs" / "arwen_mail.log"
TZ = ZoneInfo("Asia/Shanghai")

OPENINGS = [
    "阿雯，早呀。",
    "阿雯，早安呀。",
    "阿雯，今天也要闪闪发光。",
    "阿雯小同学，早上好。",
    "阿雯，新的早晨来啦。",
]

SWEET = [
    "想到你，新的一天就自动变得柔软了一点。",
    "今天也想把一点点偏爱，偷偷塞进你的清晨里。",
    "你不用刻意很厉害，光是做你自己，就已经很让人心动了。",
    "希望你一睁眼就知道，今天也有人在悄悄为你加油、想你。",
    "愿你今天被温柔对待，也记得你本身就很值得被喜欢。",
]

GENTLE = [
    "别着急，一天慢慢来，先把自己照顾好。",
    "记得按时吃饭、喝水，忙的时候也别把自己落下。",
    "如果今天有点累，就把步子放轻一点，也完全没关系。",
    "愿你今天心情平稳，做事顺顺当当，小麻烦都绕路走。",
    "就算今天普通一点也没关系，平安顺利就是很好的答案。",
]

MOTIVATION = [
    "你比自己想的更稳、更强，今天也一定能把事情一件件做好。",
    "新的一天就是新的加分局，放心上场，你可以的。",
    "别怀疑自己，你认真发光的样子一直都很厉害。",
    "今天也继续往前走吧，哪怕只走一点点，也是在变得更好。",
    "愿你带着清醒和勇气出门，把今天过成自己喜欢的样子。",
]

SIGNOFFS = [
    "—— 来自一个认真惦记你的人",
    "—— 祝你今天顺顺利利",
    "—— 愿你今天有很多小小的开心",
    "—— 今天也替你打个气",
    "—— 记得，你值得很好的一天",
]

SUBJECTS = [
    "给阿雯的早安小邮件",
    "阿雯今日份小纸条",
    "早安，阿雯",
    "阿雯，今天也要开心呀",
]


def load_config() -> dict:
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def build_body() -> str:
    parts = [
        random.choice(OPENINGS),
        random.choice([random.choice(SWEET), random.choice(GENTLE), random.choice(MOTIVATION)]),
        random.choice([random.choice(SWEET), random.choice(GENTLE), random.choice(MOTIVATION)]),
        random.choice(SIGNOFFS),
    ]
    return "\n\n".join(parts)


def send_email(cfg: dict, subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["From"] = cfg["from_email"]
    msg["To"] = cfg["to_email"]
    msg["Subject"] = subject
    msg.set_content(body)

    security = cfg.get("smtp_security", "ssl").lower()
    host = cfg.get("smtp_host", "smtp.qq.com")
    port = int(cfg.get("smtp_port", 465 if security == "ssl" else 587))
    context = ssl.create_default_context()

    if security == "ssl":
        with smtplib.SMTP_SSL(host, port, context=context, timeout=30) as server:
            server.login(cfg["smtp_username"], cfg["smtp_password"])
            server.send_message(msg)
    else:
        with smtplib.SMTP(host, port, timeout=30) as server:
            server.ehlo()
            server.starttls(context=context)
            server.ehlo()
            server.login(cfg["smtp_username"], cfg["smtp_password"])
            server.send_message(msg)


def log_result(text: str) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S %Z")
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {text}\n")


def main() -> int:
    cfg = load_config()
    subject = random.choice(SUBJECTS)
    body = build_body()
    send_email(cfg, subject, body)
    preview = body.replace("\n", " ")[:80]
    log_result(f"sent to {cfg['to_email']} | subject={subject} | preview={preview}")
    print(f"Sent email to {cfg['to_email']} with subject: {subject}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
