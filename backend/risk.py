"""Train on supplied labelled data; no pre-trained operational model."""
def train_and_evaluate(X,y,kind="random_forest"):
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.preprocessing import LabelEncoder
    if kind not in ("random_forest","xgboost"):
        raise ValueError("Unknown model")
    encoder=LabelEncoder()
    labels=encoder.fit_transform(y)
    a,b,c,d=train_test_split(X,labels,test_size=.25,random_state=42,stratify=labels)
    if kind=="xgboost":
        from xgboost import XGBClassifier
        model=XGBClassifier(n_estimators=100,max_depth=4,random_state=42,n_jobs=2)
    else:
        model=RandomForestClassifier(n_estimators=100,random_state=42,n_jobs=2)
    model.fit(a,c)
    return model,encoder,classification_report(d,model.predict(b),output_dict=True,zero_division=0)

def explain(model, samples):
    import shap
    return shap.TreeExplainer(model)(samples)
