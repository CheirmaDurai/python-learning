from flask import Flask, flash, render_template, request, jsonify

app = Flask(__name__, static_folder='assets', static_url_path='/public')
app.secret_key = "secret-key"

@app.route('/')
def index():
    name = "Durai"
    age = 30
    if "name" in request.args:
        name = request.args.get('name')
    
    if "age" in request.args:
        age = request.args.get('age')
    
    return render_template('index.html', name=name, age=age)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/enquiry', methods=['GET', 'POST'])
def enquiry():
    enquiry_data = {}
    if request.method == 'POST':
        enquiry_data['name'] = request.form.get('name')
        enquiry_data['email'] = request.form.get('email')
        enquiry_data['message'] = request.form.get('message')
        flash("Enquiry submitted successfully!", "success")
    
    return render_template('enquiry.html', data = enquiry_data)

@app.route('/company', methods=['GET'])
def company():
    data = {
        "company": "Tech Solutions Inc.",
        "employees": [
            {"name": "Durai", "age": 30, "position": "Software Engineer"},
            {"name": "Alice", "age": 28, "position": "Data Scientist"},
            {"name": "Bob", "age": 35, "position": "Project Manager"}
        ]
    }
    return jsonify(data)

app.run(debug=True)