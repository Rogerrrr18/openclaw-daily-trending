$ErrorActionPreference = "Stop"
curl.exe --url "smtps://smtp.qq.com:465" --ssl-reqd --mail-from "1445651048@qq.com" --mail-rcpt "arwenkk1996@gmail.com" --user "1445651048@qq.com:mcvexncaytglbaef" -T "scripts/test_email.txt"
