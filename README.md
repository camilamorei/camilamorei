<p align="center">
  <img src="https://raw.githubusercontent.com/camilamorei/camilamorei/5f4d6e2/profile/banner.svg" alt="Camila, Offensive Security, Purple Team" width="100%"/>
</p>

<p align="center">
  <a href="https://git.io/typing-svg">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=15&duration=3200&pause=900&color=a855f7&center=true&vCenter=true&width=560&lines=break+it+first%2C+then+explain+how+to+catch+it;MITRE+ATT%26CK+%E2%80%A2+Burp+Suite+%E2%80%A2+Active+Directory;web+pentest+%E2%80%A2+OWASP+Top+10+%E2%80%A2+bug+bounty" alt="typing"/>
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/camila-moreira-maciel-6178893a5/"><img src="https://img.shields.io/badge/LinkedIn-000000?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://github.com/camilamorei?tab=followers"><img src="https://img.shields.io/github/followers/camilamorei?style=for-the-badge&logo=github&label=Follow&labelColor=000000&color=6b21a8" alt="Followers"/></a>
</p>

---
```yaml
focus:     [offensive security, purple team, adversary emulation]
also:      detection engineering, so I know what my attacks leave behind
languages: [Portuguese (native), English, Russian]
```

I work on the offensive side with a purple team view: web vulnerabilities, Active Directory attacks and emulating real adversary techniques, then writing the detection each one should trigger. Knowing both sides makes me a better attacker and a better defender.

---

## Projects

**Offensive**

| Project | What it is | Stack |
|:---|:---|:---|
| [adversary-emulation-lab](https://github.com/camilamorei/adversary-emulation-lab) | MITRE ATT&CK techniques emulated on Linux, each one paired with the detection it should trigger | `ATT&CK` `auditd` `Sigma` |
| [juice-shop-security-audit](https://github.com/camilamorei/juice-shop-security-audit) | Security assessment of OWASP Juice Shop: finding, exploiting and documenting web vulnerabilities | `OWASP Top 10` `Burp Suite` `SQLi` |
| [portswigger-web-security-academy](https://github.com/camilamorei/portswigger-web-security-academy) | Documented PortSwigger labs on web vulnerabilities, the base for my web pentesting and bug bounty work | `OWASP` `Web Pentest` `Burp` |
| [htb-writeups](https://github.com/camilamorei/htb-writeups) | Hack The Box machines, notes and writeups | `Enumeration` `Exploitation` `Linux` |

**Defensive**

| Project | What it is | Stack |
|:---|:---|:---|
| [detection-as-code](https://github.com/camilamorei/detection-as-code) | Sigma rules for Windows, Active Directory and Linux: Kerberoasting, AS-REP Roasting, DCSync, PsExec, WMI, Pass-the-Hash | `Sigma` `Active Directory` |
| [personal-siem-lab](https://github.com/camilamorei/personal-siem-lab) | Splunk SIEM that detects brute force and password spraying against a Flask login app I built to attack | `Splunk` `SPL` `Flask` |
| [network-traffic-analysis](https://github.com/camilamorei/network-traffic-analysis) | PCAP investigations with TShark and Wireshark | `TShark` `Wireshark` |

---

## Latest Writeups

<details>
<summary><b>PortSwigger Web Security Academy</b> (10 labs)</summary>
<br/>

| Topic | Lab |
|:---|:---|
| Access Control | [Insecure direct object references](https://github.com/camilamorei/portswigger-web-security-academy/tree/main/access-control/insecure-direct-object-references) |
| Access Control | [User role can be modified in user profile](https://github.com/camilamorei/portswigger-web-security-academy/tree/main/access-control/user-role-can-be-modified-in-user-profile) |
| Access Control | [User ID controlled by request parameter with password disclosure](https://github.com/camilamorei/portswigger-web-security-academy/tree/main/access-control/user-id-controlled-by-request-parameter-with-password-disclosure) |
| Access Control | [Unprotected admin functionality with unpredictable URL](https://github.com/camilamorei/portswigger-web-security-academy/tree/main/access-control/unprotected-admin-functionality-with-unpredictable-url) |
| SQL Injection | [Retrieve hidden data](https://github.com/camilamorei/portswigger-web-security-academy/tree/main/sql-injection/retrieve-hidden-data) |

</details>

<details>
<summary><b>OWASP Juice Shop</b></summary>
<br/>

| # | Finding |
|:---:|:---|
| 01 | [SQL injection admin login bypass](https://github.com/camilamorei/juice-shop-security-audit/tree/main/01-sqli-admin-login) |
| 02 | [Reflected XSS](https://github.com/camilamorei/juice-shop-security-audit/tree/main/02-reflected-xss) |

</details>

---

## Languages & Tools

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,go,rust,c,cpp&perline=8" height="48" alt="Python, Go, Rust, C, C++"/>
  <img src="./profile/asm.svg" height="48" alt="Assembly"/>
  <img src="https://skillicons.dev/icons?i=bash,powershell" height="48" alt="Bash, PowerShell"/>
</p>
<p align="center">
  <img src="https://skillicons.dev/icons?i=js,html,css,linux,arch,windows,git,docker,aws,gcp" height="48" alt="JavaScript, HTML, CSS, Linux, Arch, Windows, Git, Docker, AWS, Google Cloud"/>
</p>

---

## Toolbox

<div align="center">

| Offensive | Web | Defensive |
|:---:|:---:|:---:|
| MITRE ATT&CK | Burp Suite | Splunk / SPL |
| Adversary Emulation | OWASP Top 10 | Sigma |
| Active Directory attacks | Injection (SQLi, XSS) | auditd |
| Nmap | Access Control / Auth | Wireshark / TShark |
| CTFs (HTB) | API testing / Bug Bounty | Log analysis |

</div>

---

## GitHub Activity

<p align="center">
  <img src="./profile/stats.svg" height="165" alt="GitHub stats"/>
  <img src="./profile/top-langs.svg" height="165" alt="Top languages"/>
</p>

<p align="center">
  <img src="./profile/snake.svg" width="95%" alt="Snake crawling over contributions"/>
</p>

---

## Learning Path

<div align="center">

| Platform | Track | Status |
|:---|:---|:---:|
| **Hack The Box** | Starting Point | In progress |
| **PortSwigger Academy** | Web Security (OWASP Top 10) | In progress |
| **HackerOne** | Bug bounty, web app testing | In progress |
| **TryHackMe** | Junior Security Analyst + 130+ rooms | Ongoing |
| **Google** | IT & Security Professional Certificates | Done |
| **AWS** | Cloud fundamentals | Done |

</div>

---

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=camilamorei&style=for-the-badge&color=6b21a8&labelColor=000000&label=PROFILE+VIEWS" alt="Profile views"/>
</p>
