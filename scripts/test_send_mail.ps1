$ErrorActionPreference = "Stop"
try {
  $msg = New-Object System.Net.Mail.MailMessage
  $msg.From = "1445651048@qq.com"
  $msg.To.Add("arwenkk1996@gmail.com")
  $msg.Subject = "test email"
  $msg.Body = "Good morning, Arwen. Have a nice day."
  $client = New-Object System.Net.Mail.SmtpClient("smtp.qq.com", 587)
  $client.EnableSsl = $true
  $client.Credentials = New-Object System.Net.NetworkCredential("1445651048@qq.com", "mcvexncaytglbaef")
  $client.Send($msg)
  Write-Output "SENT"
} catch {
  Write-Output $_.Exception.ToString()
  if ($_.Exception.InnerException) { Write-Output "INNER:"; Write-Output $_.Exception.InnerException.ToString() }
  exit 1
}
