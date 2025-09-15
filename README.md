Health Chatbot

Welcome to the Health Chatbot, a web-based application designed to help users track and analyze their health metrics (e.g., BMI, blood pressure, heart rate, blood sugar) and receive personalized advice through a conversational interface. This project leverages Flask for the backend, HTML/CSS/JavaScript for the frontend, and includes an interactive, attractive UI.

Overview:

The Health Chatbot allows users to:
Input health details (age, gender, height, weight, blood pressure, heart rate, blood sugar).
Calculate and display health metrics with normal/abnormal classifications.
Ask health-related questions and receive responses (e.g., "Your blood pressure (119/79 mmHg) is elevated...").
View a chat history with timestamps.
The UI features a modern design with chat bubbles, hover effects, and responsive layouts, making it user-friendly and visually appealing.

Features:
Health Metrics Calculation: Computes BMI, daily calorie needs, water intake, and evaluates blood pressure, heart rate, and blood sugar against standard thresholds:
Interactive Chatbot: Provides real-time responses to queries like "blood pressure" or "health".
Session Storage: Retains user data across interactions.
Responsive Design: Adapts to desktop and mobile devices.

Attractive UI: Includes a gradient background, card-based metrics, and WhatsApp-style chat bubbles.
Prerequisites
Python 3.8 or higher
Flask (pip install flask)
A web browser (e.g., Chrome, Firefox)

Installation:
1.Clone the Repository:
  git clone <your-repo-url>
  cd health-chatbot
2.Install Dependencies:
  pip install -r requirements.txt
3.Set Up Project Structure:
   Ensure the following files are in place:
   app.py (Flask backend)
   templates/index.html (HTML template)
   static/css/style.css (CSS stylesheet)
   Create static/css and templates folders if they don’t exist.
4.Run the Application:
   python app.py

Usage:
1.Enter Health Details:
2.Fill out the form with your age, gender, height, weight, and optional metrics (blood pressure, heart rate, blood sugar).
3.Click "Calculate" to see your health metrics.

Ask a Question:
1.Use the chat input to ask questions (e.g., "blood pressure", "bmi", "health").
2.View the response and check the chat history.
3.Interpret Results:
4.Metrics are displayed with units (e.g., "BP: 119/79 mmHg").
5.Abnormal values (e.g., blood pressure > 118/78 mmHg) trigger advice to consult a doctor

Project Structure:
health-chatbot/
├── app.py              # Flask backend
├── templates/
│   └── index.html      # HTML template
├── static/
│   └── css/
│       └── style.css   # CSS stylesheet
├── requirements.txt    # Python dependencies
└── README.md           # This file

Technologies Used:
1.Python: Backend logic with Flask.
2.Flask: Web framework for routing and session management.
3.HTML/CSS/JavaScript: Frontend with responsive and interactive design.
4.Markdown: Documentation (this file).

Contributing:
Feel free to fork this repository, submit issues, or create pull requests to enhance the Health Chatbot. Suggestions for new features (e.g., SQLite integration, email reports) are welcome!

Acknowledgments:
1.Inspired by health tracking applications and conversational AI tools.
2.Background image and design elements adapted from open-source resources.