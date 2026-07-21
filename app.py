# from flask import Flask, render_template

# # Create Flask application
# app = Flask(__name__)

# # Home Route
# @app.route("/")
# def home():
#     return render_template("index.html")

# # About Route
# @app.route("/about")
# def about():
#     return "<h1>About Page</h1>"

# # Contact Route
# @app.route("/contact")
# def contact():
#     return "<h1>Contact Page</h1>"

# # Run Application
# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, render_template

app = Flask(__name__)

# Home Page

@app.route("/")
def home():
    return render_template("index.html")

#About page
@app.route("/about")
def about():
    return render_template("about.html")
#Contact Page
@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)