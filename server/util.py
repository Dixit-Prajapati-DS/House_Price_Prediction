# import pickle
# import json
# import pandas as pd
# import numpy as np
# __location =None
# __data_columns= None
# __model =None
#
#
#
# def get_data_columns():
#     return __data_columns
#
#
# def get_estimated_price(location,bhk,sqft,bath,balcony):
#     data = pd.DataFrame([{
#         "location": location,
#         "size": bhk,
#         "total_sqft": sqft,
#         "bath": bath,
#         "balcony": balcony,
#     }])
#     pred_log = __model.predict(data)
#     return pred_log
#
#
# def load_saved_artifacts():
#     global __location
#     global __data_columns
#     global __model
#
#     with open("./artifacts/columns.json",'r')as f:
#         __data_columns =json.load(f)['data_column']
#         __location =__data_columns
#
#     with open("./artifacts/price_prediction.pkl",'rb') as f:
#         __model = pickle.load(f)
#     print("artifacts loaded")
#
#
# def get_location_names():
#     return __location
#
#
# if __name__ == "__main__":
#     load_saved_artifacts()
#     print(get_location_names())
#




import pickle
import json
import pandas as pd

__location = None
__data_columns = None
__model = None


def get_data_columns():
    return __data_columns


def get_estimated_price(location, bhk, sqft, bath, balcony):
    data = pd.DataFrame([{
        "location": location,
        "size": bhk,
        "total_sqft": sqft,
        "bath": bath,
        "balcony": balcony,
    }])
    prediction = __model.predict(data)
    return float(prediction[0])


def load_saved_artifacts():
    global __location
    global __data_columns
    global __model

    with open("./artifacts/columns.json", 'r') as f:
        __data_columns = json.load(f)['data_column']
        __location = __data_columns

    with open("./artifacts/price_prediction.pkl", 'rb') as f:
        __model = pickle.load(f)

    print("Artifacts loaded successfully")


def get_location_names():
    return __location


if __name__ == "__main__":
    load_saved_artifacts()
    print(get_location_names())
