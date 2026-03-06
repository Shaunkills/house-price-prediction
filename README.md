 House Price Prediction Web Application

 Project Overview

This project performs Exploratory Data Analysis (EDA) and builds multiple Machine Learning models to predict house prices based on property features.

Different  models were trained and compared, and the best-performing model (Linear Regression) was deployed as an interactive Streamlit web application where users can input house details and get a predicted house price.


 Dataset

The project uses a Housing dataset containing information about different house features such as:

- Area
- Number of bedrooms
- Bathrooms
- Stories
- Parking
- Main road access
- Guest room
- Basement
- Air conditioning
- Preferred area
- Furnishing status

These features are used to predict the house price.


 Exploratory Data Analysis (EDA)

The following EDA tasks were performed:

- Handling missing values
- Data cleaning and preprocessing
- Feature engineering
- Distribution analysis
- Outlier detection
- Correlation analysis

Visualizations Used

- Histograms
- Boxplots
- Correlation heatmap

Libraries used:

- Pandas
- NumPy
- Matplotlib
- Seaborn


 Machine Learning Model Development

Three regression models were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

The dataset was split into training and testing sets to evaluate model performance.


 Model Evaluation Metrics

The models were evaluated using the following regression metrics:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

Model Comparison Results

Model| R² Score
Linear Regression| 0.64
Random Forest| 0.61
Decision Tree| 0.47

Final Model Selection

Linear Regression achieved the highest R² score and the lowest error values, making it the best-performing model for this dataset. Therefore, Linear Regression was selected as the final model for deployment.


 Streamlit Web Application

The trained Linear Regression model was deployed using Streamlit, allowing users to interact with the model through a simple web interface.

Users can enter house features such as:

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Main road access
- Guest room
- Basement
- Air conditioning
- Preferred area

The application then predicts the estimated house price.



 Tech Stack

Programming Language:

- Python

Libraries & Frameworks:

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pickle



 Project Structure

HousePricePrediction
│
├── Housing.csv
├── EDA.ipynb
├── Linear Regression.pkl
├── app.py
├── requirements.txt
└── README.md


 Installation & Setup

1 Clone the repository

git clone https://github.com/yourusername/house-price-prediction.git
cd house-price-prediction



2️ Create virtual environment

python -m venv .venv

Activate environment:

Windows

.\.venv\Scripts\activate

Mac/Linux

source .venv/bin/activate



3️ Install dependencies

pip install -r requirements.txt



4️ Run the Streamlit application

python -m streamlit run app.py

The application will start at:

http://localhost:8501


Future Improvements

- Hyperparameter tuning
- Cross-validation
- Feature importance visualization
- Model explainability using SHAP
- Cloud deployment


Author

Shantanu Thorat
B.E. Artificial Intelligence & Machine Learning
Savitribai Phule Pune University