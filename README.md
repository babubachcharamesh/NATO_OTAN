# 🌍 NATO Geopolitical Intelligence Dashboard

A professional-grade, interactive intelligence dashboard providing a complete historical, military, and strategic analysis of the North Atlantic Treaty Organization (NATO) from 1949 to the present.

![NATO Dashboard](https://www.nato.int/nato_static_fl2014/assets/pictures/images_mf_thumbnails/2014/01/logo-nato.jpg)

## 🚀 Overview

The **NATO Geopolitical Intelligence Dashboard** is designed for strategic analysts, historians, and defense professionals. It leverages modern web technologies to visualize complex geopolitical data, military capabilities, and alliance dynamics in a "Premium Intelligence" Command Center aesthetic.

### Key Features

- **Strategic Overview**: A high-level briefing including a SWOT analysis and alliance-wide metrics.
- **Interactive Deployment Map**: A dynamic, global view of all 32 NATO member states with strategic importance and participation metrics.
- **Expansion History**: A data-driven timeline visualizing the cumulative growth of the alliance.
- **Cold War Doctrine**: A focused chronological review of historical milestones and strategic shifts.
- **Military Capability Comparison**: Interactive data visualizations comparing NATO, Russia, and China across multiple domains.
- **Defense Spending Analysis**: Detailed breakdown of budgetary contributions relative to the NATO 2% GDP guideline.
- **Intelligence Search**: An indexed historical database for quick event retrieval.

## 🛠️ Technology Stack

- **Framework**: [Streamlit](https://streamlit.io/) (Python-based Web Framework)
- **Data Visualization**: [Plotly Express](https://plotly.com/python/), [Pydeck](https://deckgl.readthedocs.io/)
- **Styling**: Custom CSS with Glassmorphism 2.0 and Mesh Gradients
- **Data Source**: External JSON/CSV datasets enriched with strategic intel metrics

## 📂 Project Structure

```text
NATO_OTAN/
├── app.py                # Main Entry Point & Router
├── requirements.txt      # Deployment Dependencies
├── src/
│   ├── utils.py          # Shared Utility Functions & Styles
│   └── pages/            # Modular Page Components
│       ├── overview.py
│       ├── map.py
│       └── ... (other pages)
├── data/
│   ├── nato_members.json # Strategic Member Dataset
│   └── spending.csv      # Defense Metrics
└── artifacts/            # Development Documentation
```

## 🌐 Deployment Instructions

### Streamlit Cloud (Recommended)

1.  Push the repository to **GitHub**.
2.  Login to [Streamlit Cloud](https://share.streamlit.io/).
3.  Click "New App" and select your repository.
4.  Set the main file path to `app.py`.
5.  Click **Deploy**.

### Local Installation

1.  Clone the repository:
    ```bash
    git clone <your-repository-url>
    cd NATO_OTAN
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the application:
    ```bash
    streamlit run app.py
    ```

---
*Disclaimer: This dashboard is for educational and strategic analysis purposes only. Data is sourced from public institutional records as of 2024.*
