# AI-Powered Cyber Threat Detection System
 
A machine learning-based network intrusion detection system that analyses network traffic, identifies potential cyber threats, classifies attack categories, and estimates their severity using trained machine learning models.
 
## 1. Project Overview
 
Traditional network security systems often rely on predefined rules and signatures to identify malicious activities. However, these approaches can struggle to identify unfamiliar traffic patterns or variations of existing attacks.
 
This project explores the use of machine learning for network intrusion detection.
 
Using the **CIC-IDS2017 dataset**, the system learns patterns associated with benign and malicious network traffic. A trained XGBoost classifier predicts the category of network traffic, while a separate severity calculation module estimates the potential impact of detected attacks.
 
The application is designed around a FastAPI backend and Streamlit frontend, allowing users to upload network traffic CSV files, analyse them, view prediction statistics, and download the results.
 
### Key Features
 
- Network traffic classification using machine learning.
- Detection of benign and malicious traffic.
- Classification into nine traffic categories.
- Prediction confidence calculation.
- Attack impact scoring.
- Severity classification.
- CSV-based prediction pipeline.
- REST API integration using FastAPI.
- Interactive dashboard using Streamlit.
- Prediction statistics and visualisations.
- Downloadable prediction results.
 
## 2. Technologies Used
 
| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Dataset manipulation and processing |
| NumPy | Numerical operations |
| Scikit-learn | Preprocessing, Logistic Regression and evaluation |
| XGBoost | Primary classification model |
| Joblib | Saving and loading trained models |
| Matplotlib | Data visualisation |
| Seaborn | Evaluation visualisations |
| FastAPI | Backend API |
| Streamlit | Frontend dashboard |
| Uvicorn | Running the FastAPI server |
| Git & GitHub | Version control |
 
## 3. Dataset
 
The project uses the **CIC-IDS2017 – MachineLearningCSV dataset**.
 
CIC-IDS2017 contains network traffic records representing both benign activities and various types of cyberattacks.
 
Each record contains numerical network traffic features such as:
 
- Packet lengths
- Flow duration
- Forward and backward packet statistics
- Flow byte rates
- Packet rates
- Inter-arrival time statistics
- TCP-related traffic statistics
 
The original dataset contains multiple CSV files, which are combined and processed before model training.
 
### Final Dataset
 
After preprocessing and grouping attack categories, the resulting dataset contains approximately:
 
- **Rows:** 2,520,798
- **Columns:** 78
 
### Attack Categories
 
The original attack labels are grouped into nine broader categories:
 
1. BENIGN
2. Bot
3. BruteForce
4. DDoS
5. DoS
6. Infiltration
7. OtherRare
8. PortScan
9. WebAttack
 
### Attack Grouping
 
Similar attacks are combined into broader categories to simplify classification.
 
| Original Attack | Grouped Category |
|---|---|
| DoS Hulk | DoS |
| DoS GoldenEye | DoS |
| DoS slowloris | DoS |
| DoS Slowhttptest | DoS |
| FTP-Patator | BruteForce |
| SSH-Patator | BruteForce |
| Web Attack Brute Force | WebAttack |
| Web Attack XSS | WebAttack |
| Web Attack Sql Injection | WebAttack |
| Heartbleed | OtherRare |
| DDoS | DDoS |
| PortScan | PortScan |
| Bot | Bot |
| Infiltration | Infiltration |
| BENIGN | BENIGN |
 
## 4. Project Architecture
 
The project is divided into separate modules to keep dataset processing, model training, prediction, and severity calculation independent.
 
### Machine Learning Pipeline
 
```text
             CIC-IDS2017 Dataset
                      |
                      v
              Data Preprocessing
                      |
                      v
              Dataset Cleaning
                      |
                      v
              Label Grouping
                      |
                      v
              Feature Preparation
                      |
                      v
               Label Encoding
                      |
                      v
               Train-Test Split
                      |
             +--------+--------+
             |                 |
             v                 v
      Logistic Regression    XGBoost
             |                 |
             v                 v
         Evaluation         Evaluation
             |                 |
             +--------+--------+
                      |
                      v
              Model Persistence
                      |
                      v
              Prediction Pipeline
                      |
                      v
             Severity Calculation
                      |
                      v
               Final Results
```
 
### Application Architecture
 
The intended application architecture separates the user interface from the prediction backend.
 
```text
                  USER
                    |
                    v
               STREAMLIT UI
                    |
                    v
                FASTAPI
                    |
                    v
             CSV VALIDATION
                    |
                    v
           PREDICTION PIPELINE
                    |
             +------+------+
             |             |
             v             v
          XGBoost       Confidence
           Model        Calculation
             |             |
             +------+------+
                    |
                    v
           SEVERITY CALCULATION
                    |
                    v
             PREDICTION RESULTS
                    |
                    v
              STREAMLIT UI
                    |
          +---------+---------+
          |         |         |
          v         v         v
        Charts    Results   CSV Export
```
 
## 5. Project Structure
 
The following represents the intended project organisation. All test files are kept in a single `tests/` directory.
 
```text
AI-Powered Cyber Threat Detection System/
│
├── data/
│   ├── MachineLearningCVE/
│   ├── cleaned_dataset.csv
│   └── grouped_dataset.csv
│
├── models/
│   ├── xgboost.pkl
│   ├── logistic_regression.pkl
│   ├── scaler.pkl
│   ├── label_encoder.pkl
│   └── feature_columns.pkl
│
├── notebooks/
│
├── results/
│   ├── evaluation reports
│   ├── confusion matrices
│   └── feature importance
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   ├── severity.py
│   └── predict.py
│
├── tests/
│   ├── test_grouped_labels.py
│   ├── test_labels.py
│   ├── test_logistic.py
│   ├── test_predict.py
│   ├── test_scaling.py
│   ├── test_severity.py
│   └── test_training.py
│
├── backend/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```
 
The `backend/` and `frontend/` directories represent the planned application organisation. Add them as implementation progresses.
 
## 6. Data Preprocessing
 
Raw network traffic data cannot always be used directly for machine learning. It needs to be cleaned and converted into a consistent format.
 
The preprocessing pipeline performs the following operations.
 
### 6.1 Loading Multiple CSV Files
 
Multiple CSV files are loaded using Pandas and combined into one dataset.
 
The `cp1252` encoding is used because some original dataset files contain characters that are not interpreted correctly using the default UTF-8 encoding.
 
### 6.2 Cleaning Column Names
 
Whitespace is removed from column names to prevent inconsistencies when accessing features.
 
### 6.3 Handling Infinite and Missing Values
 
Positive and negative infinity values are replaced with NaN.
 
Records containing missing values are removed to prevent invalid numerical inputs during model training.
 
### 6.4 Removing Duplicate Records
 
Duplicate rows are removed to reduce redundant observations.
 
### 6.5 Removing Destination Port
 
The `Destination Port` feature is removed from the dataset.
 
This ensures that the model does not rely on this feature during training and prediction.
 
### 6.6 Memory Optimisation
 
Float64 columns are converted to float32.
 
This reduces memory consumption while maintaining sufficient numerical precision for the model.
 
### 6.7 Grouping Attack Labels
 
Similar attack types are mapped into broader categories.
 
This reduces the number of classification targets and makes the output easier to interpret.
 
## 7. Machine Learning Models
 
Two classification algorithms were trained and evaluated.
 
### 7.1 Logistic Regression
 
Logistic Regression was implemented as a baseline classification model.
 
It uses:
 
- StandardScaler
- `class_weight='balanced'`
- `max_iter=200`
- `solver='lbfgs'`
 
Feature scaling is used because Logistic Regression is sensitive to differences in feature magnitudes.
 
Class weighting helps address the imbalance between benign and attack records.
 
### 7.2 XGBoost
 
XGBoost was selected as the primary classification model.
 
XGBoost is an ensemble learning algorithm based on gradient-boosted decision trees.
 
Instead of training one decision tree, it builds multiple trees sequentially, with later trees attempting to correct errors made by earlier ones.
 
The model configuration includes:
 
| Parameter | Value |
|---|---|
| objective | multi:softprob |
| n_estimators | 50 |
| max_depth | 6 |
| learning_rate | 0.1 |
| subsample | 0.8 |
| colsample_bytree | 0.8 |
| tree_method | hist |
| max_bin | 128 |
| n_jobs | 2 |
| random_state | 42 |
| eval_metric | mlogloss |
 
### Why XGBoost?
 
XGBoost was selected because:
 
- It captures non-linear relationships between network features.
- It handles complex feature interactions.
- It works well with numerical tabular datasets.
- It does not require standard feature scaling.
- It provides feature importance information.
 
Unlike Logistic Regression, XGBoost uses the original unscaled numerical features.
 
## 8. Model Training
 
The grouped dataset is loaded from:
 
```text
data/grouped_dataset.csv
```
 
The `Label` column is separated from the input features.
 
A LabelEncoder converts the categorical attack labels into numerical representations.
 
The dataset is divided using:
 
- Training set: 80%
- Testing set: 20%
- Random state: 42
- Stratification: Enabled
 
Stratification helps preserve class proportions in both training and testing datasets.
 
The trained models and supporting objects are saved using Joblib.
 
### Saved Model Files
 
| File | Purpose |
|---|---|
| xgboost.pkl | Trained XGBoost classifier |
| logistic_regression.pkl | Trained Logistic Regression model |
| scaler.pkl | StandardScaler used by Logistic Regression |
| label_encoder.pkl | Converts numerical predictions back into attack labels |
| feature_columns.pkl | Preserves the original feature order |
 
Saving these objects avoids retraining the models every time the application starts.
 
## 9. Model Evaluation
 
The models were evaluated using the held-out test set containing 504,160 records.
 
### Performance Comparison
 
| Metric | Logistic Regression | XGBoost |
|---|---:|---:|
| Accuracy | 83.84% | 99.82% |
| Macro Precision | 0.4451 | 0.7749 |
| Macro Recall | 0.9642 | 0.6911 |
| Macro F1 | 0.4914 | 0.7150 |
| Weighted F1 | 0.8923 | 0.9981 |
 
### Why XGBoost Was Selected
 
XGBoost achieved substantially higher overall accuracy and weighted F1-score.
 
It also produced much stronger class-wise F1-scores for several important attack categories.
 
However, overall performance does not tell the complete story.
 
### Important Class-Wise Limitations
 
| Attack | XGBoost Recall |
|---|---:|
| BENIGN | 1.00 |
| Bot | 0.34 |
| BruteForce | 0.97 |
| DDoS | 1.00 |
| DoS | 1.00 |
| Infiltration | 0.00 |
| OtherRare | 0.00 |
| PortScan | 1.00 |
| WebAttack | 0.91 |
 
Bot detection remains relatively weak.
 
Infiltration and OtherRare have extremely few test samples, making reliable evaluation difficult.
 
These results demonstrate why accuracy alone is insufficient for evaluating an imbalanced classification problem.
 
### Evaluation Visualisations
 
The project also generates:
 
- Confusion matrices.
- Classification reports.
- Feature importance plots.
 
These help analyse model behaviour beyond a single accuracy score.
 
## 10. Feature Importance
 
Feature importance was generated using the trained XGBoost model.
 
Some of the most influential features include:
 
- Bwd Packet Length Std
- Bwd Packet Length Min
- Subflow Fwd Bytes
- Average Packet Size
- Total Length of Fwd Packets
- Fwd Packet Length Max
- act_data_pkt_fwd
- Bwd Packet Length Max
- Packet Length Mean
- Avg Fwd Segment Size
 
Feature importance helps identify which network traffic characteristics contribute most to the model's predictions.
 
It is important to remember that feature importance indicates predictive contribution, not necessarily a causal relationship.
 
## 11. Prediction Pipeline
 
The prediction logic is implemented in:
 
```text
src/predict.py
```
 
The main function is:
 
```python
predict_dataframe(df)
```
 
It accepts a Pandas DataFrame and returns another DataFrame containing the original input records and their prediction results.
 
### Prediction Workflow
 
1. Validate the input DataFrame.
2. Remove unnecessary columns such as `Destination Port` and `Label`, if present.
3. Load the saved XGBoost model and LabelEncoder.
4. Retrieve the expected feature columns.
5. Check for missing and unexpected features.
6. Arrange the features in the original training order.
7. Convert feature values into numeric float32 format.
8. Reject missing and infinite values.
9. Generate predictions using XGBoost.
10. Generate class probabilities using `predict_proba()`.
11. Decode predictions into attack categories.
12. Calculate prediction confidence.
13. Calculate impact and severity scores.
14. Return the final results.
 
### Prediction Confidence
 
Confidence is calculated using the highest predicted class probability.
 
```python
confidences = np.max(probabilities, axis=1)
```
 
For example, if a record receives the following probabilities:
 
```text
BENIGN:       0.02
DDoS:         0.95
PortScan:     0.03
```
 
The predicted class is DDoS, with a model confidence score of 0.95.
 
This score represents the model's output confidence and should not automatically be interpreted as a calibrated probability of an actual attack.
 
## 12. Severity Calculation
 
The severity calculation is implemented separately in:
 
```text
src/severity.py
```
 
The purpose is to provide an additional interpretation of the predicted attack category.
 
### Impact Scores
 
Each attack category is assigned a project-defined impact score.
 
| Attack | Impact Score |
|---|---:|
| BENIGN | 0 |
| PortScan | 4 |
| BruteForce | 6 |
| Bot | 7 |
| DoS | 8 |
| WebAttack | 8 |
| DDoS | 9 |
| OtherRare | 9 |
| Infiltration | 10 |
 
These values are heuristic scores defined for this project, not universal cybersecurity standards.
 
### Severity Formula
 
The project uses:
 
**Severity Score = Impact Score × Model Confidence**
 
For example:
 
```text
Predicted Attack: DDoS
Impact Score: 9
Confidence: 0.95
 
Severity Score = 9 × 0.95
               = 8.55
```
 
### Severity Classification
 
| Severity Score | Severity |
|---|---|
| 0–3.99 | Low |
| 4–6.99 | Medium |
| 7–10 | High |
| BENIGN | No Threat |
 
The BENIGN category always receives a severity score of zero.
 
**Important limitation:** This formula is a simplified project-level heuristic. Model confidence and actual attack impact are different concepts. A low-confidence prediction does not necessarily mean an actual attack is harmless.
 
## 13. Installation and Setup
 
### Prerequisites
 
- Python 3.10 or compatible version supported by the dependencies.
- pip
- Git
- A code editor such as VS Code.
 
### Step 1: Clone the Repository
 
```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```
 
Navigate into the project:
 
```bash
cd "AI-Powered Cyber Threat Detection System"
```
 
### Step 2: Create a Virtual Environment
 
```bash
python -m venv venv
```
 
Activate it on Windows:
 
```bash
venv\Scripts\activate
```
 
### Step 3: Install Dependencies
 
```bash
pip install -r requirements.txt
```
 
### Step 4: Verify Project Files
 
Ensure the required trained model files are present inside:
 
```text
models/
```
 
The prediction pipeline requires:
 
- xgboost.pkl
- label_encoder.pkl
- feature_columns.pkl, or feature names available through the trained XGBoost model.
 
The original training dataset is not required to run inference if the saved model files are available.
 
## 14. Running the Project
 
### Prediction Pipeline
 
The prediction module can be imported into another Python script:
 
```python
import pandas as pd
from src.predict import predict_dataframe
 
df = pd.read_csv("input.csv")
 
results = predict_dataframe(df)
 
print(results.head())
```
 
### Running the FastAPI Backend
 
Once the backend implementation is available:
 
```bash
uvicorn backend.main:app --reload
```
 
The API documentation will be available at:
 
```text
http://127.0.0.1:8000/docs
```
 
### Running the Streamlit Frontend
 
Once the frontend implementation is available:
 
```bash
streamlit run frontend/app.py
```
 
The dashboard will open in your browser.
 
## 15. Testing
 
All test scripts are maintained in the `tests/` directory.
 
Testing covers different parts of the system, including:
 
- Dataset preprocessing.
- Attack label grouping.
- Model training.
- Logistic Regression scaling.
- Severity calculation.
- Prediction pipeline execution.
 
Run all tests from the project root:
 
```bash
python -m pytest tests/
```
 
Individual test files can also be run from the project root, for example:
 
```bash
python -m tests.test_predict
```
 
The application should additionally be tested with:
 
- Valid network traffic CSV files.
- Missing feature columns.
- Unexpected columns.
- Empty CSV files.
- Missing and infinite values.
- Different attack categories.
- Large input files.
 
## 16. Limitations
 
Although the project achieves strong overall evaluation results, several limitations must be acknowledged.
 
### Dataset Imbalance
 
The CIC-IDS2017 dataset contains significantly different numbers of samples across attack categories.
 
This affects the model's ability to learn less frequent attacks.
 
### Rare Attack Categories
 
Infiltration and OtherRare have very few samples in the test set.
 
The current XGBoost model does not successfully detect these categories in the reported evaluation.
 
### Bot Detection
 
Bot recall is approximately 34%, indicating that many Bot samples are missed.
 
### Dataset Generalisation
 
The evaluation uses a random stratified train-test split from the same dataset.
 
This does not establish that the model will perform equally well on traffic from completely different networks or environments.
 
### Confidence Calibration
 
The confidence values returned by `predict_proba()` have not been independently calibrated.
 
### Severity Heuristic
 
The severity formula is simplified and does not account for all real-world cybersecurity factors.
 
### Offline Dataset
 
The project currently analyses uploaded CSV traffic records. It does not directly monitor live network traffic.
 
Therefore, it should be considered a machine-learning-based network intrusion detection prototype rather than a production-ready security monitoring system.
 
## 17. Future Improvements
 
Potential improvements include:
 
- Better handling of rare attack categories.
- Experimenting with class balancing techniques.
- Hyperparameter optimisation.
- Probability calibration.
- Testing on independent network datasets.
- Real-time network traffic integration.
- Improved severity calculation using additional risk factors.
- Model monitoring and retraining.
- Authentication and access control for the API.
- More efficient processing of large CSV files.
 
## 18. What I Learned
 
Developing this project provided practical experience in several areas of computer science and machine learning.
 
### Machine Learning
 
- Working with large, imbalanced datasets.
- Data cleaning and feature preparation.
- Classification using Logistic Regression and XGBoost.
- Train-test splitting and LabelEncoding.
- Evaluating models using precision, recall, F1-score and confusion matrices.
- Understanding the limitations of accuracy as an evaluation metric.
- Analysing feature importance.
 
### Python Development
 
- Organising a project into reusable modules.
- Working with Pandas and NumPy.
- Handling exceptions and validating input.
- Saving and loading trained models using Joblib.
- Building reusable prediction functions.
 
### Backend Development
 
- Designing REST APIs using FastAPI.
- Separating application logic from the user interface.
- Handling file uploads and API responses.
 
### Application Development
 
- Building interactive dashboards using Streamlit.
- Presenting machine learning results in an understandable format.
- Generating charts and downloadable reports.
 
### Software Engineering
 
- Organising project directories.
- Using Git and GitHub for version control.
- Writing tests.
- Documenting implementation decisions.
- Understanding the importance of modular and maintainable code.
 
## 19. Conclusion
 
The AI-Powered Cyber Threat Detection System demonstrates how machine learning can be applied to network intrusion detection.
 
By combining data preprocessing, supervised classification, prediction confidence, and a separate severity calculation module, the project provides a structured approach to analysing network traffic records.
 
XGBoost serves as the primary classification model due to its strong overall performance on the CIC-IDS2017 test split, while Logistic Regression provides a baseline for comparison.
 
The project also highlights important practical challenges in cybersecurity machine learning, particularly class imbalance, rare attack detection, confidence interpretation, and generalisation to unseen network environments.
 
The goal is not simply to achieve high classification accuracy, but to understand the complete process of building, evaluating, integrating, and presenting a machine-learning-based application.
 
