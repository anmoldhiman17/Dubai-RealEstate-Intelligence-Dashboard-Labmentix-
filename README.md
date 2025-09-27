# 🏙️ Dubai Real Estate Intelligence Dashboard  
**LabMentix Internship – Week 2 Project**  

---

## 📖 Project Overview  
This project takes a raw Dubai housing dataset (~50K listings) and transforms it into actionable business insights using a complete data pipeline:  

**Python (Data Cleaning & Enrichment) → Power BI Dashboard → Insights PPT (PDF) → Video Walkthrough**  

The project has been built to provide value for:  
- 🏦 Investors  
- 🏠 Real Estate Agents  
- 🏛️ Policymakers  

---

## 🐍 Python Data Cleaning 
The cleaning and enrichment of the raw file `housing_price_dataset.csv` was done using a **Python script written by Anmol Dhiman**.  

Key steps implemented in the script:  
- ✂️ Removed duplicates & invalid rows  
- 🔄 Converted datatypes properly (numeric/text)  
- 🔧 Handled missing values (Median for bedrooms/bathrooms, ‘Unknown’ for categories)  
- ➕ Added calculated fields:  
  - `price_per_sqft = price / size`  
  - `property_age = 2025 – year_built`  
  - `listing_category = Budget / Mid-Range / High-End`  

✅ Output → A clean dataset `dubai_housing_enriched.csv` is auto-saved into the **`my_result/` folder**  

---

## 📊 Power BI Dashboard  
The enriched dataset was then used to build the **Dubai Real Estate Intelligence Dashboard** in Power BI.  

### KPI Cards  
- 📌 Total Listings  
- 📌 Average Price  
- 📌 Average Size (sqft)  
- 📌 Average Price per Sqft  
- 📌 Highest Price  

### Visuals Used  
- 🥧 Donut Chart → % Split by Listing Category  
- 📊 Bar Chart → Avg Price by Location (Urban / Suburb / Rural)  
- 📈 Line Chart → Price Trend by Year Built  
- 🧩 Treemap → Listings by Location & Bedrooms  
- 🏠 Column Chart → Listings by Bedrooms  
- 🗺️ Map Visual → Avg Price by Location (Geospatial View)  

### Interactivity  
- 🔍 Filters: Location, Bedrooms, Listing Category, Price Range  
- 🎯 Consistent colors (Urban = Blue, Suburb = Green, Rural = Orange)  
- 📌 Tooltips & drill-downs add depth to insights  

---

## 📝 Key Insights  
- 🏙️ **Urban** → Luxury hub with highest avg price per sqft  
- 🏠 **Suburb** → Maximum listings (2BHK & 3BHK mid-range homes)  
- 🌿 **Rural** → Budget homes, lowest price per sqft  
- 📈 Post‑2000 properties = higher priced & more volatile  

---

## 💡 Recommendations  
- **Investors:** Focus on Urban luxury (5BHK) for premium ROI 💰  
- **Agents:** Target Suburb 2–3 BHK inventories for quick turnover 🏡  
- **Policymakers:** Encourage Affordable Housing in Urban & manage Suburb oversupply ⚖️  

---

## 📑 Deliverables  
- `housing_price_dataset.csv` → Raw Dataset  
- `dubai_housing_cleaning.ipynb` → Jupyter Notebook for cleaning  
- `dubai_housing_cleaning.py` → Python script (developed by Anmol Dhiman)  
- `dubai_housing_enriched.csv` → Cleaned Dataset (auto-saved inside `my_result/`)  
- `LabMentix_Week2_Dubai_Housing_Dashboard.pbix` → Power BI Dashboard  
- `LabMentix_Week2_Insights.pptx` → Insights Presentation (PPT)  
- `LabMentix_Week2_Insights.pdf` → Insights Report (PDF)  
- `Dubai_Housing_Dashboard.mp4` → Walkthrough Video  

---

## 🙌 Acknowledgement  
- Python Script for data cleaning developed by **Anmol Dhiman** 🐍  
- Dashboarding & reporting prepared by **Yashvi Verma** 📊  

---

### ❤️ Made with dedication by *Anmol Dhiman*  
