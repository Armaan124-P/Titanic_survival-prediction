import pickle
import pandas as pd

model = pickle.load(open("model.pkl", "rb"))

def predict_survival(Pclass, Sex, Age, SibSp, Parch, Fare, Embarked):

    data = pd.DataFrame([[
        Age,
        Pclass,
        SibSp,
        Parch,
        Fare,
        1 if Sex == "female" else 0,
        {"S":0, "C":1, "Q":2}[Embarked]
    ]], columns=['Age', 'Pclass', 'SibSp', 'Parch', 'Fare', 'Sex', 'Embarked'])

    result = model.predict(data)[0]
    prob = model.predict_proba(data)[0][1]



    return result, prob

#print(model.feature_names_in_)
#