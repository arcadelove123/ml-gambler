import random

import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import GroupShuffleSplit

blackjack_model = XGBRegressor(n_estimators=2000, learning_rate=0.01, max_depth=5, random_state=42)

table = {}

e = 0.3
decay_factor = 0.5

def prepare_data(file_name):

    df = pd.read_csv(file_name)

    df["soft"] = df["soft"].astype(int)
    df["action"] = df["action"].map({"Stand": 0, "Hit": 1})

    X = df.drop(columns=["round_id", "result"])
    y = df["result"]

    gas = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(gas.split(X, y, groups=df["round_id"]))

    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

    return X_train, y_train

def train_model(file_name):
    X_train, y_train = prepare_data(file_name)
    blackjack_model.fit(X_train, y_train)
    build_table(blackjack_model)
    return blackjack_model

def build_table(model):
    for score in range(4, 22):
        for soft in [0, 1]:
            for upcard in range(2, 12):
                table[f"{score}, {soft}, {upcard}"] = record_action(score, soft, upcard)

def predict_action(score, soft, upcard_score):
    if soft is True:
        soft = 1
    else:
        soft = 0

    if random.random() < e:
        return random.choice(["Hit", "Stand"])
    
    return table[f"{score}, {soft}, {upcard_score}"]

def decay_e():
    global e
    e *= decay_factor

def zero_e():
    global e
    previous_e = e
    e = 0
    return previous_e

def restore_e(previous_e):
    global e
    e = previous_e

def record_action(score, soft, upcard_score):
    
    hit_data = pd.DataFrame([{"score": score, "soft": soft, "up_card": upcard_score, "action": 1}])
    stand_data = pd.DataFrame([{"score": score, "soft": soft, "up_card": upcard_score, "action": 0}])

    hit_result = blackjack_model.predict(hit_data)
    stand_result = blackjack_model.predict(stand_data)

    if hit_result > stand_result:
        return "Hit"
    else:
        return "Stand"


#train_y_predict = blackjack_model.predict(X_train)
#test_y_predict = blackjack_model.predict(X_test)

#train_rmse = root_mean_squared_error(train_y_predict, y_train)
#test_rmse = root_mean_squared_error(test_y_predict, y_test)

#print(f"RMSE (using train data): {train_rmse}.")
#print(f"RMSE (using test data): {test_rmse}.")

#train_df = X_train.copy()
#train_df["result"] = y_train
#lookup = train_df.groupby(["score","soft","up_card","action"])["result"].mean()

#idx = X_test.set_index(["score","soft","up_card","action"]).index
#pred = pd.Series(idx.map(lookup)).fillna(y_train.mean())
#print(root_mean_squared_error(y_test, pred))