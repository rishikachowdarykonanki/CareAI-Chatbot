from flask import Flask, render_template, request, session
import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key'  # Required for sessions

# In-memory chat history (later you can move this to SQLite)
chat_history = []

def calculate_bmi(height, weight):
    height_m = height / 100
    return round(weight / (height_m ** 2), 2)

def calorie_needs(age, gender, weight, height):
    # Corrected Harris-Benedict BMR calculation
    if gender == "Male":
        bmr = 88.36 + (13.4 * weight) + (4.8 * height) - (5.7 * age)
    else:
        bmr = 447.6 + (9.2 * weight) + (3.1 * height) - (4.3 * age)
    return round(bmr)

def water_intake(weight):
    return round(weight * 0.033, 2)  # liters

def chatbot_response(query, bmi=None, calories=None, water=None, blood_pressure=None, heart_rate=None, sugar_level=None):
    query = query.lower()
    responses = []

    # Check if no input values are provided
    if all(v is None for v in [bmi, calories, water, blood_pressure, heart_rate, sugar_level]):
        return "Please enter your health details (age, gender, height, weight, etc.) to get personalized suggestions."

    # BMI-based suggestions
    if "bmi" in query and bmi is not None:
        if bmi < 18.5:
            responses.append(f"Your BMI is {bmi}, which is underweight. This is abnormal, so please consult a doctor for a personalized nutrition plan.")
        elif 18.5 <= bmi <= 24.9:
            responses.append(f"Your BMI is {bmi}, which is in the normal range. Maintain a balanced diet and regular exercise to stay healthy.")
        elif 25 <= bmi <= 29.9:
            responses.append(f"Your BMI is {bmi}, indicating overweight. This is above normal, so consult a doctor for weight management advice.")
        else:  # bmi >= 30
            responses.append(f"Your BMI is {bmi}, indicating obesity. This is abnormal, so please consult a doctor for a comprehensive health plan.")

    # Calorie-based suggestions
    if "calories" in query and calories is not None:
        responses.append(f"Your estimated daily calorie needs are {calories} kcal. Plan your meals to meet this requirement for energy balance.")

    # Water intake suggestions
    if "water" in query and water is not None:
        responses.append(f"Aim to drink about {water} liters of water daily to stay hydrated.")

    # Blood pressure suggestions
    if "blood pressure" in query and blood_pressure is not None:
        try:
            sys, dia = map(int, blood_pressure.split('/'))
            if sys < 90 or dia < 60:
                responses.append(f"Your blood pressure ({blood_pressure} mmHg) is low. This is abnormal, so please consult a doctor to investigate potential causes.")
            elif 90 <= sys <= 118 and 60 <= dia <= 78:
                responses.append(f"Your blood pressure ({blood_pressure} mmHg) is normal. Continue monitoring regularly to maintain good health.")
            elif 119 <= sys <= 139 or 79 <= dia <= 89:
                responses.append(f"Your blood pressure ({blood_pressure} mmHg) is elevated. This is abnormal, so please consult a doctor for lifestyle advice and monitoring.")
            else:  # sys >= 140 or dia >= 90
                responses.append(f"Your blood pressure ({blood_pressure} mmHg) is high. This is abnormal, so please consult a doctor urgently.")
        except ValueError:
            responses.append("Invalid blood pressure format. Please enter as 'systolic/diastolic' (e.g., '120/80').")

    # Heart rate suggestions
    if "heart rate" in query and heart_rate is not None:
        try:
            hr = int(heart_rate)
            if 60 <= hr <= 100:
                responses.append(f"Your heart rate ({hr} bpm) is in the normal range for adults at rest. Keep monitoring regularly.")
            else:
                responses.append(f"Your heart rate ({hr} bpm) is abnormal (outside 60-100 bpm). Please consult a doctor to evaluate this.")
        except ValueError:
            responses.append("Invalid heart rate. Please enter a numeric value (e.g., '75').")

    # Blood sugar level suggestions
    if "sugar" in query and sugar_level is not None:
        try:
            sugar = float(sugar_level)
            if sugar < 70:
                responses.append(f"Your blood sugar ({sugar} mg/dL) is low (hypoglycemia). This is abnormal, so please consult a doctor immediately.")
            elif 70 <= sugar <= 99:
                responses.append(f"Your blood sugar ({sugar} mg/dL) is normal. Continue monitoring as needed to stay healthy.")
            else:  # sugar >= 100
                responses.append(f"Your blood sugar ({sugar} mg/dL) is high (possible prediabetes or diabetes). This is abnormal, so please consult a doctor for further testing.")
        except ValueError:
            responses.append("Invalid sugar level. Please enter a numeric value (e.g., '95').")

    # General health query
    if not responses and any(k in query for k in ["health", "check", "suggestion"]):
        health_status = []
        if bmi is not None:
            if bmi < 18.5 or bmi >= 25:
                health_status.append(f"BMI ({bmi}) is abnormal, consult a doctor.")
            else:
                health_status.append(f"BMI ({bmi}) is normal.")
        if blood_pressure is not None:
            try:
                sys, dia = map(int, blood_pressure.split('/'))
                if sys < 90 or dia < 60 or sys >= 119 or dia >= 79:
                    health_status.append(f"Blood pressure ({blood_pressure} mmHg) is abnormal, consult a doctor.")
                else:
                    health_status.append(f"Blood pressure ({blood_pressure} mmHg) is normal.")
            except ValueError:
                health_status.append("Invalid blood pressure format.")
        if heart_rate is not None:
            try:
                hr = int(heart_rate)
                if hr < 60 or hr > 100:
                    health_status.append(f"Heart rate ({hr} bpm) is abnormal, consult a doctor.")
                else:
                    health_status.append(f"Heart rate ({hr} bpm) is normal.")
            except ValueError:
                health_status.append("Invalid heart rate.")
        if sugar_level is not None:
            try:
                sugar = float(sugar_level)
                if sugar < 70 or sugar >= 100:
                    health_status.append(f"Blood sugar ({sugar} mg/dL) is abnormal, consult a doctor.")
                else:
                    health_status.append(f"Blood sugar ({sugar} mg/dL) is normal.")
            except ValueError:
                health_status.append("Invalid sugar level.")
        if health_status:
            responses.append("Health summary: " + " ".join(health_status))
        else:
            responses.append("No health data available to provide suggestions.")

    # Fallback response
    if not responses:
        return "I'm not sure what you're asking. Try asking about 'bmi', 'blood pressure', 'heart rate', 'sugar', or 'health' to get personalized suggestions."
    
    # Combine responses
    return " ".join(responses)

@app.route("/", methods=["GET"])
def home():
    return render_template(
        "index.html",
        bmi=session.get('bmi'),
        calories=session.get('calories'),
        water=session.get('water'),
        blood_pressure=session.get('blood_pressure'),
        heart_rate=session.get('heart_rate'),
        sugar_level=session.get('sugar_level'),
        chat_response=None,
        chat_history=chat_history
    )

@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        age = int(request.form["age"])
        gender = request.form["gender"]
        height = float(request.form["height"])
        weight = float(request.form["weight"])
        blood_pressure = request.form.get("blood_pressure")
        heart_rate = request.form.get("heart_rate")
        sugar_level = request.form.get("sugar_level")

        # Debug print to check received blood pressure
        print(f"Received blood pressure: {blood_pressure}")

        bmi = calculate_bmi(height, weight)
        calories = calorie_needs(age, gender, weight, height)
        water = water_intake(weight)

        # Store values in session
        session['bmi'] = bmi
        session['calories'] = calories
        session['water'] = water
        session['blood_pressure'] = blood_pressure
        session['heart_rate'] = heart_rate
        session['sugar_level'] = sugar_level

        # Debug print to check stored blood pressure
        print(f"Stored blood pressure in session: {session['blood_pressure']}")

        return render_template(
            "index.html",
            bmi=bmi,
            calories=calories,
            water=water,
            blood_pressure=blood_pressure,
            heart_rate=heart_rate,
            sugar_level=sugar_level,
            chat_response=None,
            chat_history=chat_history
        )
    except Exception as e:
        return f"Error: {e}"

@app.route("/chat", methods=["POST"])
def chat():
    query = request.form["query"]
    # Debug print to check blood pressure before passing to chatbot
    print(f"Passing blood pressure to chatbot: {session.get('blood_pressure')}")
    
    response = chatbot_response(
        query,
        bmi=session.get('bmi'),
        calories=session.get('calories'),
        water=session.get('water'),
        blood_pressure=session.get('blood_pressure'),
        heart_rate=session.get('heart_rate'),
        sugar_level=session.get('sugar_level')
    )
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    chat_history.append((query, response, timestamp))

    return render_template(
        "index.html",
        bmi=session.get('bmi'),
        calories=session.get('calories'),
        water=session.get('water'),
        blood_pressure=session.get('blood_pressure'),
        heart_rate=session.get('heart_rate'),
        sugar_level=session.get('sugar_level'),
        chat_response=response,
        chat_history=chat_history
    )

if __name__ == "__main__":
    app.run(debug=True)