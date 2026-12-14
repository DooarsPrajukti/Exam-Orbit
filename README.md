<div align="center">
  <img src="docs/images/00-examorbit-logo.png" alt="ExamOrbit Official Logo" width="110" />
  <h1>ExamOrbit (<code>Exam-Orbit</code>) — Complete Product Handbook</h1>
  <p>
    <strong>100% Offline-First Windows Desktop Application &amp; Private Single-User Tracker for Competitive &amp; Government Examinations</strong>
  </p>
  <p>
    <strong>Version:</strong> 1.0.2 &nbsp;|&nbsp;
    <strong>Target Desktop OS:</strong> Windows (x64) &nbsp;|&nbsp;
    <strong>Storage:</strong> Local SQLite (or PostgreSQL in Web Mode) &nbsp;|&nbsp;
    <strong>Vault Security:</strong> AES-256-GCM + PBKDF2-SHA-256 (310,000 iterations) &nbsp;|&nbsp;
    <strong>License:</strong> MIT
  </p>
</div>

---

> **About This Handbook:**  
> This book-style manual is a complete functional reference for **ExamOrbit**. It explains **everything the software does**, **everything it explicitly does NOT do**, and **what happens or does not happen inside every single feature** — written clearly for users, evaluators, and website documentation without internal source-code walkthroughs.

---

## Table of Contents

- [Chapter 1: Product Vision, Audience & Core Capabilities](#chapter-1-product-vision-audience--core-capabilities)
- [Chapter 2: Explicit Product Boundaries (What ExamOrbit Does NOT Do)](#chapter-2-explicit-product-boundaries-what-examorbit-does-not-do)
- [Chapter 3: First-Run Onboarding, Single-Owner Access & Desktop Screen Lock](#chapter-3-first-run-onboarding-single-owner-access--desktop-screen-lock)
- [Chapter 4: Priority Dashboard & Real-Time Metrics](#chapter-4-priority-dashboard--real-time-metrics)
- [Chapter 5: Full Examination Lifecycle & Tracker Workspace](#chapter-5-full-examination-lifecycle--tracker-workspace)
- [Chapter 6: Monthly Exam Calendar & `.ics` Portability](#chapter-6-monthly-exam-calendar--ics-portability)
- [Chapter 7: Smart Notification Portal & Automated Email Recall Engine](#chapter-7-smart-notification-portal--automated-email-recall-engine)
- [Chapter 8: Personal Applicant Profile & 1-Click Form Copy Sheet](#chapter-8-personal-applicant-profile--1-click-form-copy-sheet)
- [Chapter 9: Zero-Knowledge Encrypted Credentials Vault](#chapter-9-zero-knowledge-encrypted-credentials-vault)
- [Chapter 10: Backup, Export, Restore, Excel Import & Offline Privacy](#chapter-10-backup-export-restore-excel-import--offline-privacy)
- [Chapter 11: Technical Specifications, Hard Limits & Platform Matrix](#chapter-11-technical-specifications-hard-limits--platform-matrix)
- [Chapter 12: Status Lifecycle Rules, Timeline Filters & Full UI Navigation Map](#chapter-12-status-lifecycle-rules-timeline-filters--full-ui-navigation-map)
- [Chapter 13: Real-World User Scenarios & Operational Playbooks](#chapter-13-real-world-user-scenarios--operational-playbooks)
- [Chapter 14: Frequently Asked Questions (Extended Reference)](#chapter-14-frequently-asked-questions-extended-reference)
- [Chapter 15: Input Validation Rules, Error Prevention & Department Management](#chapter-15-input-validation-rules-error-prevention--department-management)
- [Chapter 16: Web-Mode Deployment, CLI Administration & Quick-Start Guide](#chapter-16-web-mode-deployment-cli-administration--quick-start-guide)
- [Chapter 17: Website Content & Feature Mapping Guide](#chapter-17-website-content--feature-mapping-guide)
- [Chapter 18: Edge-Case Behavior & Screen-by-Screen Action Matrix](#chapter-18-edge-case-behavior--screen-by-screen-action-matrix)
- [Chapter 19: Glossary, Security Notice & License](#chapter-19-glossary-security-notice--license)

---

## Chapter 1: Product Vision, Audience & Core Capabilities

![ExamOrbit — What It Does vs. What It Does NOT Do](docs/images/01-overview-does-vs-doesnot.png)

### 1.1 Why ExamOrbit Exists

Preparing for competitive and government examinations means juggling dozens of recruitment cycles at the same time — across agencies like **SSC**, **RRB**, **WBPSC**, **BANK**, **ISRO**, **INDIA POST GDS**, **UPSC**, and **IBPS**, as well as state commissions and specialized technical boards. Each recruitment cycle stretches across months or years and involves multiple stages:

- Notification release and application opening dates
- Form submission deadlines and registration numbers
- Application form PDF receipts and official portal links
- Tentative exam windows that later turn into confirmed single-day exam dates and shifts
- City intimation slips (often released ~10 days before the exam)
- Admit card downloads (often released ~4 days before the exam) and printed PDF copies
- Exam attendance (`Present` or `Absent`)
- Answer key objection windows and probable vs. actual vs. cutoff scores
- Result awaiting states and final result declarations
- Separate portal logins, passwords, and board One-Time Registration (OTR) IDs

Using scattered spreadsheets, sticky notes, phone screenshots, and browser-saved passwords creates two dangerous problems: **missed deadlines** and **exposed personal credentials**. **ExamOrbit** solves both in one unified, offline-first, single-owner application.

### 1.2 Who ExamOrbit Is Built For

| User Group | How ExamOrbit Helps |
| --- | --- |
| **Central & State Govt. Aspirants** | Tracks multi-tier recruitments (`CBT-1`, `CBT-2`, `CBAT`, `Prelims`, `Mains`, `Tier-1`, `Tier-2`, `Skill Test`, `DV`, `Medical`, `Interview`) across 8 default + custom departments. |
| **Students Applying to Many Forms** | Highlights closing application deadlines (`Not Started`), upcoming 7-day & 30-day events, and stores a 1-click Copy Sheet for rapid form filling. |
| **Privacy-Conscious PC Users** | Keeps all exam data, PDFs, and profile details 100% local on the user's PC with a Screen Lock password and zero cloud dependency. |
| **Security-Focused Candidates** | Stores portal logins and passwords in a separate browser-encrypted AES-256-GCM Credentials Vault where plaintext never reaches the database. |

### 1.3 Core Capability Pillars

1. **100% Offline-First Desktop Application (Windows x64):** Runs locally on your PC without requiring an internet connection to open, search, edit, view PDFs, or unlock your Credentials Vault.
2. **Always-On Desktop Screen Lock:** Protects your local workspace on every launch, via `Ctrl+L`, or automatically after idle minutes — separate from your Vault Master Password.
3. **9-KPI Live Dashboard:** Instantly summarizes your entire exam portfolio (`Total`, `Applied`, `Not Applied`, `Upcoming`, `Deadlines`, `Tentative`, `Completed`, `Awaited`, `Declared`) with priority action cards.
4. **End-to-End Examination Lifecycle Tracker:** Dedicated workspaces for **Exam List**, **Exam Schedule**, **Attendance Sheet**, and **Answer Key & Result**, plus validated dual PDF uploads (Application PDF & Admit Card PDF).
5. **Color-Coded Monthly Calendar & `.ics` Export:** Visualizes all exam milestones in one grid and exports `.ics` calendar files for external calendar apps.
6. **Notification Portal & 7 Smart Recall Rules:** Surfaces overdue confirmations and prioritized stage reminders in-app, with optional Gmail SMTP email alerts when online and an optional Windows Daily Background Task.
7. **Personal Applicant Profile & 1-Click Form Copy Sheet:** Keeps your personal details, addresses, ID proof numbers, and SSC/RRB/UPSC OTR IDs ready for instant clipboard copying.
8. **Zero-Knowledge Encrypted Credentials Vault:** Uses client-side **AES-256-GCM** + **PBKDF2-HMAC-SHA-256 (310,000 iterations)** with per-record random salt and IV so SQLite stores ciphertext only.
9. **Portable Backups & Safe Exports:** Exports Exams JSON, formula-safe CSV, `.ics` Calendar, and ciphertext-only Encrypted Vault JSON.

### 1.4 Desktop Mode vs. Local Web Mode

ExamOrbit can run as a packaged **Windows Desktop Application** or as a **Django Web Application** (local/self-hosted). Certain desktop-only features apply specifically to Desktop Mode:

| Capability | Windows Desktop App | Django Web Mode |
| --- | :---: | :---: |
| **9-KPI Dashboard, Tracker, Calendar, Profile** | Yes | Yes |
| **Dual PDF Attachments (≤ 5 MB, `%PDF-`)** | Yes | Yes |
| **Zero-Knowledge AES-256-GCM Credentials Vault** | Yes | Yes (requires HTTPS or `localhost` for Web Crypto API) |
| **JSON, Formula-Safe CSV, `.ics` & Vault Backups** | Yes | Yes |
| **First-Run Onboarding Wizard & Custom `.sqlite3` Picker** | Yes | Replaced by CLI `init_owner` & `.env` config |
| **Always-On Screen Lock (`Ctrl+L` & Idle Timer)** | Yes | Standard Django Login / Session Auth |
| **Tamper-Protected Move / Switch Database Path** | Yes | Configured at deployment level |
| **Offline Network Firewall & Single-Instance Lock** | Yes | Managed by host / browser |
| **Windows Daily Background Email Task** | Yes | Not applicable (server-side / manual) |
| **In-App GitHub Release Update Checker & Installer** | Yes | Not applicable |

---

## Chapter 2: Explicit Product Boundaries (What ExamOrbit Does NOT Do)

Understanding what a tool **does not do** is just as important as knowing its features. ExamOrbit is intentionally engineered with strict privacy, single-user, and safety boundaries.

### 2.1 Complete List of Non-Features & Boundaries

1. **Does NOT Support Multiple Users or Public Registration:**
   - ExamOrbit is strictly a **single-owner** application. There is no "Sign Up", "Create Team", or multi-tenant workspace switching inside the app.
2. **Does NOT Sync Data to Any Cloud Server or Collect Telemetry:**
   - Your examination records, uploaded PDFs, personal profile, and encrypted vault entries remain strictly inside your local database and folder. Nothing is uploaded to a central server, and zero usage telemetry is sent.
3. **Does NOT Scrape Government Websites or Auto-Fetch Live Updates:**
   - ExamOrbit does not connect to SSC, RRB, UPSC, IBPS, or state board websites to automatically pull exam dates, admit cards, city slips, answer keys, or results. You enter or import your own records, and ExamOrbit tracks, organizes, and reminds you based on your data.
4. **Does NOT Auto-Login or Auto-Fill External Web Browsers:**
   - The Credentials Vault and Applicant Profile Copy Sheet never inject keystrokes or form values into external browser tabs or submit government forms on your behalf. They provide fast, safe **1-click clipboard copy** for manual entry.
5. **Does NOT Reset or Recover a Forgotten Vault Master Password:**
   - Because encryption happens strictly in memory inside the browser/client and the Master Password is never stored on disk or sent to Django, **losing your Vault Master Password makes all saved Vault credentials permanently unrecoverable**.
6. **Does NOT Store Plaintext Credentials, Live OTPs, or Authenticator Seeds:**
   - The Vault backend strictly rejects any payload containing plaintext secret fields (`password`, `login_id`, `otp`, `otp_code`, `recoverycode`, `authenticatorsecret`, etc.). The OTP field in the Vault is strictly a descriptive label (such as `"SMS"` or `"Email"`), never a live code or TOTP seed.
7. **Does NOT Fall Back to Plaintext if Web Crypto Is Unavailable:**
   - If the Web Crypto API (`window.crypto.subtle`) is unavailable in an environment (for example, serving over plain insecure HTTP on a non-localhost IP), the Vault strictly disables saving and unlocking rather than storing unencrypted data.
8. **Does NOT Send SMS, WhatsApp, or Mobile Push Notifications:**
   - Reminders appear inside the app's **Notification Portal** and, if you explicitly enable email recalls while online, via **Gmail SMTP** email messages.
9. **Does NOT Two-Way Sync with Google Calendar or Outlook:**
   - Calendar integration works via one-way downloadable `.ics` export files. Editing an event inside Google Calendar does not modify ExamOrbit's local database.
10. **Does NOT Package Native macOS or Linux Installers:**
    - Packaged installers (`ExamOrbit Setup <version>.exe` and portable builds) target **Windows (x64)** only. Users on macOS or Linux can only run the underlying Django web application manually from source.
11. **Is NOT an Independently Audited Enterprise Password Manager:**
    - ExamOrbit is a personal exam-tracking utility. For high-risk enterprise or financial secrets, use a dedicated, independently audited password manager.

### 2.2 Quick Decision Matrix: Is ExamOrbit Right for You?

| Requirement | Supported? | Notes |
| --- | :---: | --- |
| Offline-first personal exam & deadline tracker on Windows | **Yes** | Core purpose of ExamOrbit |
| Store admit card & application PDFs offline inside one app | **Yes** | Up to 5 MB per `.pdf` file with `%PDF-` verification |
| Keep SSC/RRB/UPSC passwords encrypted locally | **Yes** | AES-256-GCM + PBKDF2-HMAC-SHA-256 (310,000 iterations) |
| Share one account across multiple students | **No** | Strictly single-owner |
| Auto-download admit cards from govt websites | **No** | Manual upload/entry only |
| Recover Vault passwords if you forget Master Password | **No** | Zero-knowledge design; impossible by design |
| Sync automatically between mobile phone and PC | **No** | Local PC database; portable via manual JSON/Vault backups |

---

## Chapter 3: First-Run Onboarding, Single-Owner Access & Desktop Screen Lock

![First-Run Onboarding, Storage Control & Always-On Screen Lock](docs/images/02-onboarding-screen-lock.png)

### 3.1 First-Run Desktop Onboarding Wizard

When you launch the ExamOrbit desktop application for the very first time, you cannot bypass initial setup — the app presents a guided three-part onboarding wizard before opening the Dashboard:

1. **Create Your Single Owner Account:**
   - Choose a local **Username** (defaults to `owner`).
   - Optionally enter an **Email Address** (used as the default recipient if you later enable Gmail recall alerts).
   - Set a **Login Password**.
2. **Choose Your SQLite Database Location:**
   - **Create New Database:** Pick any writable folder and `.sqlite3` filename (suggested default: `Documents\PersonalExamTracker\exam_tracker.sqlite3`).
   - **Open Existing Database:** Connect directly to an existing ExamOrbit `.sqlite3` file from a previous installation or backup folder.
3. **Configure Your Desktop Screen Lock:**
   - Set a dedicated **Screen Lock Password** (minimum 4 characters).
   - Choose your **Idle Auto-Lock Timeout**:
     - `On App Launch & Manual Lock (Ctrl+L) Only` (`0` minutes)
     - `After 5 Minutes Idle`
     - `After 10 Minutes Idle` (default)
     - `After 15 Minutes Idle`
     - `After 30 Minutes Idle`

### 3.2 Three Distinct Security Boundaries (Never Confused)

ExamOrbit separates access control into three independent layers so unlocking one never silently exposes another:

| Security Layer | Purpose | Where Used | Separate From Others? |
| --- | --- | --- | --- |
| **1. Owner Login Password** | Authenticates your Django owner session | Web Mode login & onboarding | Yes |
| **2. Desktop Screen Lock Password** | Unlocks the desktop app window & authorizes moving/switching `.sqlite3` storage | Desktop launch, `Ctrl+L`, idle lock, DB relocation | Yes |
| **3. Vault Master Password** | Derives the in-memory AES-256-GCM key to decrypt portal logins | Credentials Vault only | **Completely separate** — never stored anywhere |

### 3.3 Always-On Desktop Screen Lock Behavior

- **Locks on Every Launch:** Every time you open ExamOrbit on Windows, the Screen Lock screen appears before any dashboard, exam record, PDF, or vault view can be accessed (even vault API calls return a locked status `423` while locked).
- **Manual Instant Lock (`Ctrl+L`):** Pressing `Ctrl+L` or clicking **Lock Screen Now** in the Security Settings or sidebar immediately locks the session.
- **Idle Auto-Lock:** If you select `5`, `10`, `15`, or `30` minutes, inactivity automatically triggers Screen Lock.

### 3.4 Tamper-Protected Database Storage Controls

Inside **Settings → Storage & Lock** (Desktop Mode):

- **View Active Database Path:** Displays the exact path of the currently active `.sqlite3` file.
- **Open Folder in Explorer:** One click opens Windows File Explorer directly to your database folder (where your SQLite file and uploaded PDFs are stored together).
- **Copy & Move Database:** Relocates a copy of your database to a new chosen path.
- **Switch to Existing `.sqlite3` File:** Connects ExamOrbit to another existing database file.
- **Mandatory Lock Password Check:** Both **Copy & Move** and **Switch** require entering your current **Screen Lock Password** before any storage change is permitted.

### 3.5 Chapter 3 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| First-run wizard enforces owner setup, DB path selection, and Screen Lock configuration before entering the app. | Public user registration or second-user creation is never permitted. |
| App locks automatically on every launch and after your configured idle timeout (or immediately via `Ctrl+L`). | Unlocking the Desktop Screen Lock does **not** unlock the Encrypted Credentials Vault. |
| Relocating or switching the `.sqlite3` database file requires Screen Lock password verification. | Moving or replacing the database path without entering the Screen Lock password is blocked. |
| Web Mode enforces private `@login_required` routes, CSRF tokens, and object-level ownership checks. | Unauthenticated requests cannot read exam rows, PDFs, profile fields, or vault envelopes. |

---

## Chapter 4: Priority Dashboard & Real-Time Metrics

![Priority Dashboard & 9 Live KPIs](docs/images/03-dashboard-9-kpis.png)

### 4.1 The 9 Live Database-Calculated KPIs

Every number on the Dashboard is calculated directly from your live database records — never cached manually:

| # | KPI Card | What It Counts |
| :-: | --- | --- |
| 1 | **Total Exams** | Total count of all examination records in your tracker. |
| 2 | **Applied** | Examinations where `Applied Status` is `Applied`. |
| 3 | **Not Applied** | Examinations where `Applied Status` is `Not Started`. |
| 4 | **Upcoming Exams** | Non-cancelled, non-completed exams that either have a future `Exam Date` / `Tentative Date` (`≥ today`) or are marked `Scheduled` / `Tentative`. |
| 5 | **Upcoming Deadlines** | Examinations where `Applied Status` is still `Not Started` and `Last Date` is `≥ today`. |
| 6 | **Tentative** | Examinations currently in `Tentative` exam status. |
| 7 | **Completed** | Examinations marked `Completed`. |
| 8 | **Results Awaited** | Examinations with `Result Status = Awaited`, **or** exams marked `Completed` whose `Result Status` is still `Not Announced`. |
| 9 | **Results Declared** | Examinations where `Result Status` is `Declared`. |

### 4.2 Priority Dashboard Sections

1. **Top Priority — Upcoming Examinations:**
   - Lists confirmed and tentative upcoming exams ordered soonest-first.
   - Displays live countdown badges (`Today`, `Tomorrow`, `In X days`), target date, and whether the date is confirmed or tentative.
   - Provides quick **Schedule / Admit** navigation and a 1-click **Completed** button right on the card.
2. **Second Priority — Closing Application Deadlines:**
   - Displays only forms where `Applied Status` is still `Not Started` and `Last Date` is upcoming, sorted by closest deadline first.
3. **Upcoming 7-Day & 30-Day Event Windows:**
   - Automatically aggregates all non-cancelled milestones falling within the next **7 days** and next **30 days**, covering:
     - `Application Opens`
     - `Application Last Date`
     - `Tentative Exam Window` (shown when no confirmed `Exam Date` is set yet)
     - `Exam Date`
     - `Answer Key Date`
     - `Result Date`
4. **Pending Results & Recent Entries:**
   - Surfaces exams awaiting results alongside recently updated exam records so you can jump straight back to recent edits.
5. **Department Progress Cards:**
   - Groups your records by department (e.g., `SSC`, `RRB`, `WBPSC`, `BANK`) showing total exams, Applied %, Scheduled count, Completed count, and Declared count with progress bars.

### 4.3 Chapter 4 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| All 9 KPIs, countdowns, and 7-day / 30-day event windows recalculate live from current records. | Cancelled exams (`Exam Status = Cancelled`) never appear in upcoming exams, deadlines, or event timelines. |
| Forms marked `Applied` or `Not Applicable` automatically drop out of Closing Application Deadlines. | Past-due scheduled exams are **never** silently flipped to `Completed` without your confirmation. |
| Department cards summarize Applied and Completed progress across every active department. | Dashboard never shows other users' records (single-owner scope). |

---

## Chapter 5: Full Examination Lifecycle & Tracker Workspace

![End-to-End Exam Tracker, Validated PDFs, Filters & Batch Actions](docs/images/04-exam-tracker-lifecycle.png)

### 5.1 Complete Examination Record Field Catalog

Every examination record is assigned an immutable **UUID primary key** and tracks the full lifecycle across 25+ structured fields:

#### A. Core & Application Fields

| Field | Type / Choices | Rules & Limits |
| --- | --- | --- |
| **Department** | Text (`max 100 chars`) | Required; 8 defaults (`SSC`, `RRB`, `WBPSC`, `BANK`, `ISRO`, `INDIA POST GDS`, `UPSC`, `IBPS`) + custom departments |
| **Exam Name** | Text (`max 200 chars`) | Required; cannot start with spreadsheet formula prefixes (`=`, `+`, `-`, `@`) |
| **Exam Type** | Text (`max 80 chars`) | Optional; 16 built-in govt exam stages + custom value allowed |
| **Application Year** | Integer | Optional; valid range `1990` to `2100` |
| **Application Start Date** | Date | Optional |
| **Last Date** | Date | Optional; must not be earlier than `Application Start Date` |
| **Applied Status** | Choice | `Not Started` (default), `Applied`, `Not Applicable` |
| **Registration Number** | Text (`max 100 chars`) | Optional; displays 1-click **Copy** button in list & detail views |
| **Application PDF URL** | URL (`max 2,048 chars`) | Optional; strictly `http://` or `https://` without spaces/control chars |
| **Application PDF File** | File Upload | Optional; `.pdf` only, valid `%PDF-` magic header, max **5 MB** |
| **Official URL** | URL (`max 2,048 chars`) | Optional; strictly `http://` or `https://` |
| **Notes** | Multi-line Text (`max 2,000 chars`) | Optional; allows `- ` bullet lines while blocking formula prefixes |

#### B. Schedule, City Intimation & Admit Card Fields

| Field | Type / Choices | Rules & Limits |
| --- | --- | --- |
| **Tentative Exam Start Date** | Date | Optional |
| **Tentative Exam End Date** | Date | Optional; must not be earlier than `Tentative Exam Start Date` |
| **Confirmed Exam Date** | Date | Optional single-day exam date |
| **Shift** | Text (`max 80 chars`) | Optional (e.g., `Shift 1`, `Morning 09:00 AM`) |
| **Exam Status** | Choice | `Not Announced` (default), `Tentative`, `Scheduled`, `Completed`, `Cancelled` |
| **City Intimation Checked** | Boolean | Stops the 10-day City Intimation recall alert once checked |
| **Admit Card Downloaded** | Boolean | Stops the 4-day Admit Card recall alert once checked |
| **Admit Card PDF File** | File Upload | Optional; `.pdf` only, valid `%PDF-` magic header, max **5 MB** |

#### C. Attendance, Answer Key & Result Fields

| Field | Type / Choices | Rules & Limits |
| --- | --- | --- |
| **Attendance** | Choice | `Unknown` (default), `Present`, `Absent` |
| **Answer Key Date** | Date | Optional |
| **Probable Score** | Decimal (`max 8 digits, 2 dp`) | Optional; must be `≥ 0` |
| **Actual Score** | Decimal (`max 8 digits, 2 dp`) | Optional; must be `≥ 0` |
| **Cutoff Score** | Decimal (`max 8 digits, 2 dp`) | Optional; must be `≥ 0` |
| **Result Date** | Date | Optional |
| **Result Status** | Choice | `Not Announced` (default), `Awaited`, `Declared`, `Not Applicable` |

### 5.2 Built-In Government Exam Stages & Departments

- **8 Default Departments (Auto-Seeded, Editable):** `SSC`, `RRB`, `WBPSC`, `BANK`, `ISRO`, `INDIA POST GDS`, `UPSC`, `IBPS`. You can add unlimited custom departments or remove unused departments from the **+ Add Department** page.
- **16 Built-In Government Exam Types:** `CBT-1`, `CBT-2`, `CBAT`, `CBT`, `Prelims`, `Mains`, `Tier-1`, `Tier-2`, `Written`, `Skill Test`, `Typing Test`, `PET / PST`, `Document Verification`, `Medical Test`, `Interview`, and `No Exam` (plus custom entries).

### 5.3 Dedicated Lifecycle Sub-Workspaces

Instead of forcing you to scroll through a giant 25-field form for every small update, ExamOrbit provides focused lifecycle pages:

1. **Exam Tracker (Master List):** Full table with inline countdown pills, 1-click Registration Number copy, quick detail links, and batch selection.
2. **Exam Detail Page:** Complete single-exam overview displaying all dates, scores, notes, official links, and secure download buttons for both Application PDF and Admit Card PDF.
3. **Exam Schedule Page:** Focused editor for Exam Type, Exam Status, Tentative Date Range, Confirmed Exam Date, Shift, City Intimation / Admit Card flags, and Admit Card PDF upload.
4. **Attendance Sheet:** Clean table showing Department, Exam Name, Exam Date, Shift, Status, and current Attendance with 1-click **Present** and **Absent** buttons per row.
5. **Answer Key & Result Page:** Focused workspace to record `Answer Key Date`, `Result Status`, `Result Date`, `Probable Score`, `Actual Score`, and `Cutoff Score`.

### 5.4 Search, Multi-Criteria Filtering, Sort Studio & Saved Views

- **Free-Text Search (`q`):** Searches simultaneously across Exam Name, Department, Registration Number, Exam Type, Notes, and (when numeric) Application Year.
- **8 Filter Controls:**
  - `Department`
  - `Timeline` (`Upcoming`, `Not Upcoming`, `Confirmed Upcoming`, `Tentative Only`, `Not Announced`, `Overdue`)
  - `Exam Status`
  - `Exam Type`
  - `Year`
  - `Applied Status`
  - `Result Status` (or `Attendance` on the Attendance Sheet)
- **Sort Studio (Custom Pinning):**
  - **Pin Exam Status First:** Float any chosen status (e.g., `Scheduled` or `Tentative`) to the top of the table.
  - **Pin Department First:** Float any chosen department (e.g., `RRB` or `SSC`) to the top of the table.
- **Saved List Views:** Save your current search/filter/pin/sort setup per page so returning to **Exam Tracker**, **Exam Schedule**, **Attendance**, or **Results** restores your preferred layout automatically.

### 5.5 Batch Bulk Actions

Select any combination of examinations using row checkboxes (or **Select All**) to perform one-click batch updates:

- `Mark Applied`
- `Mark Completed (Present)`
- `Mark Completed (Absent)`
- `Mark Result Declared`

### 5.6 Chapter 5 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| Every exam receives an immutable UUID and supports dual PDF attachments (Application + Admit Card). | Files larger than **5 MB**, non-`.pdf` files, or files lacking a `%PDF-` signature are rejected. |
| Dedicated Schedule, Attendance, and Result pages let you update specific stages cleanly. | Text fields starting with `=`, `+`, `-`, or `@` (spreadsheet injection payloads) are rejected on save. |
| Multi-filters, Status/Department pinning, Saved Views, and Batch Actions work together seamlessly. | Negative scores or inverted date ranges (`Last Date < Start Date`, `Tentative End < Start`) cannot be saved. |
| Official URLs and PDF links open safely with `http://` / `https://` validation. | `javascript:`, `file://`, or malformed URLs are blocked. |

---

## Chapter 6: Monthly Exam Calendar & `.ics` Portability

![Monthly Milestone Calendar (.ics) & 7 Smart Email Recall Rules](docs/images/05-calendar-and-recalls.png)

### 6.1 Visual Monthly Milestone Grid

The **Exam Calendar** renders a full Sunday-to-Saturday monthly calendar grid with:

- **Navigation Controls:** `← Prev`, `Today`, and `Next →` buttons to browse any past or future month and year.
- **Milestone Counter:** Displays the exact number of exam milestones scheduled in the viewed month.
- **5 Color-Coded Milestone Badges:**
  1. `Last Date` (Red/Danger)
  2. `Exam Day / Answer Key` (Blue/Info)
  3. `Tentative Window` (Amber/Warning)
  4. `Result Date` (Green/Success)
  5. `Application Opens` (Muted/Neutral)
- **Clickable Events:** Clicking any milestone badge opens that examination's Detail Page directly.

### 6.2 One-Click `.ics` iCalendar Export

- Clicking **Download `.ics Calendar`** generates a standards-compliant `.ics` file containing your examination dates and milestones.
- You can import this `.ics` file into **Google Calendar**, **Microsoft Outlook**, **Apple Calendar**, or mobile calendar apps.

### 6.3 Chapter 6 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| Displays all active exam milestones in a color-coded monthly grid with `Prev / Today / Next` navigation. | Cancelled exams (`Exam Status = Cancelled`) are excluded so obsolete dates never clutter your calendar. |
| Exports a standard `.ics` file for external calendar apps on desktop or mobile. | Does **not** perform automatic two-way cloud synchronization with Google Calendar or Outlook APIs. |

---

## Chapter 7: Smart Notification Portal & Automated Email Recall Engine

*(Visual reference: see the right-hand panel of [Monthly Milestone Calendar & 7 Smart Email Recall Rules](docs/images/05-calendar-and-recalls.png) above.)*

### 7.1 The 5-Tab In-App Notification Portal

ExamOrbit includes a centralized **Notification Portal** that surfaces every urgent action and upcoming milestone across five structured tabs:

| Tab | What It Shows |
| --- | --- |
| **All Notifications** | Combined view of App Update status, Action Needed past-due exams, Active Alerts, and Upcoming 30-Day scheduled notifications. |
| **Action Needed** | Scheduled examinations whose confirmed `Exam Date` has already passed without being marked `Completed`. |
| **Active Alerts** | Currently active Smart Recall alerts triggered today across your exams, ordered by priority (`critical` → `high` → `medium` → `info`). |
| **Upcoming 30-Day** | Pre-computed **Scheduled Email Queue** showing upcoming reminders scheduled over the next 30 days. |
| **Sent History** | Audit log of emailed recalls already delivered (`EmailReminderLog`). |

- **Unseen Notification Tracking:** Tracks newly surfaced notifications in your session with `New` badges until opened in the Notification Portal.
- **Inline 1-Click Resolution:** Resolving an alert doesn't require opening edit forms:
  - For past-due exams: click **Completed (Present)**, **Completed (Absent)**, or **Reschedule / Edit**.
  - For active recalls: click **Mark Applied**, **Mark City Info Checked**, or **Mark Admit Downloaded** to resolve and silence that alert immediately.

### 7.2 Complete Specification of the 7 Smart Recall Rules

ExamOrbit evaluates 7 toggleable recall rules across all non-cancelled exams:

| # | Recall Rule | Exact Trigger Window | Priority | Stop Condition | Quick Action |
| :-: | --- | --- | :---: | --- | --- |
| **1** | **Form Last Date Recall** | `0` to `5` days before `Last Date` while `Applied Status = Not Started` | `high` (`critical` if `≤ 1` day) | Stops once marked `Applied` or `Not Applicable` | `Mark Applied` |
| **2** | **City Intimation Slip** | `5` to `10` days before confirmed `Exam Date` | `medium` | Stops once `City Intimation Checked` or `Admit Card Downloaded` | `Mark City Info Checked` |
| **3** | **Admit Card Recall** | `1` to `4` days before confirmed `Exam Date` | `high` | Stops once `Admit Card Downloaded` is checked | `Mark Admit Downloaded` |
| **4** | **5-Day Early Exam Notice** | `2` to `5` days before confirmed `Exam Date` | `high` | Stops once `Exam Status = Completed` (or `No Exam` / `Cancelled`) | — |
| **5** | **1-Day & Exam-Day Urgent Alert** | `0` to `1` day before confirmed `Exam Date` (`TODAY` / `TOMORROW` checklist + Shift + Reg No) | `critical` | Stops once `Exam Status = Completed` (or `No Exam` / `Cancelled`) | — |
| **6** | **Tentative Window Alert** | `0` to `10` days before `Tentative Start Date` when no confirmed `Exam Date` is set | `info` | Stops once a confirmed `Exam Date` is added or status changes | — |
| **7** | **Answer Key & Result Check** | Answer Key: `-2` to `+1` days around `Answer Key Date` (if `Actual Score` is empty) • Result: `0` to `2` days before `Result Date` | `info` | Answer Key stops once `Actual Score` is entered; Result stops once `Declared` | — |

### 7.3 Automated Gmail SMTP Email Alerts & Windows Background Task

When you optionally enable automated email recalls in **Settings → Email Alerts**:

- **Fixed Verified Sender & Configurable Owner Recipient:** Uses the built-in verified ExamOrbit Gmail sender (`ExamOrbit <sender>`) and delivers alerts to your **Owner / Recipient Email** (falling back to Account Email → Applicant Profile Contact Email if left blank).
- **Rule-Level Toggles:** Each of the 7 recall categories can be enabled or disabled individually.
- **Urgency-Aware Subjects:** Emails containing critical alerts (`Exam Today/Tomorrow`, `Last Date Today`) use `[URGENT Exam Alert]`, while standard alerts use `[ExamOrbit Recall]`.
- **Manual Controls:**
  - `Save Email Settings`
  - `Send Test Email`
  - `Check & Send Due Recalls Now`
  - `Refresh Scheduled Queue`
- **Automatic Periodic Checks & Strict Deduplication:**
  - When enabled and online, checks on app launch and every **30 minutes** while the app is open.
  - Deduplicates per `(exam, reminder_kind, date)` so **no exam/stage reminder is ever emailed more than once on the same calendar day**.
- **Windows Daily Background Task (Even When App Is Closed):**
  - You can install a **Windows Scheduled Background Task** with a chosen daily run time (e.g., `09:00`) directly from Email Alert Settings, and disable/remove it anytime.

### 7.4 Chapter 7 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| Evaluates 7 stage-aware recall rules and shows prioritized alerts in the 5-tab Notification Portal. | Does **not** trigger city, admit, or exam-day alerts for `Completed`, `Cancelled`, or `Exam Type = No Exam` records. |
| Sends deduplicated Gmail SMTP recalls (max once per exam/stage/day) when online, plus optional Windows daily background sending. | Does **not** crash or block app usage when offline — email delivery is skipped safely until online. |
| Lets you resolve recalls in 1 click (`Mark Applied`, `Mark City Info Checked`, `Mark Admit Downloaded`). | Does **not** send SMS, WhatsApp messages, or mobile phone push notifications. |
| Surfaces past-due scheduled exams for explicit `Present` / `Absent` / `Reschedule` confirmation. | Does **not** allow configuring arbitrary third-party SMTP server hosts inside the UI. |

---

## Chapter 8: Personal Applicant Profile & 1-Click Form Copy Sheet

![Personal Applicant Profile & 1-Click Form Copy Sheet](docs/images/06-profile-copy-sheet.png)

### 8.1 Why the Applicant Profile Exists

Government exam portals repeatedly ask for the exact same identity numbers, addresses, parent names, marks, and One-Time Registration (OTR) IDs. Typing them from scratch or hunting through old PDFs leads to typos on final form submissions. ExamOrbit keeps a dedicated **Personal Info** workspace paired with a clean **1-Click Copy Sheet**.

### 8.2 Complete Applicant Profile Field Catalog

| Group | Fields Included | Validation & Limits |
| --- | --- | --- |
| **Account Sync** | `Account Username`, `Contact Email` | Saving updates your owner username and email automatically |
| **Identity** | `Full Name` (`150`), `Father's Name` (`150`), `Mother's Name` (`150`), `Date of Birth`, `Gender` (`Male`, `Female`, `Other`, `Prefer not to say`), `Category` (`UR / General`, `OBC`, `OBC-NCL`, `SC`, `ST`, `EWS`), `Nationality` (`60`, default `Indian`), `Identification Mark` (`200`) | Rejects leading spreadsheet formula prefixes (`=`, `+`, `-`, `@`) |
| **Contact & Address** | `Mobile Number` (`30`), `Alternate Mobile` (`30`), `Contact Email` (`200`), `Present Address` (`600`), `Permanent Address` (`600`) | Multi-line addresses allow `- ` bullet formatting |
| **IDs & Board OTRs** | `ID Proof Type` (`60`), `ID Proof Number` (`80`), **`SSC OTR ID`** (`80`), **`RRB Registration ID`** (`80`), **`UPSC OTR ID`** (`80`), `Other Board IDs` (`500`) | Stored locally in your private SQLite profile |
| **Education & Notes** | `Highest Qualification` (`150`), `Board / University` (`200`), `Passing Year` (`20`), `Percentage / CGPA` (`30`), `Extra Notes` (`1,000`) | All text fields validated before saving |

### 8.3 1-Click Clipboard Copy Sheet Behavior

- Displays every populated field cleanly in a side-by-side copy sheet (`Full Name`, `Father's Name`, `Mother's Name`, `Date of Birth`, `Gender / Category`, `Mobile Number`, `Email Address`, `Identification Mark`, `Govt ID Number`, `SSC OTR ID`, `RRB Registration ID`, `UPSC OTR ID`, `Highest Qualification`, `Present Address`, `Permanent Address`).
- Blank fields are automatically hidden so your Copy Sheet stays compact and fast to scan.
- Clicking **Copy** copies that exact value to your clipboard for pasting into any government exam portal.

### 8.4 Chapter 8 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| Stores all personal, ID, OTR, address, and academic details locally for instant clipboard copying. | Does **not** auto-fill external browser tabs or auto-submit government exam forms. |
| Automatically hides blank fields in the 1-Click Copy Sheet and syncs username/contact email changes. | Does **not** share profile data with external websites or third parties. |
| Validates text fields against spreadsheet formula injection prefixes. | Does **not** store scanned photos/signatures inside the Profile form (PDF documents attach per Exam). |

---

## Chapter 9: Zero-Knowledge Encrypted Credentials Vault

![Encrypted Credentials Vault — Client-Side AES-256-GCM Security](docs/images/07-encrypted-vault-security.png)

![Zero-Knowledge Vault Cryptographic Pipeline](docs/images/07b-vault-architecture-visual.jpg)

### 9.1 Separate Master Password & Zero-Knowledge Architecture

Exam portals (`SSC`, `RRB`, `UPSC`, `IBPS`, state PSCs) require dedicated usernames, passwords, registration numbers, and recovery hints. ExamOrbit keeps these **completely isolated** from your normal exam tracker tables inside a **Zero-Knowledge Encrypted Credentials Vault**:

1. **First-Time Vault Initialization:** You create a dedicated **Vault Master Password** (minimum 4 characters; strong passphrase recommended) and acknowledge that losing it makes stored credentials permanently unrecoverable.
2. **Verifier Sentinel:** An encrypted sentinel envelope (`VaultVerifier`) lets the browser verify your Master Password locally without ever sending the Master Password to the backend.
3. **Client-Side Key Derivation & Encryption:**
   - Key Derivation: **PBKDF2-HMAC-SHA-256** with **310,000 iterations**.
   - Cipher: **AES-256-GCM** using a fresh random **16-byte salt** and **12-byte IV** for every single credential record.
   - Storage: Django and SQLite store **only Base64 ciphertext, salt, IV, and algorithm metadata** (maximum `32,768` Base64 characters per ciphertext envelope).

### 9.2 Fields Protected Inside Each Vault Record

| Field | Requirement | Purpose & Limits |
| --- | --- | --- |
| **Portal Name** | Required | Up to `120` chars (e.g., `SSC`, `RRB`, `WBPSC`) |
| **OTP Method** | Optional | Up to `60` chars — **descriptive label only** (e.g., `SMS`, `Email`, `Authenticator app`) |
| **Official Login URL** | Optional | Valid `http://` or `https://` URL (up to `2,048` chars) |
| **Login ID / Username** | Required | Up to `200` chars |
| **Password** | Required | Up to `500` chars (masked by default with **Show/Hide** toggle) |
| **Registration Number** | Optional | Up to `100` chars |
| **Recovery Hint** | Optional | Up to `200` chars |
| **Notes** | Optional | Up to `1,000` chars (must not contain live OTPs or recovery codes) |

### 9.3 Unlocked In-Memory Workspace Controls

While unlocked in memory:

- **Client-Side Instant Search:** Filters decrypted records directly in memory without making server search requests with plaintext keywords.
- **Show / Hide Toggle:** Reveals or masks individual passwords on demand (both in the list and inside the Add/Edit modal).
- **1-Click Copy Actions:** Dedicated **Copy ID** and **Copy Password** buttons.
- **Manual Lock & Live Auto-Lock Countdown:**
  - Live countdown badge (`Auto-locks in MM:SS`) with selectable timeout: **`2 min`**, **`5 min` (default)**, or **`10 min`**.
  - Clicking **Lock** (or reaching timeout) immediately clears the Master Password and all decrypted records from memory.

### 9.4 Strict Server Rejection Rules & Environment Guard

- **Forbidden Plaintext Key Guard:** The backend explicitly inspects incoming Vault JSON payloads and **rejects** any object containing plaintext keys such as `password`, `loginId`, `login_id`, `loginUrl`, `portalName`, `registrationNumber`, `recoveryHint`, `otpMethod`, `notes`, `masterPassword`, `derivedKey`, `plaintext`, `secret`, `otp`, `otpCode`, `recoveryCode`, or `authenticatorSecret`.
- **Web Crypto Availability Guard:** If `window.crypto.subtle` is unavailable (for example, accessing over insecure plain HTTP on a non-localhost network address), a prominent danger banner appears and **both saving and unlocking are strictly disabled** — plaintext fallback is never allowed.

### 9.5 Chapter 9 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| Encrypts every credential in memory with `AES-256-GCM` + `PBKDF2-HMAC-SHA-256` (`310,000` iterations, `16B` salt, `12B` IV) before reaching Django/SQLite. | Master Password, derived keys, and plaintext passwords are **never** sent to Django or stored in SQLite, `localStorage`, `sessionStorage`, cookies, or URLs. |
| Supports client-side search, Show/Hide, 1-click Copy ID/Password, manual Lock, and `2 / 5 / 10 min` auto-lock. | Does **not** store live OTP codes or TOTP authenticator seeds (blocked by server validation). |
| Exports and restores ciphertext-only Vault JSON backups (`≤ 2 MB`). | Does **not** provide a Master Password reset/recovery option — forgotten Master Passwords mean permanent data loss for Vault items. |
| Strictly disables Vault operations if Web Crypto API is unavailable. | Does **not** fall back to plaintext or weak obfuscation under any condition. |

---

## Chapter 10: Backup, Export, Restore, Excel Import & Offline Privacy

![Backups, Formula-Safe Exports, Offline Firewall & App Updates](docs/images/08-backup-export-offline.png)

![Backups, Offline Firewall & Windows Desktop Architecture](docs/images/08b-backups-desktop-visual.jpg)

### 10.1 Complete Data Portability Matrix

ExamOrbit ensures you never get locked into a proprietary format. From **Settings → Backup & Restore** (and Exam Tracker / Vault toolbars), you can export and restore data across multiple formats:

| Format / Tool | Direction | What Is Included | Key Rules & Limits |
| --- | --- | --- | --- |
| **Exams JSON** | Export & Restore | All examination records + custom departments | Portable JSON restore; excludes uploaded PDF file binaries |
| **Formula-Safe CSV** | Export | Filtered & sorted examination table | Automatically neutralizes leading `=`, `+`, `-`, `@`, tab, and CR characters to prevent Excel/Sheets formula injection |
| **iCalendar (`.ics`)** | Export | Exam dates, deadlines, and milestone dates | Standard `.ics` format for Google Calendar, Outlook, and Apple Calendar |
| **Encrypted Vault JSON** | Export & Restore | `VaultVerifier` + all `VaultCredential` ciphertext envelopes | Ciphertext-only (`2 MB` max upload on restore); original Master Password still required to decrypt; skips duplicate UUIDs cleanly |
| **Excel Import (`import_excel`)** | CLI / Source Import | Exam rows starting from **row 11 onward** | Idempotent management command; strictly skips rows 1–10 and **never** imports login/credential rows |
| **Baseline Seed (`import_baseline_exams`)** | CLI / Source Import | Preconfigured baseline exam records | Idempotent management command for quick initial setup in source deployments |

### 10.2 Offline Firewall & Single-Instance Protection (Desktop App)

- **Offline Network Firewall:** In Desktop Mode, the Electron shell blocks outbound network requests from the application UI and restricts navigation strictly to the local loopback backend origin (external links open safely in your system browser only when clicked).
- **Single-Instance Guard:** Prevents launching conflicting duplicate desktop windows against the same local database.
- **Native Save / Open Dialogs:** Exports, backups, and `.sqlite3` database selection use standard Windows Save/Open file dialogs.

### 10.3 Built-In GitHub Release Updater (Desktop App)

- **Optional Online Update Check:** When you have an internet connection, ExamOrbit can check GitHub Releases for `DooarsPrajukti/Exam-Orbit` (automatically on launch if enabled, or manually via **Settings** or **Notification Portal**).
- **User-Controlled Download & Install:** Displays the newest version badge and release notes, and only downloads and launches the Windows installer when you click **Download & Update Now**.

### 10.4 Chapter 10 Summary: What Happens vs. What Does NOT Happen

| What Happens | What Does NOT Happen |
| --- | --- |
| Exports Exams JSON, formula-safe CSV, `.ics` calendar, and ciphertext-only Encrypted Vault JSON. | JSON and CSV backups do **not** embed PDF file binaries (back up your database folder to preserve PDFs). |
| CLI Excel import (`import_excel`) imports exam rows from row 11+ while skipping rows 1–10. | There is **no** in-app GUI `.xlsx` upload button, and credentials are never imported from Excel. |
| Desktop app blocks outbound UI network traffic via an offline firewall and checks GitHub Releases only for updates. | Does **not** silently install updates without user action or send personal data over the network. |

---

## Chapter 11: Technical Specifications, Hard Limits & Platform Matrix

![Technical Specifications, Validation Limits & Platform Support](docs/images/09-specs-and-boundaries-matrix.png)

### 11.1 Hard Validation Limits & Technical Parameters

| Area | Enforced Parameter / Limit |
| --- | --- |
| **Desktop App Version** | `1.0.2` (`ExamOrbit`, App ID `com.personal.examtracker`) |
| **Windows Installer** | Per-user NSIS Setup (`ExamOrbit Setup <version>.exe`, x64) + Portable Directory (`ExamOrbit.exe`, x64); allows custom install directory, creates Desktop & Start Menu shortcuts |
| **Backend & Desktop Runtime** | Python + Django `5.2.7` + Electron `35.1.2` + WhiteNoise `6.11.0` + OpenPyXL `3.1.5` |
| **Database Engine** | SQLite (default in Desktop & local mode) / PostgreSQL (`psycopg2-binary` optional in Web Mode) |
| **PDF Upload Limits** | `.pdf` extension + binary `%PDF-` header check + max **`5 MB`** (`5,242,880` bytes) per PDF file |
| **Vault Key Derivation** | `PBKDF2-SHA-256`, minimum **`310,000`** iterations (up to `2,000,000` accepted on envelopes) |
| **Vault Cipher & Nonce** | `AES-256-GCM`, random **`16-byte`** Salt, random **`12-byte`** IV per record |
| **Vault Payload Limits** | Max ciphertext Base64 length **`32,768`** chars; max Vault JSON backup upload **`2 MB`** (`2,097,152` bytes) |
| **Exam Record Limits** | `Department` ≤ `100` chars; `Exam Name` ≤ `200` chars; `Notes` ≤ `2,000` chars; `Year` `1990–2100`; `Scores` ≥ `0`; `URLs` ≤ `2,048` chars (`http://` or `https://`) |
| **Profile Limits** | `Addresses` ≤ `600` chars each; `Other Board IDs` ≤ `500` chars; `Extra Notes` ≤ `1,000` chars |
| **Screen Lock Auto-Lock** | `0` (Launch & `Ctrl+L` only), `5`, `10`, `15`, or `30` minutes |
| **Vault Auto-Lock** | `2`, `5` (default), or `10` minutes |
| **Email Recall Frequency** | Checks on launch & every `30` minutes when open & online; max **1 email per `(exam, stage, date)`**; `30-day` pre-computed queue |

---

## Chapter 12: Status Lifecycle Rules, Timeline Filters & Full UI Navigation Map

Understanding how each status choice and filter interacts across the **Dashboard**, **Exam Tracker**, **Calendar**, and **Notification Portal** ensures predictable results every time you update an examination.

### 12.1 Visual Examination Lifecycle State Flow

```mermaid
flowchart LR
    A["1. Notification Added (Not Started / Not Announced)"] --> B["2. Applied (Registration No + App PDF <= 5MB)"]
    B --> C["3. Tentative Window (Tentative Dates)"]
    C --> D["4. Scheduled (Confirmed Exam Date + Shift)"]
    D --> E["5. Pre-Exam Checklist (City Info + Admit PDF <= 5MB)"]
    E --> F["6. Exam Day Passed (Action Needed Prompt)"]
    F -->|Attended| G["7a. Completed (Present)"]
    F -->|Missed| H["7b. Completed (Absent)"]
    G --> I["8. Answer Key & Scores (Probable / Actual / Cutoff)"]
    I --> J["9. Result Declared"]
    A -->|Recruitment Dropped| K["Cancelled (Excluded from Upcoming & Alerts)"]
    B -->|Recruitment Dropped| K
    D -->|Recruitment Dropped| K
```

### 12.2 Exact Impact of Every Status Choice

#### A. Applied Status (`applied_status`)

| Choice | Dashboard KPI Impact | Closing Deadlines Card | Last-Date Recall Rule |
| --- | --- | --- | --- |
| **`Not Started`** | Increments `Not Applied`; increments `Upcoming Deadlines` if `Last Date ≥ today` | **Shown** when `Last Date ≥ today` | **Active** (`0–5` days before `Last Date`) |
| **`Applied`** | Increments `Applied`; increments department Applied % | **Hidden** (already applied) | **Stops immediately** |
| **`Not Applicable`** | Excluded from `Applied` and `Not Applied` | **Hidden** | **Stops immediately** |

#### B. Exam Status (`exam_status`)

| Choice | Dashboard KPI Impact | Upcoming Exams & 30-Day Timeline | Recall Engine & Overdue Prompt |
| --- | --- | --- | --- |
| **`Not Announced`** | Counted in `Total Exams` only (unless future dates exist) | Shown only if future dates are entered | Form Last Date recall still runs if `Not Started` |
| **`Tentative`** | Increments `Tentative` and `Upcoming Exams` | **Shown** in Upcoming Exams & Tentative Calendar badges | Triggers `Tentative Window` recall (`0–10` days before start) |
| **`Scheduled`** | Increments `Upcoming Exams` if future date or active | **Shown** in Upcoming Exams & Calendar | Triggers City Intimation, Admit Card, 5-Day & 1-Day recalls; triggers **Action Needed** overdue prompt once `Exam Date < today` |
| **`Completed`** | Increments `Completed`; increments `Results Awaited` if `Result Status = Not Announced` | Removed from Upcoming Exams | Exam-day, city, admit, and overdue prompts **stop**; Answer Key & Result recalls remain active if dates are set |
| **`Cancelled`** | Counted in `Total Exams` only | **Completely excluded** from Upcoming, Deadlines, 30-day Timeline & Calendar | **All recalls & overdue prompts stop** |

#### C. Attendance (`attendance`)

| Choice | Meaning | How It Is Set |
| --- | --- | --- |
| **`Unknown`** | Default before exam is taken or confirmed | Automatic on new exams |
| **`Present`** | Candidate appeared in the examination | Attendance Sheet 1-click button, Batch Action, or Overdue **Completed (Present)** prompt |
| **`Absent`** | Candidate missed or skipped the examination | Attendance Sheet 1-click button, Batch Action, or Overdue **Completed (Absent)** prompt |

#### D. Result Status (`result_status`)

| Choice | Dashboard KPI Impact | Result Recall Rule |
| --- | --- | --- |
| **`Not Announced`** | Increments `Results Awaited` if `Exam Status = Completed` | Triggers `Result Check` recall if `Result Date` is `0–2` days away |
| **`Awaited`** | Increments `Results Awaited` and Pending Results list | Triggers `Result Check` recall if `Result Date` is `0–2` days away |
| **`Declared`** | Increments `Results Declared` | **Stops** `Result Check` recall |
| **`Not Applicable`** | Excluded from `Results Awaited` and `Results Declared` | Active only if a `Result Date` is manually set |

### 12.3 Timeline Filter Presets (Exact Behavior)

When filtering inside **Exam Tracker**, **Exam Schedule**, **Attendance**, or **Results**, each Timeline preset behaves deterministically:

| Timeline Filter | What Records Match | What Records Are Excluded |
| --- | --- | --- |
| **`Upcoming`** | Non-cancelled, non-completed exams with future `Exam Date` / `Tentative Date` (`≥ today`) or status `Scheduled` / `Tentative` | `Completed`, `Cancelled`, and past-only unscheduled entries |
| **`Not Upcoming`** | Everything not matching `Upcoming` (completed, cancelled, or past records) | All active `Upcoming` records |
| **`Confirmed Upcoming`** | Exams with confirmed `Exam Date ≥ today` and status not `Completed` / `Cancelled` | Tentative-only exams without confirmed dates |
| **`Tentative Only`** | Exams marked `Tentative` OR having tentative date range without a confirmed `Exam Date` (excluding `Completed` / `Cancelled`) | Confirmed-date exams and finished/cancelled exams |
| **`Not Announced`** | Exams marked `Not Announced` or lacking both confirmed and tentative dates (excluding `Completed`, `Cancelled`, `Scheduled`) | Scheduled or tentative-dated exams |
| **`Overdue`** | Exams with confirmed `Exam Date < today` that are still not marked `Completed` or `Cancelled` | Completed, cancelled, and future exams |

### 12.4 Complete UI Navigation & Shortcut Map

| Area | Navigation Label | Purpose of Screen |
| --- | --- | --- |
| **Overview** | `Dashboard` | 9 live KPIs, priority Upcoming Exams, Closing Deadlines, 7d/30d events, Department progress, Pending Results |
| **Overview** | `Exam Tracker` | Searchable, filterable, sortable table of all exams with batch updates, saved views, CSV/JSON exports |
| **Overview** | `Exam Calendar` | Color-coded monthly milestone grid + `.ics` calendar export |
| **Quick Entry** | `+ Add Examination` | Full creation form for a new examination + PDF upload |
| **Quick Entry** | `+ Add Department` | Manage default & custom recruitment boards/departments with per-dept stats |
| **Update Stages** | `Exam Schedule` | Update tentative range, confirmed date, shift, status, city/admit flags & admit PDF (`due` pill shows overdue count) |
| **Update Stages** | `Attendance` | 1-click **Present** / **Absent** marking across exams |
| **Update Stages** | `Answer Key & Result` | Record answer key date, probable/actual/cutoff scores & result status |
| **Security & Backup** | `Credentials Vault` | Independent Master Password unlock, AES-256-GCM records, Copy ID/Password, auto-lock, encrypted backup |
| **Security & Backup** | `Personal Info` | Applicant Profile editor + 1-click Form Copy Sheet (including SSC/RRB/UPSC OTR IDs) |
| **Alerts** | `Notification Portal` | 5-tab alert center (`All`, `Action Needed`, `Active Alerts`, `Upcoming 30-Day`, `Sent History`) + App Update banner |
| **Settings** | `Settings → Overview` | Account info, app version, quick links & update check |
| **Settings** | `Settings → Backup & Restore` | Exams JSON export/restore, CSV export, `.ics` export, Encrypted Vault JSON export |
| **Settings** | `Settings → Email Alerts` | Owner recipient email, 7 recall rule toggles, Gmail test/send controls, Windows Daily Background Task, 30-day queue |
| **Settings** | `Settings → Storage & Lock` | Desktop DB path viewer, File Explorer opener, Screen-Lock-verified DB Move/Switch, Lock password & idle timer (`Ctrl+L`) |

---

## Chapter 13: Real-World User Scenarios & Operational Playbooks

These practical scenarios show **exactly what happens and what does not happen** during day-to-day usage without needing to understand internal code.

### 13.1 Scenario A: Tracking a Brand-New Govt. Notification from Day 1 to Final Result

1. **Notification Published:** You click `+ Add Examination`, pick `SSC` (or add a new department), enter the Exam Name, Exam Type (`Tier-1`), `Application Start Date`, and `Last Date`, leave `Applied Status = Not Started`, and save.
   - *What Happens:* `Total Exams` and `Not Applied` KPIs increment; the exam appears in **Closing Application Deadlines** and **Exam Calendar**; within 5 days of `Last Date`, a `FORM FILLUP` / `LAST DATE DUE` recall triggers.
   - *What Does NOT Happen:* No automatic connection to `ssc.gov.in` is made.
2. **Form Submitted:** You fill the form on the official website (using your **1-Click Copy Sheet**), download the confirmation PDF, open the exam in ExamOrbit, set `Applied Status = Applied`, paste your `Registration Number`, and upload the confirmation PDF (`≤ 5 MB`).
   - *What Happens:* `Applied` KPI increments, `Not Applied` decrements, the exam leaves Closing Deadlines, and the Last Date recall **stops immediately**.
3. **Tentative Month Announced:** You open **Exam Schedule**, set `Exam Status = Tentative`, and fill `Tentative Date Range (From–To)`.
   - *What Happens:* `Tentative` and `Upcoming Exams` KPIs increment; a `Tentative Window` alert appears within 10 days before the start date.
4. **Confirmed Date & City Intimation:** Once the board announces the date, you set `Confirmed Exam Date`, `Shift`, and `Exam Status = Scheduled`.
   - *What Happens:* 10–5 days before exam day, `CITY INFO (10D)` reminds you to check your exam city; 4–1 days before, `ADMIT CARD` reminds you to download your admit card; 5 days before and 1 day/morning of exam, countdown alerts trigger.
5. **Admit Card Downloaded & Uploaded:** You upload the Admit Card PDF (`≤ 5 MB`) and click **Mark Admit Downloaded** (or check the box).
   - *What Happens:* Both the `ADMIT CARD` and `CITY INFO` recalls stop, while the 5-day and urgent 1-day exam reminders stay active until exam day.
6. **Exam Day Passes:** The day after the exam, ExamOrbit shows an **Action Needed** overdue banner.
   - *What Happens:* You click **Completed (Present)**. `Completed` increments, `Attendance` becomes `Present`, and `Results Awaited` increments (since `Result Status` is still `Not Announced`).
   - *What Does NOT Happen:* ExamOrbit never assumes you attended or missed the exam without your click.
7. **Answer Key & Final Result:** You open **Answer Key & Result**, record `Answer Key Date`, `Probable Score`, and later `Actual Score`, `Cutoff Score`, `Result Date`, and `Result Status = Declared`.
   - *What Happens:* `Results Declared` increments and result-check alerts stop.

### 13.2 Scenario B: Managing Multi-Stage Recruitments (Tier-1, Tier-2, Skill Test, DV)

Many government exams have sequential tiers (`CBT-1` → `CBT-2` → `CBAT` → `Document Verification` → `Medical Test`).

- **How ExamOrbit Tracks Them:** Create a separate examination record per stage using the **Exam Type** selector (`CBT-1`, `CBT-2`, `Tier-1`, `Tier-2`, `Skill Test`, `Typing Test`, `PET / PST`, `Document Verification`, `Medical Test`, `Interview`) under the same Department and Year.
- **Why Separate Stage Records Work Better:** Each tier gets its own exam date, shift, admit card PDF, attendance status, answer key date, cutoff score, and result status — and **Sort Studio** lets you search or filter by Department or Year to view every stage together.

### 13.3 Scenario C: Handling Postponed or Cancelled Examinations

- **If Postponed to an Unconfirmed Month:** Open **Exam Schedule**, clear `Confirmed Exam Date`, switch `Exam Status` back to `Tentative`, and update `Tentative Date Range`. Past-due warnings disappear and `Tentative Window` alerts resume for the new range.
- **If Officially Cancelled:** Set `Exam Status = Cancelled`.
  - *What Happens:* The record stays safely in your history (`Exam Tracker` & `Total Exams`), while **every** upcoming counter, calendar event, email queue item, and recall alert for that exam is suppressed immediately.

### 13.4 Scenario D: Filling an Exam Form Fast & Storing Portal Login Safely

1. Open **Personal Info** to view your **1-Click Copy Sheet** (Name, DOB, Category, SSC/RRB/UPSC OTR ID, Addresses, Qualification) and copy values into the official portal in seconds.
2. Open **Credentials Vault**, unlock with your **Vault Master Password**, click **+ Add Credential**, and save the Portal Name, Official Login URL, Login ID, Password, Registration Number, Recovery Hint, and OTP Method label (e.g., `"SMS"`).
3. Before clicking Save, your browser encrypts the entry using `AES-256-GCM` (`PBKDF2-HMAC-SHA-256`, `310,000` iterations). After `2 / 5 / 10` minutes of inactivity (or clicking **Lock**), decrypted fields are wiped from memory.

### 13.5 Scenario E: Moving ExamOrbit to a New Windows PC

| Method | Preserves Exam Records & Depts? | Preserves Uploaded PDFs? | Preserves Vault Credentials? | Requires Old Master Password? |
| --- | :---: | :---: | :---: | :---: |
| **Copy Database Folder + Open Existing DB** | **Yes** | **Yes** | **Yes** | **Yes** (to unlock Vault) |
| **Export Exams JSON + Encrypted Vault JSON** | **Yes** | **No** (copy PDFs separately) | **Yes** | **Yes** (to decrypt restored Vault) |

---

## Chapter 14: Frequently Asked Questions (Extended Reference)

### Usage & Offline Operation

**1. Can I use ExamOrbit completely without internet?**  
Yes. All core features — Dashboard, Exam Tracker, Schedule, Attendance, Results, PDF attachments, Calendar, Profile Copy Sheet, Credentials Vault, and JSON/CSV/ICS backups — work **100% offline**. Internet is only needed if you choose to send Gmail recall emails or check for new GitHub releases.

**2. Does ExamOrbit store anything in the cloud or send analytics?**  
No. Your SQLite database, PDFs, profile, and encrypted Vault records stay strictly on your PC. There is zero cloud sync and zero telemetry.

**3. Can multiple students share one ExamOrbit installation with separate accounts?**  
No. ExamOrbit is intentionally designed as a **single-owner** personal application with public registration disabled.

**4. Is there a macOS or Linux desktop installer?**  
Packaged desktop installers (`ExamOrbit Setup <version>.exe` and portable `ExamOrbit.exe`) target **Windows (x64)** only. Users on macOS or Linux must run the underlying Django web application manually from source.

### Passwords, Screen Lock & Credentials Vault

**5. Is my Desktop Screen Lock password the same as my Credentials Vault Master Password?**  
No. They are completely separate. Unlocking the Desktop Screen Lock opens the application workspace, while the Credentials Vault always requires its own independent **Vault Master Password** to decrypt saved logins.

**6. What happens if I forget my Vault Master Password?**  
Because ExamOrbit uses zero-knowledge client-side encryption (`AES-256-GCM` + `PBKDF2-HMAC-SHA-256`) and never saves your Master Password anywhere, **forgotten Vault Master Passwords cannot be reset or recovered**, and encrypted records inside the Vault become permanently unreadable.

**7. Why can't I store live OTP codes or TOTP authenticator secrets in the Credentials Vault?**  
ExamOrbit's Vault server validation explicitly blocks plaintext secret fields and OTP/TOTP seeds (`otp`, `otpCode`, `recoveryCode`, `authenticatorSecret`) to prevent turning the utility into a single-factor authenticator store. The `OTP Method` field is strictly a label (e.g., `"SMS"` or `"Email"`).

**8. Why does the Vault lock itself automatically after a few minutes?**  
For security, the Vault keeps decrypted credentials strictly in memory and clears them automatically after your chosen timeout (`2`, `5`, or `10` minutes), or immediately when you click **Lock**.

**9. Can someone move my desktop database file without my permission?**  
Inside the app, both **Copy & Move Database** and **Switch to Existing `.sqlite3` File** are blocked unless you enter the current **Screen Lock Password**.

### Exams, PDFs, Calendar & Notifications

**10. Does ExamOrbit automatically check SSC, RRB, or UPSC websites for admit cards or results?**  
No. ExamOrbit never scrapes external government websites or logs into portals for you. You record dates, links, and PDFs yourself, and ExamOrbit tracks countdowns, flags overdue exams, and reminds you via its 7 smart recall rules.

**11. Can ExamOrbit auto-fill government exam application forms inside Chrome or Edge?**  
No. ExamOrbit provides a **Personal Applicant Profile & 1-Click Form Copy Sheet** so you can copy fields cleanly to your clipboard in one click and paste them manually.

**12. Can I upload Admit Card PDFs and Application PDFs into ExamOrbit?**  
Yes. Each exam supports separate **Application PDF** and **Admit Card PDF** uploads up to **5 MB** each (validated by `.pdf` extension and binary `%PDF-` signature).

**13. Why was my uploaded file rejected even though it had `.pdf` in the filename?**  
ExamOrbit checks the actual binary file header (`%PDF-`) as well as the `5 MB` limit. Renamed images, Word documents, HTML pages, or corrupted files without a `%PDF-` header are rejected.

**14. Why do past-due exams stay in an "Action Needed" banner instead of automatically becoming "Completed"?**  
ExamOrbit cannot know whether you actually attended (`Present`), skipped (`Absent`), or whether the board postponed the exam. Explicit 1-click confirmation ensures accurate attendance and result tracking.

**15. Will I get duplicate reminder emails if I open the app five times in one day?**  
No. Email deliveries are deduplicated per exam, reminder type, and calendar date (`EmailReminderLog`), ensuring **at most one email per exam/stage per day**.

**16. Can I get reminder emails even when the ExamOrbit desktop app is closed?**  
Yes, on Windows. Inside **Settings → Email Alerts**, you can enable the **Windows Daily Background Task** and pick a daily run time. Your PC must be powered on and online at that time for Gmail SMTP delivery to run.

**17. Does ExamOrbit send SMS, WhatsApp, or phone push notifications?**  
No. Reminders appear inside the in-app Notification Portal and (when enabled and online) via Gmail SMTP email alerts.

### Backups, Exports & Updates

**18. What is the difference between Exams JSON backup and Encrypted Vault JSON backup?**  
**Exams JSON** exports your examinations and departments (excluding PDF files). **Encrypted Vault JSON** exports your ciphertext Vault records and verifier envelope — it never contains plaintext passwords and still requires your Master Password to decrypt after restore.

**19. Why does CSV export modify values that start with `=`, `+`, `-`, or `@`?**  
To protect you from spreadsheet formula injection when opening exported `.csv` files in Microsoft Excel or Google Sheets.

**20. How do updates work in the Windows Desktop App?**  
When online, ExamOrbit checks GitHub Releases (`DooarsPrajukti/Exam-Orbit`), shows the version and release notes, and only downloads/launches the installer when you explicitly click **Download & Update Now**.

---

## Chapter 15: Input Validation Rules, Error Prevention & Department Management

ExamOrbit enforces strict client-side and server-side validation rules so corrupted files, dangerous spreadsheet formulas, malformed URLs, or accidental plaintext secrets never enter your local database.

### 15.1 Validation Guard Summary (Accepted vs. Rejected)

| Input Category | What Is Accepted | What Is Rejected |
| --- | --- | --- |
| **Examination Names & Text Fields** | Clean alphanumeric text, punctuation, and (in multi-line notes) `- ` bullet lines | Any leading `=`, `+`, `@`, tab, CR, or bare leading `-` (spreadsheet formula injection protection) |
| **External Portal & PDF URLs** | Valid `http://` or `https://` URLs up to `2,048` characters | `javascript:`, `ftp://`, `file://`, URLs with whitespace, or control characters |
| **Application & Admit Card PDFs** | `.pdf` files ≤ `5 MB` starting with binary `%PDF-` signature | Files > `5 MB`, `.jpg`/`.docx`/`.html` files, or renamed files without a `%PDF-` header |
| **Application & Exam Dates** | Logical chronological ranges (`Start ≤ Last Date`, `Tentative Start ≤ Tentative End`) | Inverted date ranges where an end/last date is earlier than its start date |
| **Exam Scores & Years** | Non-negative decimals (`≥ 0.00`, up to `8` digits) and Years `1990–2100` | Negative scores (`< 0`) or years outside `1990–2100` |
| **Encrypted Vault Payloads** | Valid Base64 ciphertext (`≤ 32,768` chars), `16B` salt, `12B` IV, `AES-256-GCM`, `PBKDF2-SHA-256` (`310,000–2,000,000` iterations) | Any JSON payload containing plaintext keys (`password`, `login_id`, `otp`, `otp_code`, `recoverycode`, `authenticatorsecret`, `plaintext`, etc.) |
| **Encrypted Vault Backups** | Valid UTF-8 `.json` files ≤ `2 MB` matching `PERSONAL_EXAM_TRACKER_ENCRYPTED_VAULT` schema | Files > `2 MB`, non-`.json` files, malformed JSON, or unrecognized backup types |
| **Database Relocation (Desktop)** | Valid writable new path or readable existing `.sqlite3` / `.db` file verified with Screen Lock password | Missing/wrong Screen Lock password or invalid non-SQLite database files |

### 15.2 Department Management & Progress Analytics

From **+ Add Department** (and automatically mirrored on the Dashboard):

- **Preloaded Government Recruitment Boards:** `SSC`, `RRB`, `WBPSC`, `BANK`, `ISRO`, `INDIA POST GDS`, `UPSC`, and `IBPS` are available out of the box.
- **Custom Departments:** Add any state PSC, railway zone, university, or entrance board (`max 100 chars`).
- **Per-Department Progress Cards:** Each department card summarizes:
  - Total examinations in that department
  - `Applied` count and visual progress bar (`Applied %` / `Completed %`)
  - `Scheduled` count
  - `Done` (`Completed`) count
  - `Declared` (`Result Declared`) count
- **Safe Department Deletion:** Unused custom departments can be removed directly from the Department list.

### 15.3 Recall & Email Deduplication Flow

```mermaid
flowchart TD
    R1["7 Smart Recall Rules Evaluated Against Active Non-Cancelled Exams"] --> R2{"Exam Marked Completed, Cancelled, or No Exam?"}
    R2 -->|Yes| R3["Suppress Exam-Day, City & Admit Alerts"]
    R2 -->|No| R4["Show Prioritized Badges in 5-Tab Notification Portal"]
    R4 --> R5{"Gmail Email Recalls Enabled & PC Online?"}
    R5 -->|No| R6["Keep In-App Alerts Only (Zero Errors Offline)"]
    R5 -->|Yes| R7{"Already Sent Today for Same Exam + Stage?"}
    R7 -->|Yes| R8["Skip Duplicate (Max 1 Email / Stage / Day)"]
    R7 -->|No| R9["Send Gmail SMTP Alert & Record in EmailReminderLog"]
```

---

## Chapter 16: Web-Mode Deployment, CLI Administration & Quick-Start Guide

While most Windows users install the standalone **ExamOrbit Desktop Application** (`ExamOrbit Setup <version>.exe`), ExamOrbit can also run directly as a private local or self-hosted **Django Web Application** from source.

### 16.1 Source / Web-Mode Quick Start

1. **Configure Environment:** Copy `.env.example` to `.env`, set `DJANGO_DEBUG=True` for local use (or `False` in production), and generate a strong `DJANGO_SECRET_KEY`.
2. **Install Dependencies:** `pip install -r requirements.txt`
3. **Apply Database Migrations:** `python manage.py migrate`
4. **Create the Single Owner Account:** `python manage.py init_owner --superuser` (refuses to create a second account if an owner already exists, preserving single-owner isolation).
5. **Optional Baseline or Excel Data Import:**
   - Seed the 17 baseline examination records: `python manage.py import_baseline_exams`
   - Or import exam rows (`row 11+` only) from a compatible Excel workbook: `python manage.py import_excel "<path-to-workbook.xlsx>"`
6. **Start Local Server:** `python manage.py runserver`

### 16.2 Environment Configuration Reference (`.env.example`)

| Variable | Default / Example | Purpose |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Random 50+ char key | Cryptographic signing key for Django sessions and CSRF |
| `DJANGO_DEBUG` | `True` (local) / `False` (prod) | Controls debug mode |
| `DJANGO_ALLOWED_HOSTS` | `127.0.0.1,localhost` | Allowed hostnames for web requests |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `http://127.0.0.1:8000,http://localhost:8000` | Trusted origins for CSRF protection |
| `DJANGO_SECURE_SSL_REDIRECT` | `False` (`True` behind HTTPS) | Enforces HTTPS redirects in production deployments |
| `DJANGO_SECURE_COOKIES` | `False` (`True` behind HTTPS) | Marks session and CSRF cookies `Secure` under HTTPS |
| `DB_ENGINE` | `sqlite3` (or `postgresql`) | Selects local SQLite or PostgreSQL (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`) |
| `OWNER_USERNAME`, `OWNER_EMAIL`, `OWNER_PASSWORD` | Optional | Supports non-interactive single-owner initialization via `init_owner` |

### 16.3 Important Web-Mode Requirement for Credentials Vault

- Web browsers only expose the native **Web Crypto API (`window.crypto.subtle`)** in secure contexts (**`https://`** or **`http://localhost` / `http://127.0.0.1`**).
- If you host ExamOrbit in Web Mode on a remote server without HTTPS, the Credentials Vault intentionally displays a warning banner and disables saving/unlocking rather than falling back to unencrypted storage.

---

## Chapter 17: Website Content & Feature Mapping Guide

This reference maps the verified capabilities in this handbook directly to landing-page sections and visual assets for the ExamOrbit website (**GitHub Pages**):

### 17.1 Landing-Page Section Map

| Website Section | Recommended Headline / Focus | Verified Facts to Highlight |
| --- | --- | --- |
| **Hero Banner** | *Offline-First Govt. Exam Tracker & Zero-Knowledge Credentials Vault* | Windows x64 Desktop App (`v1.0.2`), 100% offline SQLite storage, dynamic GitHub Releases download button (`DooarsPrajukti/Exam-Orbit`) |
| **Feature Card 1** | *Always-On Desktop Screen Lock & Storage Control* | First-run wizard, custom `.sqlite3` path, lock on launch, `Ctrl+L`, idle timeouts (`5–30 min`), Screen-Lock-verified DB relocation |
| **Feature Card 2** | *9-KPI Live Dashboard & Priority Timelines* | Live counts (`Total`, `Applied`, `Not Applied`, `Upcoming`, `Deadlines`, `Tentative`, `Completed`, `Awaited`, `Declared`), 7d & 30d event windows, dept progress bars |
| **Feature Card 3** | *End-to-End Exam Tracker & Dual 5 MB PDFs* | UUID records, 8 default + custom depts, 16 exam stages, dedicated Schedule/Attendance/Result workspaces, `%PDF-` 5 MB uploads, bulk updates, Sort Studio |
| **Feature Card 4** | *Monthly Calendar (`.ics`) & 7 Smart Recall Rules* | Color-coded calendar, `.ics` export, 5-tab Notification Portal, 7 recall rules, Gmail SMTP alerts (1/stage/day), Windows Daily Background Task |
| **Feature Card 5** | *Applicant Profile & 1-Click Form Copy Sheet* | Identity, contact, addresses, education, `SSC OTR`, `RRB Reg`, `UPSC OTR` IDs with instant clipboard copy (manual helper, no auto-submit) |
| **Feature Card 6** | *Zero-Knowledge AES-256-GCM Credentials Vault* | Independent Master Password, `PBKDF2-HMAC-SHA-256` (`310,000` iterations), `16B` salt, `12B` IV, ciphertext-only SQLite, `2/5/10 min` auto-lock |
| **Boundary / Transparency Block** | *What ExamOrbit Explicitly Does NOT Do* | Single-owner only, no cloud sync/telemetry, no external portal scraping or auto-fill, no Vault password reset, no live OTP/TOTP seeds, no SMS/WhatsApp |
| **Download Section** | *Direct GitHub Releases Sync* | Dynamically fetches latest tag, release notes, file sizes & installer `.exe` links via `api.github.com/repos/DooarsPrajukti/Exam-Orbit/releases/latest` with fallback to `/releases/latest` |

### 17.2 Visual Asset Inventory (`docs/images/`)

| Asset Filename | Handbook Chapter | Visual Purpose |
| --- | --- | --- |
| `00-examorbit-logo.png` | Cover | Official ExamOrbit brand icon |
| `01-overview-does-vs-doesnot.png` | Chapter 1 & 2 | Side-by-side matrix of What ExamOrbit Does vs. Does NOT Do |
| `02-onboarding-screen-lock.png` | Chapter 3 | First-Run Setup Wizard, DB path picker, and Always-On Screen Lock (`Ctrl+L`) |
| `03-dashboard-9-kpis.png` | Chapter 4 | Live 9-KPI command center, upcoming countdowns, and priority panels |
| `04-exam-tracker-lifecycle.png` | Chapter 5 | 6-stage lifecycle pipeline, Sort Studio, bulk actions & `%PDF-` 5 MB guards |
| `05-calendar-and-recalls.png` | Chapter 6 & 7 | Color-coded monthly calendar (`.ics`) + 7 smart recall rules & Gmail alerts |
| `06-profile-copy-sheet.png` | Chapter 8 | Structured Applicant Profile + 1-Click Clipboard Copy Sheet |
| `07-encrypted-vault-security.png` | Chapter 9 | Vault capabilities, blocked plaintext/OTP rules & zero-recovery policy |
| `07b-vault-architecture-visual.jpg` | Chapter 9 | Zero-knowledge 4-step encryption pipeline (`PBKDF2` → `AES-256-GCM` → SQLite) |
| `08-backup-export-offline.png` | Chapter 10 | 4-quadrant portability, formula-safe CSV, offline firewall & GitHub updater |
| `08b-backups-desktop-visual.jpg` | Chapter 10 | Visual architecture of portable exports, Vault JSON, CLI Excel & Windows desktop |
| `09-specs-and-boundaries-matrix.png` | Chapter 11 | Complete technical specifications, hard limits & unsupported targets card |

---

## Chapter 18: Edge-Case Behavior & Screen-by-Screen Action Matrix

This reference documents **exact edge-case behaviors** across every screen so there are zero surprises for users or website documentation.

### 18.1 Complete Edge-Case Behavior Reference

| Edge Case / Situation | What ExamOrbit Does | What ExamOrbit Does NOT Do |
| --- | --- | --- |
| **Exam Type set to `No Exam`** (e.g., merit-based recruitment like India Post GDS) | Suppresses unnecessary exam-day, city intimation, and admit-card recall alerts while still tracking application deadlines and results | Does **not** nag you with `Admit Card` or `Exam Tomorrow` alerts for merit-only entries |
| **Confirmed `Exam Date` is added after `Tentative` range** | Automatically switches Dashboard/Calendar priority to the confirmed `Exam Date` and stops `Tentative Window` alerts | Does **not** show duplicate tentative + confirmed calendar alerts for the same stage |
| **Exam `Exam Date` passes without clicking `Completed`** | Displays an **Action Needed** overdue banner and `due` badge on `Exam Schedule` with 1-click `Completed (Present)` / `Completed (Absent)` / `Reschedule` buttons | Does **not** silently guess your attendance or mark the exam completed |
| **PC is offline when Gmail Recall runs** | Skips email delivery gracefully, keeps all alerts visible in the Notification Portal, and logs the skipped status without errors | Does **not** freeze the UI, crash the desktop backend, or lose queued records |
| **You open the app 10 times on the same day with email alerts active** | Sends the day's reminder **at most once** per `(exam, reminder_kind, date)` via `EmailReminderLog` | Does **not** flood your inbox with repeated emails for the same exam stage on the same day |
| **You upload a `.jpg` or `.docx` renamed to `.pdf`** | Checks the binary `%PDF-` signature and rejects the upload immediately with a validation error | Does **not** save disguised non-PDF files to disk |
| **You upload a PDF larger than `5 MB`** | Rejects the file before saving and shows the `5 MB` limit error | Does **not** silently truncate or compress the PDF |
| **You try to move the Desktop `.sqlite3` DB without the Screen Lock password** | Blocks the move/switch action until the valid Screen Lock password is supplied | Does **not** allow unauthenticated relocation of your local database |
| **You access Web Mode over plain `http://` on a non-localhost IP** | Detects missing `window.crypto.subtle`, displays the danger banner, and locks out Vault save/unlock | Does **not** fall back to saving plaintext credentials |
| **You import a Vault JSON backup that includes already-existing UUIDs** | Restores only new records (`imported_count`) and cleanly skips existing UUIDs (`skipped_count`) without overwriting | Does **not** overwrite existing records or decrypt entries without the matching Master Password |
| **You export a table containing cells starting with `=`, `+`, `-`, or `@`** | Neutralizes formula prefixes on CSV export (and rejects them on form inputs) | Does **not** allow formula-injection payloads to execute in Excel or Google Sheets |
| **You delete a custom Department that no longer fits your list** | Removes the department entry from the quick selector list | Does **not** corrupt existing exam records using UUID primary keys |

### 18.2 Screen-by-Screen Action Availability Matrix

| Screen | Create | Edit | Delete | Bulk Update | Export / Backup | Copy Sheet / Clipboard |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Dashboard** | Quick `+ Add Exam` link | Quick `Completed` | — | — | — | — |
| **Exam Tracker** | `+ Add Exam` link | Detail / Edit link | Via Detail / Delete | Yes (4 batch actions) | CSV, JSON, `.ics` | 1-click Registration No copy |
| **Exam Calendar** | — | Click event to open | — | — | `.ics` Calendar | — |
| **Exam Schedule** | — | Update schedule, shift & admit PDF | — | — | — | — |
| **Attendance Sheet** | — | 1-click `Present` / `Absent` | — | — | — | — |
| **Answer Key & Result** | — | Update key date, scores & result | — | — | — | — |
| **Credentials Vault** | `+ Add Credential` (encrypted) | Edit encrypted entry | Delete with confirmation | — | Encrypted Vault JSON export/restore | Copy Login ID & Copy Password |
| **Personal Info** | Auto-created for owner | Edit profile & sync email | — | — | — | Full **1-Click Copy Sheet** |
| **Notification Portal** | — | Resolve flags (`Applied`, `City`, `Admit`, `Completed`) | — | — | — | — |
| **Settings (Backup / Email / Lock)** | — | Configure SMTP, 7 rules, Lock & DB path | Disable Windows task | — | Exams JSON, CSV, `.ics`, Vault JSON | — |

---

## Chapter 19: Glossary, Security Notice & License

### 19.1 Glossary of Key Terms

- **AES-256-GCM:** Authenticated symmetric encryption standard used in the browser via the Web Crypto API to encrypt each Vault record before it leaves memory.
- **Ciphertext Envelope:** The encrypted package (`ciphertext`, `salt`, `iv`, algorithm metadata) stored in SQLite without any plaintext secrets.
- **Desktop Screen Lock:** The local window lock password protecting access to the ExamOrbit desktop application and database relocation settings (`Ctrl+L` / idle timer).
- **EmailReminderLog:** Daily deduplication ledger ensuring a given exam and reminder type is emailed at most once per day.
- **Formula-Injection Neutralization:** Input validation and CSV cell sanitization preventing Excel/Sheets from executing values beginning with `=`, `+`, `-`, or `@`.
- **OTR ID (One-Time Registration):** Unique candidate registration identifiers issued by recruitment boards (`SSC OTR ID`, `RRB Registration ID`, `UPSC OTR ID`) stored in your Applicant Profile Copy Sheet.
- **PBKDF2-HMAC-SHA-256:** Password-based key derivation function configured at `310,000` iterations to derive encryption keys from your Vault Master Password.
- **ScheduledEmailQueue:** Pre-computed 30-day schedule of upcoming recall notifications.
- **UUID Primary Key:** Universally Unique Identifier assigned to each examination and vault record so identifiers never collide during backup restores.
- **Vault Master Password:** The independent secret passphrase used solely to unlock and decrypt the Credentials Vault in memory — never transmitted to Django or stored on disk.

---

### 19.2 Security Notice

> **Important Security Notice:**  
> ExamOrbit is a personal examination tracking application, **not** an independently audited or certified enterprise password manager. Keep regular offline backups of both your **database folder / Exams JSON** and your **Encrypted Vault JSON**, and store your **Vault Master Password** and **Desktop Screen Lock Password** safely — losing your Vault Master Password makes encrypted Vault credentials permanently unrecoverable.

---

### 19.3 License

ExamOrbit is released under the **MIT License** — Copyright © 2026 Dooars Technology. See [LICENSE](LICENSE) for the full license text.

