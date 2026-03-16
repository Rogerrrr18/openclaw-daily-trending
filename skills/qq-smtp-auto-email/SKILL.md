---
name: qq-smtp-auto-email
description: 使用 QQ 邮箱 SMTP 自动发送邮件（单发/群发、纯文本或HTML、可带附件）。当用户提出“自动发邮件”“定时邮件通知”“用QQ邮箱批量发送”“根据模板发邮件”等需求时使用。
---

# QQ SMTP Auto Email

使用本技能完成基于 QQ 邮箱 SMTP 的自动发信任务。

## 1) 准备凭据（必须）

1. 在 QQ 邮箱开启 SMTP 服务并生成“授权码”（不是登录密码）。
2. 通过环境变量提供凭据，避免把密钥写进脚本：
   - `QQ_EMAIL_FROM`（发件人，例如 `1445651048@qq.com`）
   - `QQ_SMTP_AUTH_CODE`（QQ邮箱 SMTP 授权码）

PowerShell 示例：

```powershell
$env:QQ_EMAIL_FROM="1445651048@qq.com"
$env:QQ_SMTP_AUTH_CODE="你的授权码"
```

## 2) 单封邮件发送

```powershell
python skills/qq-smtp-auto-email/scripts/send_qq_email.py `
  --to "receiver@example.com" `
  --subject "测试邮件" `
  --body "你好，这是一封自动发送的测试邮件。"
```

## 3) 群发 / 模板批量发送

准备 JSON 文件（例如 `recipients.json`）：

```json
[
  {"to":"a@example.com","subject":"周报提醒","body":"请在今天18:00前提交周报。"},
  {"to":"b@example.com","subject":"会议提醒","body":"明天10:00例会，记得准备材料。"}
]
```

执行：

```powershell
python skills/qq-smtp-auto-email/scripts/send_qq_email.py --json recipients.json
```

## 4) HTML 与附件

- HTML：增加 `--html`
- 附件：使用 `--attach <路径>`（可重复）

示例：

```powershell
python skills/qq-smtp-auto-email/scripts/send_qq_email.py `
  --to "receiver@example.com" `
  --subject "报表" `
  --body "<h2>周报</h2><p>见附件。</p>" `
  --html `
  --attach "C:/path/report.xlsx"
```

## 5) 失败排查

- `535 Error`：授权码错误或SMTP未开启。
- 连接失败：检查主机/端口（默认 `smtp.qq.com:465`）与网络。
- 附件报错：确认文件存在且进程有读取权限。

优先用脚本返回的逐条结果判断成功/失败，再进行重试。