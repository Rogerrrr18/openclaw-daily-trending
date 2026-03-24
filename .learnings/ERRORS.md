## [ERR-20260324-001] qq_smtp_tls_handshake

**Logged**: 2026-03-24T08:55:00+08:00
**Priority**: high
**Status**: pending
**Area**: infra

### Summary
QQ SMTP connections from this Windows host reach ports 465/587 but fail during TLS/session setup before authentication succeeds.

### Error
```
Python smtplib over SMTP_SSL(465): ssl.SSLEOFError: [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol
Python smtplib over STARTTLS(587): smtplib.SMTPServerDisconnected: Connection unexpectedly closed
PowerShell/.NET SmtpClient(587): System.IO.IOException: Unable to read data from the transport connection: net_io_connectionclosed
curl smtps://smtp.qq.com:465: schannel: failed to receive handshake, SSL/TLS connection failed
```

### Context
- Operation attempted: send QQ Mail SMTP test message from workspace automation
- Sender: 1445651048@qq.com
- Host: Windows 10 / OpenClaw workspace
- Ports 465 and 587 both report reachable via Test-NetConnection
- Failure occurs before successful AUTH / message submission

### Suggested Fix
Investigate host TLS interception/firewall/ISP behavior, or switch to webmail browser automation / another mail transport path. Rotate the exposed QQ SMTP auth code after setup changes.

### Metadata
- Reproducible: yes
- Related Files: scripts/send_arwen_morning_email.py, scripts/test_send_mail.ps1, .openclaw/private/arwen_mail_config.json

---
