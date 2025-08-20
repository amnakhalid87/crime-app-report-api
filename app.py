from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

# Initialize Flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///crime_reports.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy
db = SQLAlchemy(app)


# Database Model
class CrimeReport(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    userName = db.Column(db.Text, nullable=False)
    email = db.Column(db.Text, nullable=False)
    crimeType = db.Column(db.Text, nullable=False)
    crimeLocation = db.Column(db.Text, nullable=False)
    date = db.Column(db.Text, nullable=False)
    time = db.Column(db.Text, nullable=False)
    crimeDescription = db.Column(db.Text, nullable=False)


# Create tables if they don't exist
with app.app_context():
    db.create_all()


# Routes
@app.route('/')
def home():
    return jsonify({
        'message': 'Crime Report API is working!',
        'endpoints': {
            'POST /crime-report': 'Submit crime report',
            'GET /crime-reports': 'Get all crime reports'
        }
    })


@app.route('/crime-report', methods=['POST'])
def save_crime_report():
    """Save crime report from frontend"""
    try:
        data = request.get_json()

        # Check if all required fields are present
        required_fields = ['userName', 'email', 'crimeType', 'crimeLocation', 'date', 'time', 'crimeDescription']

        if not data:
            return jsonify({'error': 'No data provided'}), 400

        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400

        crime_report = CrimeReport(
            userName=data['userName'],
            email=data['email'],
            crimeType=data['crimeType'],
            crimeLocation=data['crimeLocation'],
            date=data['date'],
            time=data['time'],
            crimeDescription=data['crimeDescription']
        )

        db.session.add(crime_report)
        db.session.commit()
        return jsonify({'message': 'Crime report saved successfully', 'id': crime_report.id}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/crime-reports', methods=['GET'])
def get_all_crime_reports():
    """Get all crime reports"""
    try:
        reports = CrimeReport.query.all()
        result = []

        for report in reports:
            result.append({
                'id': report.id,
                'userName': report.userName,
                'email': report.email,
                'crimeType': report.crimeType,
                'crimeLocation': report.crimeLocation,
                'date': report.date,
                'time': report.time,
                'crimeDescription': report.crimeDescription
            })

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))