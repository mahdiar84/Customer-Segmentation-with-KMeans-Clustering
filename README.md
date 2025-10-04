# 🛍️ Customer Segmentation with KMeans Clustering  

## 📌 Project Overview  
This project focuses on **Customer Segmentation** using the popular **Mall Customers Dataset**.  
The goal was to group customers into distinct segments based on their **Age, Annual Income, and Spending Score**.  

Clustering helps businesses understand their customers better and target them with tailored marketing strategies — for example:  
- High-income, high-spending customers  
- Low-income, budget-conscious customers  
- Young age groups with varying spending habits  

---

## 📂 Dataset  
**Mall_Customers.csv**  
- **CustomerID**: Unique ID of the customer (removed during preprocessing)  
- **Gender**: Male/Female  
- **Age**: Age of the customer  
- **Annual Income (k$)**: Customer’s yearly income  
- **Spending Score (1-100)**: Score assigned based on customer behavior and spending nature  

---

## ⚙️ Steps & Workflow  

1. **Data Cleaning**  
   - Dropped irrelevant `CustomerID`  
   - Checked for null values  

2. **Encoding & Scaling**  
   - Encoded categorical column **Gender**  
   - Scaled numerical features (**Age, Income, Spending Score**)  

3. **Exploratory Data Analysis (EDA)**  
   - Visualized income, age, and spending distributions  
   - Scatter plots for **Income vs Spending Score** and **Age vs Spending Score**  

4. **KMeans Clustering**  
   - Used the **Elbow Method** to determine the optimal number of clusters (k=5)  
   - Applied KMeans and assigned cluster labels to each customer  
   - Visualized clusters with scatter plots  

5. **Cluster Analysis**  
   - Interpreted segments based on cluster centers  
   - Example groups: *Young Big Spenders*, *High-Income Savers*, *Average Spenders*  

---

## 📊 Visualizations  

- Distribution of **Income, Spending Score, Age**  
- **Elbow Curve** for optimal k  
- **Customer Segments Scatter Plot** (Income vs Spending Score)  
- Cluster centers analysis  

---

## 🚀 Tech Stack  
- **Python**  
- **Libraries**: Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn  

---

## 📌 Results  
- Successfully segmented customers into **5 meaningful groups**  
- Clear insights into customer behaviors for targeted marketing strategies  

---

## 🔮 Next Steps  
- Extend clustering using **Hierarchical Clustering** or **DBSCAN**  
- Use **Silhouette Score** for deeper validation of cluster quality  
- Build dashboards (e.g., PowerBI, Tableau, or Streamlit) for real-time insights  

---

## ✨ Inspiration  
*"Coming together is a beginning. Keeping together is progress. Working together is success."*  
– Henry Ford 

---

## Author
Mahdiar
