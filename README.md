# 🚗 Car Price Prediction App

Predict the resale value of your car in seconds using Machine Learning and an interactive Streamlit interface.

This project uses an **XGBoost Regressor** trained on historical car sales data to estimate the selling price of a used car based on several important features such as fuel type, ownership history, kilometers driven, and vehicle age.

---

## ✨ Features

* 📈 Machine Learning powered price prediction
* 🚘 Supports multiple fuel types
* ⚙️ Handles manual and automatic transmissions
* 👤 Takes ownership history into account
* 📅 Calculates vehicle age automatically
* 🌐 Interactive web interface built with Streamlit
* ⚡ Instant predictions with a single click

---

## 🧠 Model Features

The model uses the following inputs:

| Feature       | Description                          |
| ------------- | ------------------------------------ |
| Present Price | Current ex-showroom price of the car |
| Kms Driven    | Total kilometers driven              |
| Fuel Type     | Petrol, Diesel or CNG                |
| Seller Type   | Dealer or Individual                 |
| Transmission  | Manual or Automatic                  |
| Owner         | Number of previous owners            |
| Age           | Age of the vehicle in years          |

---

## 🛠️ Technologies Used

* Python
* Streamlit
* NumPy
* Pandas
* Scikit-Learn
* XGBoost
* Joblib

---

## 📂 Project Structure

```text
├── car_pred.py
├── model.pkl
├── requirements.txt
├── Car_Details.csv
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-folder>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run car_pred.py
```

---

## 🎯 Example Prediction

### Input

* Present Price: ₹5.50 Lakhs
* Kms Driven: 45,000
* Fuel Type: Petrol
* Seller Type: Dealer
* Transmission: Manual
* Owner: 0
* Vehicle Age: 6 Years

### Output

```text
Estimated Selling Price: ₹4.82 Lakhs
```

---

## 📸 Application Preview

Add screenshots of your application here.

```text
assets/homepage.png
assets/prediction_result.png
```

---

## 🔮 Future Improvements

* Add support for more vehicle brands
* Display prediction confidence intervals
* Deploy the application online
* Add visual analytics and insights
* Support batch predictions using CSV uploads

---

## 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, consider giving the repository a star.

Every ⭐ adds a little extra horsepower to the project.
