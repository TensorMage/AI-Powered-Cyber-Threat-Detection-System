from src.train import prepare_data,scaled_data
X_train,X_test,y_train,y_test,label_encoder=prepare_data("data/grouped_dataset.csv")
X_train_scaled,X_test_scaled=scaled_data(X_train,X_test)
print("Scaled data verification:")
print("Training shape:",X_train_scaled.shape)
print("Testing shape:",X_test_scaled.shape)
print("Scaler saved successfully")


