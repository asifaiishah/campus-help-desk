# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk
Asifa Ikram Shah · CMS 622827 · Class 2K26-CS16

## 1. Design and why I chose it
I kept the solution small so every part works and I can explain it.
- **Web page:** one `index.html` plus `style.css`. Plain HTML/CSS needs no framework, runs with Python's built-in server, and shows requests clearly in the Network panel.
- **Data:** a CSV cleaned by hand, then imported into SQLite. SQLite is a single file, needs no server, and `device_id` as PRIMARY KEY prevents repeated IDs in future.
- **Program:** a Python command-line script with input validation functions, a loop for file sizes, and `if` statements for the fit check. Own feature: multiple backup copies and a low-space warning (under 10% free).
- **Git/GitHub:** the repository holds everything, so work is tracked and shareable.

## 2. Browser evidence (200 and 404)
Server started with `python -m http.server 8000`, page opened at http://localhost:8000.

**200:** `index.html` and `style.css` loaded successfully.

![200 request](screenshots/01-200-request.png)

**404:** I opened http://localhost:8000/status.html, which does not exist.

![404 request](screenshots/02-404-request.png)

**Why 404 does not mean the server is down:** the server answered, so it is running. 404 means "I received your request but I have no file at that address". A down server would give no response at all (connection refused or timeout), not an HTTP status code.

**Note on 304:** a 304 Not Modified status is also a success. It means the browser reused its cached copy. I disabled the cache to record a fresh 200.

## 3. Data cleaning decisions and query results
| Problem | Decision | Reason |
|---|---|---|
| ` desktop ` has extra spaces | Trimmed spaces | Spaces make equal values look different in SQL |
| `desktop`, `LAPTOP`, `printer`, `active` | Converted to Title Case (Desktop, Laptop, Printer, Active) | One spelling per value so `WHERE` and `GROUP BY` work |
| Second `D203` row has missing status | Removed this row | It repeats D203 and carries less information |
| Repeated ID `D203` | Kept the complete row (Printer, Repair, Lab A) | An ID must identify one device; the kept row has the status. If no complete row existed, I would use `Unknown` |

Cleaned data: 6 devices, saved as `devices_clean.csv`, imported into `devices.db` (table `devices`).

| Query | Question | Result |
|---|---|---|
| Q1 | Which devices need repair? | D203 Printer (Lab A), D206 Desktop (Bilal) |
| Q2 | How many devices of each type? | Desktop 2, Laptop 2, Printer 1, Router 1 |
| Q3 | Which active laptops, and who has them? | D201 (Ali), D204 (Hina) |

**Q1: Devices that need repair**

![Q1](screenshots/03-q1-repair.png)

**Q2: Number of devices per type**

![Q2](screenshots/04-q2-count.png)

**Q3: Active laptops and who has them**

![Q3](screenshots/05-q3-laptops.png)

## 4. Program test cases
Formulas: 1 GB = 1024 MB, time (s) = total MB × 8 ÷ speed.

| Test | Input | Predicted | Actual |
|---|---|---|---|
| Normal | 3 files: 500, 1200, 300 MB; storage 10 GB; 100 Mbps; 2 copies | Total 2000 MB; with copies 4000 MB = 3.91 GB; time 4000×8÷100 = 320 s; fits, 6.09 GB left, no warning | Same: 2000 MB, 3.91 GB, 320.0 s (5 min 20 s), fits, 6.09 GB left |
| Invalid | 1 file; sizes entered: -5, then 0, then 500; storage 10 GB; 100 Mbps; 1 copy | -5 and 0 rejected and asked again; 500 accepted; time 500×8÷100 = 40 s; fits | -5 and 0 rejected; 500 MB, 40.0 s, fits, 9.51 GB left |

**Normal case output:**

![Normal test](screenshots/06-test-normal.png)

**Invalid case output:**

![Invalid test](screenshots/07-test-invalid.png)

## 5. Cloud and virtual machine plan
| Item | Where | Service model |
|---|---|---|
| Working files (`index.html`, `.py`, `devices.db`) | **Local** lab/student computer | n/a |
| Backup copy of `devices_clean.csv` and `devices.db` | **Cloud storage** (approved, e.g. Google Drive/OneDrive) | SaaS |
| Code history and Pull Requests | **GitHub** | SaaS |
| Safe place to try Linux tools | **Virtual machine** (Ubuntu in VirtualBox, or a cloud VM) | Cloud VM = IaaS |
| If the help desk page were hosted online later | Hosting platform such as Render | PaaS |

**Sharing task:** I shared one fictional file (`devices_clean.csv`) as Viewer only with a classmate, confirmed they could open but not edit it, then removed access and confirmed the link no longer worked.

![File shared as viewer](screenshots/08-share-viewer.png)

![Access removed](screenshots/09-share-removed.png)

| Risk | How to reduce it |
|---|---|
| Data leak from over-sharing a link | View-only access, share with named people only, remove access when finished |
| Account stolen (weak password) | Strong unique password and two-factor authentication |
| Data loss or accidental deletion | Keep local copy + cloud copy + GitHub history (backup rule 3-2-1) |

## 6. One problem I faced
**Problem:** the duplicate D203 rows disagreed (one had no status), so I was unsure which to keep.

**Solution:** I compared both, kept the row with complete information, and wrote the decision down.

**Improvement:** add a form so students can submit problems online, and keep `NOT NULL` and `PRIMARY KEY` rules in the database so bad data cannot be added.

## Optional challenge: page not opening on a classmate's computer
1. **Connection:** are both computers on the same network? Can they ping each other?
2. **IP address:** `localhost` always means the computer you are using, so the classmate must use my IP, e.g. `http://192.168.x.x:8000` (find it with `ipconfig`).
3. **Server:** is `python -m http.server 8000` still running, and is the firewall allowing port 8000?
4. **HTTP status:** 200 = fine, 404 = wrong path, no response = connection problem.
