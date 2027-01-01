from src.train import (prepare_data,scaled_data,train_logistic_regression)

X_train,X_test,y_train,y_test,label_encoder=(prepare_data("data/grouped_dataset.csv"))
X_train_scaled,X_test_scaled=scaled_data(X_train,X_test)
model=train_logistic_regression(X_train_scaled,y_train)
print("Logistic regression model trained:)")
