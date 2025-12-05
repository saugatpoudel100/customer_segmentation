# 🛍️ Customer Segmentation Using K-Means (Beginner-Friendly ML Project)

This project teaches beginners how companies like Amazon, Walmart, Netflix, and telecom businesses group customers using **Machine Learning**.

We use **K-Means Clustering** to segment customers based on:

* **Age**
* **Annual Income (k$)**
* **Spending Score (1–100)**

These clusters help businesses target customers more effectively with marketing, offers, and product recommendations.

---

# 📁 Project Structure

```
CustomerSegmentation/
│
├── dataset.py            # Generates synthetic customer dataset
├── main.py               # Performs K-Means clustering and visualization
├── customers.csv         # Auto-generated dataset
├── requirements.txt      # Required Python libraries
└── README.md             # Documentation
```

---

# 📌 What Is Customer Segmentation?

Customer segmentation means **grouping customers into meaningful categories** based on their behavior.

### Example Segments:

* High-value customers
* Discount shoppers
* Inactive customers
* Impulse buyers
* Young high-spending customers

### Why Businesses Use Segmentation:

* Improve marketing and advertising
* Increase sales conversions
* Understand customer behavior
* Personalize offers and recommendations

---

# 📊 Features Used

We use 3 simple but powerful customer behavior features.

### **1️⃣ Age**

* Shows the life stage of the customer
* Different age groups prefer different products

### **2️⃣ Annual Income (k$)**

* Represents spending ability
* Helps identify premium vs budget customers

### **3️⃣ Spending Score (1–100)**

* Shows how much a customer spends relative to others
* High score → frequent/high spender

---

# 🧠 Why Use K-Means?

**K-Means** is one of the most popular and beginner-friendly clustering algorithms.

It works by:

1. Taking input data
2. Creating *k* groups
3. Placing similar customers into the same group

Perfect for beginners because:

* Easy to implement
* Easy to visualize
* Fast and widely used in real businesses

---

# 📦 Requirements

Install dependencies using:

```bash
pip install -r requirements.txt
```

### requirements.txt

```
pandas
numpy
scikit-learn
matplotlib
seaborn
```

---

# 🧪 Step 1: Generate Dataset

Run the dataset generator:

```bash
python dataset.py
```

This will create:

```
customers.csv
```

Dataset includes:

* CustomerID
* Age
* Annual Income (k$)
* Spending Score (1–100)

---

# 🚀 Step 2: Run K-Means Clustering

Run the main clustering script:

```bash
python main.py
```

This script:
✔ Loads the dataset
✔ Scales the data
✔ Uses the Elbow Method to find the best number of clusters
✔ Fits the K-Means model
✔ Visualizes the clusters

---

# 📈 Visual Outputs

The program generates two important graphs.

### **1️⃣ Elbow Curve**

Shows the best number of clusters (K). Businesses use this to decide how many customer segments to create.

### **2️⃣ Cluster Scatter Plot**

A visual representation of customer groups.

Example clusters:

* 🟢 High Income + High Spending (VIP Customers)
* 🔵 Low Income + Low Spending (Inactive)
* 🟣 High Spending + Medium Income (Potential Customers)
* 🟡 Deals/Discount Lovers

---

# 🛒 Real-Life Business Use Cases

### **1. E-commerce (Amazon, Flipkart, Daraz)**

* Personalized product recommendations
* Targeted email campaigns
* VIP membership suggestions

### **2. Banking / Credit Cards**

* Grouping users based on credit usage
* Identifying high-risk/low-risk customer types

### **3. Marketing Agencies**

* Customer behavior analysis
* Budget allocation optimization

### **4. Telecom Companies**

* Segmenting users based on data usage and recharge patterns

---

# 🧠 What You Learn

* How clustering algorithms work
* Why scaling is important
* How to use K-Means
* How to visualize clusters
* How businesses use customer data

---

# 🔮 Next Steps / Improvements

You can expand the project by adding:

* Gender
* Profession
* Online activity
* Purchase frequency
* Product categories
* RFM features (Recency, Frequency, Monetary)

---

# 🎯 Conclusion

This project is perfect for beginners learning **Machine Learning + Data Science**. You understand not only the code but the **real-world business applications** behind customer segmentation.

---

If you want, I can also create:

* ✅ A Streamlit dashboard
* ✅ A Jupyter Notebook version
* ✅ A FastAPI or Flask API
* ✅ A full portfolio version of this project

Just tell me!

---
## 👨‍💻 Author

Created by Saugat Paudel