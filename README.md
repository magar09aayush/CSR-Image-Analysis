# CSR Image Analysis — Visual Feature Study
**Author:** Aayush Thapa Magar | Group 22

![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange) ![License](https://img.shields.io/badge/License-Academic-green)

---

## Overview

This project analyses the **visual features** of Corporate Social Responsibility (CSR)
annual reports to understand how companies have changed their visual communication
over the years. Using a dataset of **1,331 CSR report pages**, we extract and
statistically analyse three key visual features: image density, colour diversity,
and colour saturation.

---

## Research Questions

| # | Question |
|---|----------|
| RQ1 | What is the distribution of visual features across CSR reports? |
| RQ2 | How have these visual features changed over time (2000–2016)? |

---

## Key Findings

| Feature | Direction | r value | p value | Significant? |
|---------|-----------|---------|---------|--------------|
| Colour Diversity | Increasing | 0.641 | 0.007 | Yes (**) |
| Colour Saturation | Increasing | 0.429 | 0.097 | Marginal |
| Image Density | Decreasing | -0.259 | 0.333 | No |

**Main finding:** Colour diversity in CSR reports is **significantly increasing**
over time (r = 0.641, p = 0.007), with an average increase of +0.085 units/year.
This suggests companies are investing in more visually rich and engaging
sustainability communication.

---

## Project Structure

```
CSR_Image_Analysis/
├── data/
│   ├── DAV_assignment.rds       # Raw R dataset
│   ├── metadata.csv             # Report metadata (year, sector, file IDs)
│   └── pdf_converted_readme.txt # Instructions for PDF folder
│
├── outputs/
│   ├── figures/
│   │   ├── fig1_distribution.png         # RQ1: Feature distributions
│   │   ├── fig2_visual_trends.png        # RQ2: All features over time
│   │   ├── fig3_colour_diversity_trend.png  # Main finding chart
│   │   └── fig4_correlation_matrix.png   # Feature correlations
│   ├── features.csv             # Extracted visual features per report
│   ├── descriptive_stats.csv    # Summary statistics
│   ├── yearly_stats.csv         # Yearly averages
│   └── regression_results.csv  # Regression output
│
├── 00_convert_metadata.py   # Step 1: Convert .rds to CSV
├── 01_explore_data.py       # Step 2: Explore and validate data
├── 02_extract_images.py     # Step 3: Extract visual features from PDFs
├── 03_analysis.ipynb        # Step 4: Statistical analysis & visualisation
├── requirements.txt         # Python dependencies
└── README.md
```

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/CSR-Image-Analysis.git
cd CSR-Image-Analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add PDF files
Place your CSR report PDFs inside `data/pdf_converted/` folder
(see `data/pdf_converted_readme.txt` for instructions).

### 4. Run scripts in order
```bash
python 00_convert_metadata.py   # Convert RDS → CSV
python 01_explore_data.py       # Validate data
python 02_extract_images.py     # Extract features
jupyter notebook 03_analysis.ipynb  # Run analysis
```

---

## Technologies Used

- **Python 3.8+** — core language
- **pandas & numpy** — data manipulation
- **PyMuPDF (fitz)** — PDF page rendering
- **OpenCV (cv2)** — image processing
- **scikit-image** — Shannon entropy calculation
- **matplotlib & seaborn** — data visualisation
- **scipy** — statistical testing
- **pyreadr** — reading R data files (.rds)
- **Jupyter Notebook** — interactive analysis

---

## Output Figures

| Figure | Description |
|--------|-------------|
| ![fig1](outputs/figures/fig1_distribution.png) | Distribution of all visual features |
| ![fig2](outputs/figures/fig2_visual_trends.png) | Feature trends over time (2000–2016) |
| ![fig3](outputs/figures/fig3_colour_diversity_trend.png) | Colour diversity — main finding |
| ![fig4](outputs/figures/fig4_correlation_matrix.png) | Correlation matrix between features |

---

## Course
Data Analysis and Visualisation — Group 22
Academic project — not for commercial use.