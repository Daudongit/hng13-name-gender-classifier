from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import datetime
import re

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

GENDERIZE_API_URL = "https://api.genderize.io"

@app.route('/api/classify', methods=['GET'])
def classify_name():
    # Input validation
    name = request.args.get('name')
    
    # Check for missing or empty name
    if name is None or name == '':
        return jsonify({
            "status": "error",
            "message": "Name parameter is missing or empty"
        }), 400
    
    # Check if name is a string (not strictly necessary as query params are always strings,
    # but kept for requirement completeness)
    if not isinstance(name, str):
        return jsonify({
            "status": "error",
            "message": "Name must be a string"
        }), 422
    
    # Remove leading/trailing whitespace
    name = name.strip()
    
    # Validate name doesn't contain numbers or special characters (optional but good practice)
    if not re.match(r'^[a-zA-Z\s\-]+$', name):
        return jsonify({
            "status": "error",
            "message": "Name contains invalid characters"
        }), 422
    
    try:
        # Call Genderize API
        response = requests.get(
            GENDERIZE_API_URL,
            params={'name': name},
            timeout=5  # 5 second timeout
        )
        
        # Check if API request was successful
        if response.status_code != 200:
            return jsonify({
                "status": "error",
                "message": f"Genderize API returned status code {response.status_code}"
            }), 502
        
        data = response.json()
        
        # Handle edge cases from Genderize API
        if data.get('gender') is None or data.get('count', 0) == 0:
            return jsonify({
                "status": "error",
                "message": "No prediction available for the provided name"
            }), 404  # Using 404 as it's a "not found" situation
        
        # Extract and process data
        gender = data['gender']
        probability = data['probability']
        sample_size = data['count']
        
        # Compute is_confident
        is_confident = probability >= 0.7 and sample_size >= 100
        
        # Generate processed_at timestamp
        processed_at = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
        
        # Return success response
        return jsonify({
            "status": "success",
            "data": {
                "name": name,
                "gender": gender,
                "probability": probability,
                "sample_size": sample_size,
                "is_confident": is_confident,
                "processed_at": processed_at
            }
        }), 200
        
    except requests.exceptions.Timeout:
        return jsonify({
            "status": "error",
            "message": "Genderize API request timed out"
        }), 504
    except requests.exceptions.ConnectionError:
        return jsonify({
            "status": "error",
            "message": "Failed to connect to Genderize API"
        }), 502
    except requests.exceptions.RequestException as e:
        return jsonify({
            "status": "error",
            "message": f"External API error: {str(e)}"
        }), 500
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Internal server error: {str(e)}"
        }), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "status": "error",
        "message": "Internal server error"
    }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
