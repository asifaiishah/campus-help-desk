# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Student:** Asifa Ikram Shah · CMS 622827 · Class 2K26-CS16

## 1. Design and why I chose it

I kept the solution small so every part works and I can explain it.

- **Web page:** One `index.html` plus `style.css`. Plain HTML/CSS needs no framework and runs with Python's built-in server.
- **Data:** A CSV cleaned by hand and imported into SQLite. SQLite needs no separate server, and `device_id` as PRIMARY KEY prevents repeated IDs.
- **Program:** A Python command-line script with input validation, a loop for file sizes, and `if` statements for the storage check. My own feature is support for multiple backup copies and a low-space warning when less than 10% of storage remains.
- **Git/GitHub:** The repository tracks the project, commits, and feature development through a separate branch and Pull Request.

## 2. Browser evidence (200 and 404)

I started the server using `python -m http.server 8000` and opened `http://localhost:8000`.

**200:** `index.html` and `style.css` loaded successfully.

![200 request](screenshot/01-200-request.png)

**404:** I opened `http://localhost:8000/status.html`, which does not exist.

![404 request](screenshot/02-404-request.png)

A 404 does not mean the server is down. It means the server received the request but could not find the requested file. A server that is unavailable may give a connection error or timeout instead.

**Note on 304:** A 304 Not Modified response means the browser can reuse its cached copy. I disabled the cache to record a fresh 200 response.

## 3. Data cleaning decisions and query results

| Problem | Decision | Reason |
|---|---|---|
| ` desktop ` has extra spaces | Trimmed spaces | Avoids inconsistent values |
| Inconsistent capitalization | Standardized capitalization | Makes filtering and grouping consistent |
| Second `D203` row has missing status | Removed incomplete duplicate | Kept the more complete record |
| Repeated ID `D203` | Kept Printer, Repair, Lab A | Each device ID should identify one device |

The cleaned dataset contains six devices. It was saved as `devices_clean.csv` and imported into `devices.db`, in the `devices` table.

| Query | Question | Result |
|---|---|---|
| Q1 | Which devices need repair? | D203 Printer (Lab A), D206 Desktop (Bilal) |
| Q2 | How many devices of each type? | Desktop 2, Laptop 2, Printer 1, Router 1 |
| Q3 | Which active laptops, and who has them? | D201 (Ali), D204 (Hina) |

**Q1: Devices that need repair**

![Q1](screenshot/03-q1-repair.png)

**Q2: Number of devices per type**

![Q2](screenshot/04-q2-count.png)

**Q3: Active laptops and their users**

![Q3](screenshot/05-q3-laptops.png)

## 4. Program test cases

Formulas: 1 GB = 1024 MB; time (seconds) = total MB × 8 ÷ speed in Mbps.

| Test | Input | Expected behaviour | Actual result |
|---|---|---|---|
| Normal | 3 files: 500, 1200, 300 MB; storage 10 GB; speed 100 Mbps; 2 copies | 4000 MB required; 3.91 GB; 320 seconds; fits | 3.91 GB, 320 seconds, fits, 6.09 GB left |
| Invalid input | File sizes entered: -5, then 0, then 500 MB | Reject negative and zero; accept 500 | Invalid values rejected; 500 MB accepted; 40 seconds |
| Low storage | Test input configured to leave less than 10% free storage | Display a low-storage warning | Low-storage warning displayed |

**Normal test**

![Normal test](screenshot/06-test-normal.png)

**Invalid-input test**

![Invalid test](screenshot/07-test-invalid.png)

**Low-storage warning test**

![Warning test](screenshot/07b-test-warning.png)

## 5. Cloud and virtual machine plan

| Item | Where | Service model |
|---|---|---|
| Working files | Local student computer | Not applicable |
| Backup copy of CSV and database | Google Drive or OneDrive | SaaS |
| Code history and Pull Requests | GitHub | SaaS |
| Linux testing environment | Ubuntu virtual machine in VirtualBox or a cloud VM | Cloud VM: IaaS |
| Future online hosting | A platform such as Render | PaaS |

**Sharing task:** I uploaded the fictional `devices_clean.csv` file to Google Drive, shared it with a classmate using Viewer permission, and then removed their access.

![File shared as Viewer](screenshot/08-share-viewer.png)

![Access removed](screenshot/09-share-removed.png)

**Risks and mitigation**

| Risk | How to reduce it |
|---|---|
| Data leak from an over-shared link | Use view-only access and remove access when finished |
| Account stolen | Use a strong, unique password and two-factor authentication |
| Data loss or accidental deletion | Keep local and cloud copies, along with GitHub history |

## 6. One problem I faced

**Problem:** The duplicate D203 rows disagreed because one had no status.

**Solution:** I compared both records, kept the one with complete information, and documented the decision.

**Improvement:** Add an online form so students can submit problems, and enforce database constraints such as `NOT NULL` and `PRIMARY KEY` to prevent incomplete or duplicate records.

## Optional challenge: Page not opening on a classmate's computer

1. **Connection:** Check whether both computers are on the same network.
2. **IP address:** `localhost` refers to the computer being used. A classmate must use the server computer's IP address, for example `http://192.168.x.x:8000`.
3. **Server:** Check that `python -m http.server 8000` is still running and the firewall allows the connection.
4. **HTTP status:** 200 means the request succeeded, 404 means the requested path was not found, and no response may indicate a connection problem.