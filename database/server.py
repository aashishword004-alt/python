from flask import Flask , request , jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Server is runninng"

@app("/" , methods=['POST'])
def create_user():
   data = request.get_json()
   name = data.get("name")
   email = data.get("email")

if __name__ == '__main__':
 print("Server is runnig")
 app.run(port=5000,debug=True,)
