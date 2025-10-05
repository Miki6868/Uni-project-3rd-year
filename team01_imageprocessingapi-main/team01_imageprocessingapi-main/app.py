from flask import Flask
from flask_restful import Api
from flask_cors import CORS  # Import CORS from flask-cors
from image_resource import Images  # Import the Images class

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes with default settings (allowing all origins)
api = Api(app)

# Add the resource route
api.add_resource(Images, '/api/v1/images')

# Register the Images resource at the /api/process-images endpoint
#api.add_resource(Images, '/api/process-images')

@app.route('/')
def home():
    return '<h1>Flask Rest API</h1>'

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0', port=5000)
    
