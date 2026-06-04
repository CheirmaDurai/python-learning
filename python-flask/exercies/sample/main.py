from flask import Flask, render_template, request

app = Flask(__name__, static_folder='assets', static_url_path='/public')

@app.route('/')
def index():
    return render_template('index.html')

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
        print(enquiry_data)
    
    return render_template('enquiry.html', data = enquiry_data)

app.run(debug=True)