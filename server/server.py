# from flask import Flask, request, jsonify
# import util
# app = Flask(__name__)
#
# @app.route("/get_location_names")
# def get_location_names():
#     response = jsonify({
#         "location":util.get_location_names()
#     })
#     response.headers.add('Access-Control-Allow-Origin', '*')
#     return response
#
# @app.route("/predict_home_price",methods=['POST'])
# def predict_home_price():
#     location = request.form['location']
#     bhk = int(request.form['size'])
#     total_sqft = float(request.form['total_sqft'])
#     bath = int(request.form["bath"])
#     balcony=int(request.form['balcony'])
#
#
#
#
#     response =jsonify({
#         'estimate_price':util.get_estimated_price(location=location,sqft=total_sqft,bhk=bhk,bath=bath,balcony=balcony)
#     })
#     response.headers.add('Access-Control-Allow-Origin', '*')
#     return response
#
# if __name__ == "__main__":
#     app.run(debug=True)
#
#
#
#




from flask import Flask, request, jsonify
import util

app = Flask(__name__)

@app.route("/get_location_names")
def get_location_names():
    response = jsonify({
        "location": util.get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response


@app.route("/predict_home_price", methods=['POST'])
def predict_home_price():
    # ✅ read keys from form-data
    try:
        location = request.form['location']
        bhk = int(request.form['size'])
        total_sqft = float(request.form['total_sqft'])
        bath = int(request.form['bath'])
        balcony = int(request.form['balcony'])
    except Exception as e:
        return jsonify({"error": "Missing form-data. Please send location, size, total_sqft, bath, balcony"}), 400

    estimated_price = util.get_estimated_price(
        location=location,
        bhk=bhk,
        sqft=total_sqft,
        bath=bath,
        balcony=balcony
    )

    response = jsonify({
        'estimate_price': estimated_price
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response


if __name__ == "__main__":
    print("Starting Flask server for Home Price Prediction...")
    util.load_saved_artifacts()
    app.run(debug=True)

