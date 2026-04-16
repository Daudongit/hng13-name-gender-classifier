Name Gender Classifier API
A RESTful API service that predicts gender based on a person's name using the Genderize.io API. Built with Flask, this service processes raw API responses and adds confidence scoring and timestamp metadata.

Features
Gender Prediction: Predicts gender from a given name using Genderize.io's dataset

Confidence Scoring: Determines if prediction is reliable based on probability and sample size

Real-time Processing: Generates UTC timestamps for each request

Comprehensive Error Handling: Graceful error responses with appropriate HTTP status codes

CORS Enabled: Allows cross-origin requests from any domain

High Performance: Handles multiple concurrent requests efficiently

Technology Stack
Python 3.8+

Flask 2.3.3

Flask-CORS 4.0.0

Requests 2.31.0

Installation
Prerequisites
Python 3.8 or higher

pip (Python package manager)

Setup Instructions
Clone the repository

bash
git clone https://github.com/Daudongit/hng13-name-gender-classifier.git
cd hng13-name-gender-classifier
Create a virtual environment (recommended)

bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
Install dependencies

bash
pip install -r requirements.txt
Run the application

bash
python app.py
The server will start on http://localhost:5000

API Documentation
Endpoint
text
GET /api/classify
Query Parameters
Parameter	Type	Required	Description
name	string	Yes	The name to classify (alphanumeric, spaces, and hyphens only)
Success Response (200 OK)
json
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-16T12:30:45Z"
  }
}
Response Fields
Field	Type	Description
name	string	The name that was classified
gender	string	Predicted gender ("male", "female")
probability	float	Confidence probability (0.0 - 1.0)
sample_size	integer	Number of data samples used for prediction
is_confident	boolean	True if probability ≥ 0.7 AND sample_size ≥ 100
processed_at	string	UTC timestamp in ISO 8601 format
Error Responses
400 Bad Request - Missing or Empty Name
json
{
  "status": "error",
  "message": "Name parameter is missing or empty"
}
422 Unprocessable Entity - Invalid Name Format
json
{
  "status": "error",
  "message": "Name contains invalid characters"
}
404 Not Found - No Prediction Available
json
{
  "status": "error",
  "message": "No prediction available for the provided name"
}
502 Bad Gateway - External API Error
json
{
  "status": "error",
  "message": "Failed to connect to Genderize API"
}
504 Gateway Timeout
json
{
  "status": "error",
  "message": "Genderize API request timed out"
}
500 Internal Server Error
json
{
  "status": "error",
  "message": "Internal server error"
}
Usage Examples
cURL
bash
# Valid request
curl "http://localhost:5000/api/classify?name=emma"

# Name with spaces
curl "http://localhost:5000/api/classify?name=mary%20jane"

# Missing parameter (returns 400)
curl "http://localhost:5000/api/classify"

# Uncommon name (may return 404)
curl "http://localhost:5000/api/classify?name=xyzabc123"
