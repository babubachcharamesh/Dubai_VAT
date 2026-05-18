# 💎 Dubai VAT Explorer 2026

An interactive, premium-grade financial intelligence application built with **Streamlit**, designed to explore, calculate, and analyze the **Value Added Tax (VAT)** system in Dubai and the wider United Arab Emirates (UAE).

This application is fully updated to reflect the latest **Federal Decree-Law No. 16 of 2025** amendments (effective January 1, 2026), including the landmark removal of RCM self-invoicing and the new 5-year refund limitation rules.

---

## 🚀 Key Features

* **📜 History & Evolution:** Explore Dubai's pre-VAT era, coordinates with the GCC framework, and a beautiful key milestones timeline.
* **⚖️ Legal Framework:** Deep dive into the legislative architecture under **Federal Decree-Law No. 8 of 2017** and the **2025/2026 amendments**, with explanations of the e-invoicing roadmap.
* **📊 VAT Categories:** Explore interactive mappings of standard-rated (5%), zero-rated (0%), exempt, and out-of-scope transactions.
* **🧮 Calculator & Business Tools:** 
  * Calculate net/gross amounts and VAT with instant breakdown.
  * Input tax recoverability calculator.
  * Voluntary disclosure penalty assessor.
* **✈️ Tourist Refund Guide:** Complete step-by-step interactive instructions and a tourist refund calculator showing exactly how much tourists can reclaim from their shopping.
* **📋 Compliance & Penalties:** Explore the comprehensive list of FTA penalties, severity status styles, and a complete compliance checklist.
* **🔮 Future Outlook:** Analyze international rate comparisons, emerging AI auditing, and blockchain invoice verification pilots.

---

## 🛠️ Technology Stack

* **Frontend Framework:** Streamlit (v1.40.0+)
* **Styling Engine:** Custom Vanilla CSS & HSL CSS tokens integrated directly into Streamlit for a premium glassmorphic dark/light dashboard interface.
* **Data Processing:** Pandas (v2.1.0+ for high-performance Styler styling) & NumPy
* **Interactive Visualization:** Plotly (v5.15.0+) for smooth responsive chart animations and vector graphics.

---

## 💻 Running the App Locally

To run the application on your computer:

### 1. Prerequisites
Make sure you have **Python 3.12+** installed on your system.

### 2. Install Dependencies
You can use `pip` to install all necessary packages:
```bash
pip install -r requirements.txt
```

*(Alternatively, if you are using `uv`):*
```bash
uv pip install -r requirements.txt
```

### 3. Run the Streamlit App
Launch the server:
```bash
streamlit run main.py
```
The app will automatically launch in your default web browser at `http://localhost:8501`.

---

## ☁️ Deploying to Streamlit Community Cloud

This app is fully optimized and pre-configured for a seamless deployment to **Streamlit Community Cloud** (`streamlit.app`):

1. **Push code to GitHub:** Initialize a git repository and push all files (including `main.py`, `requirements.txt`, and `pyproject.toml`) to a public GitHub repository.
2. **Sign in to Streamlit:** Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
3. **Deploy App:**
   * Click the **"New app"** button.
   * Select your repository, the main branch, and type `main.py` in the **"Main file path"** field.
   * Click **"Deploy!"**
4. **All Set:** Streamlit will automatically read `requirements.txt`, install dependencies, and host your app live on a custom `.streamlit.app` subdomain!

---

## ⚖️ Disclaimer
*This application is created for educational and exploratory purposes only. While it reflects the latest executive regulations and decrees, businesses should consult certified tax advisors or the Federal Tax Authority (FTA) for official audit preparation.*
