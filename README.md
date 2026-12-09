# 📊 Telecom Customer Churn Analysis & Retention Strategy

## 📌 Project Overview
In the telecommunications industry, acquiring new customers is far more expensive than retaining existing ones. This project analyzes customer behavior, subscription patterns, and billing data from a telecom provider (`7,043` customers) to identify the primary drivers of customer churn, segment customers by risk, validate findings statistically, and build predictive machine learning models to support targeted retention campaigns.

---

## 🎯 Project Objectives
* **Data Cleaning & Feature Engineering:** Handle missing values, convert data types, and engineer tenure bands, pricing tiers, and service count metrics.
* **Exploratory Data Analysis (EDA):** Uncover behavioral trends across contracts, payment methods, internet services, and customer demographics.
* **Statistical Hypothesis Testing:** Validate key churn drivers using Chi-Square and Independent Two-Sample T-Tests.
* **Customer Segmentation:** Group customers into actionable personas using **K-Means Clustering** and rule-based risk tiers.
* **Predictive Modeling:** Build and evaluate classification models (**Logistic Regression, Random Forest, Gradient Boosting, XGBoost**) to flag high-risk customers.
* **BI Integration:** Export scored predictions and feature importance metrics for interactive dashboarding in **Power BI**.

---

## 🔍 Key Insights & Findings

### 1. Overall Churn & Revenue Impact
* **26.5%** of customers churned (`1,869` out of `7,043`), representing **30.5% of total monthly revenue** (`$139,131` out of `$456,117`).
* Churned customers have a higher average monthly bill (**\$74.44** vs. **\$61.27**) and a much shorter median tenure (**10 months** vs. **38 months**).

### 2. Top Churn Drivers
* **Contract Type:** Month-to-month customers churn at **42.7%**, compared to **11.3%** (1-year) and **2.8%** (2-year). **88.6%** of all churned customers were on month-to-month contracts.
* **Tenure (The First-Year Danger Zone):** Customers in their first 12 months have a **47.4%** churn rate. While they make up 31.0% of the customer base, they account for **55.5% of all churn**.
* **Internet Service:** Fiber optic users churn at **41.9%** (vs. **19.0%** for DSL). Combining contract and internet type reveals that **Month-to-Month + Fiber Optic + First Year** is the highest-risk intersection at **70.2% churn**.
* **Payment Method:** Electronic check users churn at **45.3%**, compared to **15.2%–19.1%** for other methods. Even when isolating month-to-month contracts, electronic check churn remains **53.7%** vs. ~32–34% for automatic payments.
* **Add-On Services:** Protection and support services strongly correlate with retention—customers without **Online Security** or **Tech Support** churn at **~42%**, compared to **~15%** for those who have them. Entertainment add-ons (Streaming TV/Movies) show almost no impact (~3% difference).

---

## 🧪 Statistical Validation
Three hypothesis tests were conducted at a α = 0.05 significance level:
1. **Contract Type vs. Churn (Chi-Square Test):** χ² = 1184.60, p = 5.86 × 10⁻²⁵⁸ → Significant association.
2. **Monthly Charges (Two-Sample T-Test):** t = 18.41, p = 8.59 × 10⁻⁷³ → Churned customers pay significantly higher monthly charges.
3. **Tenure (Two-Sample T-Test):** t = -34.82, p = 1.20 × 10⁻²³² → Churned customers have significantly shorter tenure.

---

## 🧩 Customer Segmentation (K-Means Clustering)
Using the Elbow Method and Silhouette Score (`0.277` at K=3), customers were segmented into three distinct profiles:

| Cluster | Profile Name | Customers | Avg. Tenure | Avg. Monthly Bill | Avg. Services | Churn Rate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Cluster 0** | **Established & Loyal** | 2,386 | 56.1 mos | \$88.28 | 4.66 | **14.63%** |
| **Cluster 1** | **High-Risk / Early-Stage** | 2,935 | 14.1 mos | \$70.35 | 1.93 | **46.98%** |
| **Cluster 2** | **Low-Cost / Basic Users** | 1,722 | 30.7 mos | \$22.65 | 0.32 | **8.19%** |

---

## 🤖 Machine Learning Model Comparison
Data was split 80/20 (stratified) and preprocessed via `ColumnTransformer` (`StandardScaler` + `OneHotEncoder`). Models were evaluated on their ability to detect churners:

| Model | Accuracy | Precision (Churn) | Recall (Churn) | F1-Score (Churn) | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression (Balanced)** | 73.95% | 51% | **80%** | **0.62** | 0.8406 |
| **Logistic Regression (Tuned)** | 79.77% | 64% | 54% | 0.59 | 0.8412 |
| **Random Forest (Balanced)** | 78.64% | 63% | 48% | 0.54 | 0.8182 |
| **Gradient Boosting** | **80.06%** | **66%** | 51% | 0.58 | 0.8451 |
| **XGBoost** | 79.91% | **66%** | 51% | 0.57 | **0.8452** |

*Note: **Logistic Regression (Balanced)** is recommended for proactive retention campaigns because its **80% recall** captures 4 out of 5 at-risk customers, minimizing missed revenue losses.*

---

## 💡 Business Recommendations
1. **Target the First-Year Onboarding Window:** Introduce 3-, 6-, and 9-month check-ins and loyalty perks for new month-to-month subscribers.
2. **Incentivize Annual Contracts:** Offer discounted rates or free upgrades to migrate month-to-month fiber optic users to 1- or 2-year plans.
3. **Promote Auto-Pay Migration:** Offer small monthly bill credits to transition electronic check users to automatic bank transfers or credit cards.
4. **Bundle Tech Support & Security:** Include free trial periods of Tech Support and Online Security with Fiber Optic packages to increase product stickiness.
5. **Proactive Senior Support:** Provide dedicated onboarding and simplified technical support channels for senior citizens (`50.6%` churn without tech support vs. `19.6%` with support).

---

## 🛠️ Tech Stack & Project Structure
* **Languages & Libraries:** Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Scikit-Learn, XGBoost
* **BI & Reporting:** Power BI

```text
├── WA_Fn-UseC_-Telco-Customer-Churn.csv   # Raw dataset
├── Telco_Customer_Churn_Cleaned.csv       # Cleaned & feature-engineered dataset
├── Telecom_data_Analysis.ipynb            # Main Jupyter Notebook (EDA, Stats, Clustering, ML)
├── prepare_powerbi_data.py                # Script to export scored data & metrics for Power BI
├── telco_customer_dashboard.pbix          # Power BI interactive dashboard
└── README.md                              # Project documentation
```

---

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd telecom-customer-churn-analysis
   ```
2. Install the required dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn scipy scikit-learn xgboost
   ```
3. Open `Telecom_data_Analysis.ipynb` in Jupyter Notebook or VS Code and run all cells.
