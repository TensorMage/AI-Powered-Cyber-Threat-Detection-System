from src.train import prepare_data

(X_train,X_test,y_train,y_test,label_encoder)= prepare_data("data/grouped_dataset.csv")
print("Verification:")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Training classes:", len(set(y_train)))
print("Testing classes:", len(set(y_test)))
print("Training class distribution:")
print(label_encoder.inverse_transform(y_train[:10]))