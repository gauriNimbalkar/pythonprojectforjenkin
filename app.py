from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    student = {
        "name": "Gauri",
        "branch": "Computer Engineering",
        "year": "Second Year"
    }
    return render_template("index.html", data=student)

if __name__ == "__main__":
    app.run(debug=True)
