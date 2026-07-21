def get_response(question):

    question = question.lower()


    if "fever" in question:

        return """
🤒 Fever Information

Common causes:
• Viral infection
• Flu
• Other infections

General care:
✅ Drink enough water
✅ Take proper rest
✅ Monitor temperature

⚠ If fever is high or continues for a long time,
consult a healthcare professional.
"""


    elif "cough" in question:

        return """
🤧 Cough Information

General care:
✅ Drink warm fluids
✅ Avoid smoke and dust
✅ Take proper rest

Consult a doctor if symptoms are severe.
"""


    elif "headache" in question:

        return """
🤕 Headache Information

Helpful steps:
✅ Stay hydrated
✅ Sleep properly
✅ Reduce stress

Persistent headaches require medical advice.
"""


    elif "diet" in question:

        return """
🥗 Healthy Diet Tips

✅ Fruits and vegetables
✅ Protein-rich foods
✅ Whole grains
✅ Enough water
"""


    elif "exercise" in question:

        return """
🏃 Exercise Tips

✅ Walking
✅ Yoga
✅ Strength training

Exercise according to your fitness level.
"""


    elif "sleep" in question:

        return """
😴 Sleep Tips

✅ Maintain a regular sleep schedule
✅ Avoid screens before sleeping
✅ Get quality rest
"""


    else:

        return """
🤖 MediMind AI Assistant

I can help with:

🩺 Symptoms
🥗 Diet
🏃 Exercise
😴 Sleep
💧 Hydration

Please ask a health-related question.

⚠ Educational information only.
"""