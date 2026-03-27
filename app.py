from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def index():
    return render_template('index.html', students=students)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        students.append(name)
        return redirect('/')
    return render_template('add.html')

if __name__ == '__main__':
    app.run(debug=True)