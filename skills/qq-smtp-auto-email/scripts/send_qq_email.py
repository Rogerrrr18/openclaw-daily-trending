#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path


QQ_SMTP_HOST = "smtp.qq.com"
QQ_SMTP_PORT = 465


def build_message(sender: str, to: str, subject: str, body: str, is_html: bool, attachments: list[str]) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = to
    msg["Subject"] = subject

    if is_html:
        msg.set_content("This email contains HTML content. Please use an HTML-capable client.")
        msg.add_alternative(body, subtype="html")
    else:
        msg.set_content(body)

    for p in attachments:
        path = Path(p)
        if not path.exists() or not path.is_file():
            raise FileNotFoundError(f"Attachment not found: {path}")

        mime_type, _ = mimetypes.guess_type(str(path))
        if mime_type:
            maintype, subtype = mime_type.split("/", 1)
        else:
            maintype, subtype = "application", "octet-stream"

        with path.open("rb") as f:
            data = f.read()
        msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=path.name)

    return msg


def send_one(sender: str, auth_code: str, to: str, subject: str, body: str, is_html: bool, attachments: list[str]) -> tuple[bool, str]:
    try:
        msg = build_message(sender, to, subject, body, is_html, attachments)
        with smtplib.SMTP_SSL(QQ_SMTP_HOST, QQ_SMTP_PORT, timeout=20) as smtp:
            smtp.login(sender, auth_code)
            smtp.send_message(msg)
        return True, "OK"
    except Exception as e:
        return False, str(e)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Send emails via QQ SMTP")
    p.add_argument("--from-email", default=os.getenv("QQ_EMAIL_FROM", ""), help="sender qq email")
    p.add_argument("--auth-code", default=os.getenv("QQ_SMTP_AUTH_CODE", ""), help="qq smtp auth code")

    p.add_argument("--to", default="", help="recipient email for single-send")
    p.add_argument("--subject", default="", help="subject for single-send")
    p.add_argument("--body", default="", help="body for single-send")
    p.add_argument("--html", action="store_true", help="body is html")
    p.add_argument("--attach", action="append", default=[], help="attachment path, can repeat")

    p.add_argument("--json", default="", help="batch json file; each item has to,subject,body,html?,attachments?")
    return p.parse_args()


def main() -> None:
    args = parse_args()

    sender = args.from_email.strip()
    auth_code = args.auth_code.strip()

    if not sender:
        raise SystemExit("Missing sender email. Set --from-email or QQ_EMAIL_FROM")
    if not auth_code:
        raise SystemExit("Missing auth code. Set --auth-code or QQ_SMTP_AUTH_CODE")

    jobs: list[dict] = []
    if args.json:
        data = json.loads(Path(args.json).read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise SystemExit("--json must point to a list JSON file")
        for item in data:
            jobs.append({
                "to": (item.get("to") or "").strip(),
                "subject": item.get("subject") or "",
                "body": item.get("body") or "",
                "html": bool(item.get("html", False)),
                "attachments": item.get("attachments") or [],
            })
    else:
        if not args.to.strip():
            raise SystemExit("Single-send requires --to")
        jobs.append({
            "to": args.to.strip(),
            "subject": args.subject,
            "body": args.body,
            "html": bool(args.html),
            "attachments": args.attach,
        })

    success = 0
    fail = 0
    for i, job in enumerate(jobs, start=1):
        ok, info = send_one(
            sender=sender,
            auth_code=auth_code,
            to=job["to"],
            subject=job["subject"],
            body=job["body"],
            is_html=job["html"],
            attachments=job["attachments"],
        )
        if ok:
            success += 1
            print(f"[{i}/{len(jobs)}] SENT -> {job['to']}")
        else:
            fail += 1
            print(f"[{i}/{len(jobs)}] FAIL -> {job['to']} | {info}")

    print(f"Done. success={success}, fail={fail}")


if __name__ == "__main__":
    main()
