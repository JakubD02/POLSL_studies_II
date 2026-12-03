import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification
import shap
import lime
import lime.lime_tabular

X, y = make_classification(n_samples=500, n_features=6, n_informative=4,
                            random_state=42)
feature_names = ["dochod", "wiek", "historia_kredytowa", "staz_pracy", "liczba_kredytow", "wydatki_miesieczne"]
X = pd.DataFrame(X, columns=feature_names)


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

sample = X_test.iloc[[1]]
print("Predykcja modelu:", model.predict(sample), model.predict_proba(sample))

# explainer_shap = ...       
# shap_values = ...          

# explainer_lime = ...       
# exp = ...                  
