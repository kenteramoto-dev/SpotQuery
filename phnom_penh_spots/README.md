# 📍 SpotQuery — Phnom Penh Spot Finder

**SpotQuery is an interactive multi-page web application designed to help users search, filter, and discover local venues and hangouts across Phnom Penh. Built with Python, Streamlit, and Pandas, it parses location datasets to deliver real-time search and multi-criteria filtering.

---

## Features

- **Real-Time Search:** Instantly query spots by name.
- **Multi-Criteria Filtering:** Narrow down places concurrently by category, district, price range, and status.
- **Top-Rated Leaderboard:** Dynamic top-N ranking slider for high-rated locations.
- **Multi-Page UI:** Clean sidebar navigation with custom CSS styling and state management.

---

## Tech Stack

- **Language:** Python 3.x
- **Frontend:** Streamlit, Custom CSS
- **Data Handling:** Pandas
- **Version Control:** Git, GitHub

---

## Project Structure

```text
phnom_penh_spots/
├── app.py              # Main entry point & custom sidebar navigation
├── SpotQuery.py        # Backend data parsing & filtering module
├── spots.csv           # Phnom Penh location dataset
└── pages/
    ├── home.py         # Search interface
    ├── filter.py       # Multi-variable filter page
    └── top_rated.py    # Top-rated spots view
```

---

## Setup & Execution

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/kenteramoto4-web/phnom_penh_spots.git](https://github.com/kenteramoto4-web/phnom_penh_spots.git)
   cd phnom_penh_spots
   ```

2. **Install Required Libraries:**
   ```bash
   pip install streamlit pandas
   ```

3. **Launch the Streamlit App:**
   ```bash
   streamlit run app.py
   ```
