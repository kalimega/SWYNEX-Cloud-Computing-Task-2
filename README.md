
# SWYNEX Cloud Computing Internship – Task 2

## Project Title
Local Demo Application Deployment

## Description
This project demonstrates a simple local deployment application using Python and Flask. It accepts JSON input, validates required fields and storage constraints, and generates deployment output.

## Technologies Used
- Python 3.12
- Flask
- JSON
- Visual Studio Code

## Project Structure
- input: Sample JSON input
- output: Deployment output
- docs: Project documentation
- screenshots: Evidence screenshots
- app.py: Flask application
- requirements.txt: Required libraries

## Installation
Install dependencies using:

pip install -r requirements.txt

## Execution
Run the application:

python app.py

Open in browser:

http://127.0.0.1:5000

## API Testing
POST endpoint:

http://127.0.0.1:5000/deploy

## Validation Results
- T01: Normal input – PASS
- T02: Missing input – PASS
- T03: Invalid input – PASS

## Environment
Local sandbox environment.

## Limitations
This is a local demonstration. It is not deployed to a public cloud environment and does not use real cloud credentials.
