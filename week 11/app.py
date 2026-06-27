
# Import the required Flask modules
# Flask is used to create the web application.
# render_template is used to display HTML pages.
# request is used to get data entered by the user.
from flask import Flask, render_template, request

# Create a Flask application instance
app = Flask(__name__)

# Create the home page route ('/')
# This page is displayed when the user first opens the website.
@app.route('/')
def home():

    # Display the index.html page
    return render_template("index.html")


# Create the '/calculate' route
# This route is called when the user submits the BMI form.
# methods=['POST'] allows the route to receive data from the HTML form.
@app.route('/calculate', methods=['POST'])
def calculate():

    # Get the weight entered by the user from the form
    # Convert the value to a decimal number (float)
    weight = float(request.form['weight'])

    # Get the height entered by the user from the form
    # Convert the value to a decimal number (float)
    height = float(request.form['height'])

    # Calculate the BMI using the formula:
    # BMI = Weight / Height²
    bmi = weight / (height ** 2)

    # Check the BMI and determine the correct category

    # If BMI is less than 18.5
    if bmi < 18.5:
        category = "Underweight"

    # If BMI is between 18.5 and 24.9
    elif bmi < 25:
        category = "Normal weight"

    # If BMI is between 25 and 29.9
    elif bmi < 30:
        category = "Overweight"

    # If BMI is 30 or higher
    else:
        category = "Obese"

    # Display the result.html page
    # Send the BMI value (rounded to 2 decimal places)
    # and the BMI category to the HTML page.
    return render_template(
        "result.html",
        bmi=round(bmi, 2),
        category=category
    )


# This starts the Flask application.
# debug=True automatically reloads the server whenever changes are made
# and displays error messages to help during development.
if __name__ == '__main__':
    app.run(debug=True)

