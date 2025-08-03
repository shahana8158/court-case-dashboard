 # 🏛️ Court Case Dashboard – Internship Task 1

This Django web application provides a dashboard to manage court case records. It supports viewing, adding, editing, deleting, and searching case data. Pagination, dummy scraping, optional fields for PDF link and next hearing date, and a ScrapLog model are also included.

---
> ⚠️ **Note**: This project uses **dummy data**. Real scraping is not implemented due to legal and technical constraints (explained below).

## 📦 Dummy Data Usage – Why?

This project uses **dummy court case data** instead of real-time scraping for the following reasons:

- 🧩 **Government websites** often use **CAPTCHAs**, session-based view states, or JavaScript rendering that block scraping.
- ⚖️ **Legal/Ethical reasons** – scraping court data may not be permitted without proper approval.
- 🧪 **Safe local testing** – dummy data ensures the dashboard works without dependency on external sites or internet.
- 🔁 `scrape_court_data()` simulates this by adding hardcoded sample cases.

You can replace this with real scraping later if you manage captchas and get legal clearance.

---

## ✅ Features

- 📌 Add/Edit/Delete court case entries
- 🔍 Search by case number
- 📅 Pagination support
- 🧪 Dummy data generation (simulate scraping)
- 📂 Fields:
  - Case Number, Type, Year
  - Petitioner & Respondent
  - Filing Date, Status
  - Next Hearing Date 
  - PDF Link 
- 📄 Open PDF link in new tab
- 🧾 ScrapLog model (admin logging)
- 🛠️ Admin panel support
- 🎨 Frontend using HTML + Bootstrap CSS

---

## ⚙️ Technologies Used

- **Backend**: Python, Django
- **Frontend**: HTML, CSS (Bootstrap 5)
- **Database**: SQLite
- **Dev Tools**: VS Code, Git

---

## 🚀 Getting Started

## 🏗️ How to Run Locally

1. **Clone the project**
   ```bash
   git clone https://github.com/your-username/court-case-dashboard.git
   cd court-case-dashboard

