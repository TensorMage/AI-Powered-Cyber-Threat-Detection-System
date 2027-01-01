import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,StandardScaler
from sklearn.linear_model import LogisticRegression
import time
import joblib
import os
from xgboost import XGBClassifier

def prepare_data(file_path):

    print("Loading grouped dataset...", flush=True)

    df =pd.read_csv(file_path,low_memory=False)

    print("Dataset loaded successfully!", flush=True)
    print("Shape of dataset:", df.shape, flush=True)

    X=df.drop(columns=['Label'])
    y =df['Label']
    joblib.dump(list(X.columns), "models/feature_columns.pkl")
    print("Converting features to float32...", flush=True)
    X = X.astype(np.float32)

    label_encoder=LabelEncoder()
    y_encoded=label_encoder.fit_transform(y)

    print("Encoding completed!", flush=True)

    print("Performing stratified train-test split...", flush=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.2,
        random_state=42,
        stratify=y_encoded
    )

    print("Training Shape:", X_train.shape, flush=True)
    print("Testing Shape:", X_test.shape, flush=True)

    return X_train, X_test, y_train, y_test, label_encoder

def scaled_data(X_train,X_test):
    print("Scaling training features...")
    scaler=StandardScaler()
    X_train_scaled=scaler.fit_transform(X_train)
    X_test_scaled=scaler.transform(X_test)

    joblib.dump(scaler,"models/scaler.pkl")
    print("Scaling completed")
    return X_train_scaled,X_test_scaled

def train_logistic_regression(X_train_scaled,y_train):
    print("Training Logistic Regression:)")
    start_time=time.time()
    model=LogisticRegression(max_iter=200,solver='lbfgs',class_weight='balanced',random_state=42)
    model.fit(X_train_scaled,y_train)
    elapsed=time.time()-start_time
    joblib.dump(model,"models/logistic_regression.pkl")
    print("Training completed")
    print("Training time:",round(elapsed,2),"seconds")
    return model
def train_xgboost(X_train,y_train):
    print("Training XGBoost...")
    start_time=time.time()
    model=XGBClassifier(
        objective='multi:softprob',
        num_class=len(np.unique(y_train)),
        n_estimators=50,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        tree_method='hist',
        max_bin=128,
        n_jobs=2,
        random_state=42,
        eval_metric='mlogloss'
    )
    model.fit(X_train,y_train)
    elapsed=time.time()-start_time
    joblib.dump(model,"models/xgboost.pkl")

    print("XGBoost training completed")
    print('Training time:',round(elapsed,2),'seconds')
    return model

def train_all_models(file_path):
    X_train,X_test,y_train,y_test,label_encoder=prepare_data(file_path)
    joblib.dump(label_encoder,"models/label_encoder.pkl")

    lr_path="models/logistic_regression.pkl"
    scaler_path="models/scaler.pkl"
    if os.path.exists(lr_path) and os.path.exists(scaler_path):
        print("Existing Logistic Regression model and scaler found.")
        print("Skipping Logistic Regression training.")
    else:
        X_train_scaled, X_test_scaled = scaled_data(
            X_train, X_test
        )

        train_logistic_regression(
            X_train_scaled, y_train
        )
        del X_train_scaled, X_test_scaled

    xgb_path="models/xgboost.pkl"
    if os.path.exists(xgb_path):
        print("Existing XGBoost model found, skipping training")
    else:
        train_xgboost(X_train,y_train)
    print("All training steps done")
    return X_train,X_test,y_train,y_test,label_encoder

if __name__=='__main__':
    train_all_models("data/grouped_dataset.csv")
