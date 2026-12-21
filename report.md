# Lab Report - CS-117 Campus Lab Help Desk
Student: Marzia Batool

## 1. Design and why
- Web page: one HTML page with an external stylesheet. It is simple and easy to inspect in the browser Network panel.
- Data: SQLite, because it needs no server and works with CSV import.
- Program: a Python script with a validation loop, so bad input is rejected.
- Version control: Git and GitHub, with a feature branch and a Pull Request.

## 2. Screenshots of the 200 and 404 requests
![200 and 404 in the Network panel](Screenshots/network-200-404.png)

![404 headers](Screenshots/headers-404.png)

![Server log](Screenshots/server%20log.png)

Why the 404 does not mean the server is down: a 404 is a reply sent by a working server. The server was running and answered "that file (lab-photo.png) does not exist". If the server were down there would be no reply at all, only a connection error. The server log above also shows the server recording the 404.

## 3. Data cleaning decisions and query results
| Problem | Decision |
|---|---|
| " desktop " had extra spaces | Trimmed the spaces |
| LAPTOP, printer, active had mixed capitals | Standardised to Title Case (Laptop, Printer, Active) |
| D203 appeared twice | Kept one row and deleted the duplicate |
| The duplicate D203 row had a blank status | Kept the row that had a status (Repair), so the missing value and the repeated ID were fixed together |

Q1: Which devices need repair? (D203 Printer, D206 Desktop)

![Query 1](Screenshots/Query%201.png)

Q2: How many devices of each type? (Desktop 2, Laptop 2, Printer 1, Router 1)

![Query 2](Screenshots/Query%202%20.png)

Q3: Which devices are assigned to a person? (D201 Ali, D202 Sara, D204 Hina, D206 Bilal)

![Query 3](Screenshots/Query%203%20.png)

## 4. Program test cases
| Input | Predicted result | Actual result |
|---|---|---|
| 3 files: 100, 200, 300 MB; 1 GB; 100 Mbps | 600 MB, 48 seconds, fits | Total 600.00 MB, 48.0 seconds, the backup FITS |
| File size -5 | Error message, asks again | Error: value must be greater than zero, then asked for the size again |

![Test 1](Screenshots/Test%201%20.png)

![Test 2](Screenshots/Test%202%20.png)

My own feature: the number of backup copies (the total size is multiplied by the copies) and a low-space warning when less than 10 percent of storage would remain. I built it on the branch feature-backup-copies, opened Pull Request #1, received a classmate's comment, and merged it.

## 5. Cloud and virtual machine plan
| Item | Where | Service model |
|---|---|---|
| Working device records and web page | Local (fast, under lab control) | n/a |
| Backup copy of records | Google Drive (cloud) | SaaS |
| Code and history | GitHub (cloud) | SaaS |
| Linux practice | Virtual machine (VirtualBox, or a cloud VM) | IaaS if a cloud VM |

| Risk | How to reduce it |
|---|---|
| Wrong sharing leaks data | Use view-only sharing and remove access after use |
| Account takeover | Strong password and 2-factor authentication |
| Backup lost or corrupted | Keep a second copy and test restoring it |

Sharing exercise: I shared a fictional file as Viewer, then removed the access.

![Shared as Viewer](Screenshots/share-viewer.png)

![Access removed](Screenshots/share-removed.png)

## 6. One problem I faced
Git said "not a git repository" because I opened a new Command Prompt and was not inside the project folder. I fixed it by using cd to go into the project folder before running git commands. Next time I would add a real report form to the help desk page.