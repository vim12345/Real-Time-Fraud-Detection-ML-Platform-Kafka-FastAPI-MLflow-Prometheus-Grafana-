
# import pandas as pd
# import mlflow
# from sklearn.model_selection import train_test_split
# from xgboost import XGBClassifier
# import joblib

# mlflow.set_experiment("fraud_detection")

# df = pd.read_csv("data/transactions.csv")

# X = df.drop("fraud", axis=1)
# y = df["fraud"]

# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2)

# with mlflow.start_run():
#     model = XGBClassifier()
#     model.fit(X_train,y_train)
#     acc=model.score(X_test,y_test)
#     mlflow.log_metric("accuracy",acc)
#     mlflow.sklearn.log_model(model,"model")

# joblib.dump(model,"model/model.pkl")
# print("Model trained and logged to MLflow")
import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import joblib

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("fraud_detection")

with mlflow.start_run():

    df = pd.read_csv("data/transactions.csv")

    X = df.drop("fraud", axis=1)
    y = df["fraud"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = XGBClassifier()
    model.fit(X_train, y_train)

    mlflow.sklearn.log_model(model, "model")

    joblib.dump(model, "model/model.pkl")

    print("Model trained and logged to MLflow")