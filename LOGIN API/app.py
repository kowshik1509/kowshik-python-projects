from flask import Flask, request
from flask_restful import Api, Resource
from resource.operations import  login

app = Flask(__name__)
api = Api(app)

# This is how you add a resource

api.add_resource(login,'/api/login')




if __name__ == "__main__":
    app.run(debug=True, port=1509)
