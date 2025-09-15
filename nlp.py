def calculate_bmi(weight, height):
    """Calculate BMI (weight in kg, height in cm)."""
    height_m = height / 100  # Convert cm to meters
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)

def calculate_calories(age, gender, height, weight):
    """Calculate daily calorie requirements using Mifflin-St Jeor Equation."""
    if gender.lower() == "male":
        calories = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        calories = 10 * weight + 6.25 * height - 5 * age - 161
    # Adjust for moderate activity level (multiply by 1.5)
    return round(calories * 1.5, 2)

def calculate_water_intake(weight):
    """Calculate daily water intake (ml per kg of body weight)."""
    water_ml = weight * 35  # 35 ml per kg
    return round(water_ml / 1000, 2)  # Convert to liters

def process_query(query):
    """Process health-related queries with simple keyword-based responses."""
    query = query.lower().strip()
    
    if "sleep" in query:
        return "For better sleep: maintain a regular schedule, avoid screens before bed, and create a relaxing bedroom environment."
    elif "hydration" in query or "water" in query:
        return "Aim to drink water throughout the day. Carry a reusable water bottle and sip regularly."
    elif "exercise" in query or "workout" in query:
        return "Incorporate 150 minutes of moderate exercise weekly, like brisk walking, cycling, or strength training."
    else:
        return "Sorry, I can only answer basic health questions about sleep, hydration, or exercise. Try asking about those!"