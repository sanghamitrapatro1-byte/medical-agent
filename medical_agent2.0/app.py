from flask import Flask, request, jsonify, render_template
import requests
import os

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates'))

# ── Rich Medical Knowledge Base ────────────────
MEDICAL_KNOWLEDGE = {
    "fever": {
        "causes": "Fever is usually caused by viral infections like flu or cold, bacterial infections, heat exhaustion, or inflammatory conditions. It is your body's natural defense mechanism fighting off infection.",
        "cure": "Rest well and stay hydrated with water, juice or soup. Take paracetamol or ibuprofen to reduce temperature. Use a cool damp cloth on forehead. Wear light clothing. Avoid heavy blankets.",
        "when_doctor": "If fever goes above 103°F (39.4°C), lasts more than 3 days, or is accompanied by severe headache, rash, or stiff neck.",
        "comfort": "Fever is your body working hard to fight infection. Most fevers resolve on their own within 2-3 days with proper rest and hydration. You are doing the right thing by paying attention to your health."
    },
    "cold": {
        "causes": "Common cold is caused by rhinovirus or other viruses. It spreads through air droplets when an infected person coughs or sneezes. Cold weather itself does not cause cold but weakens immunity.",
        "cure": "Rest at home, drink warm fluids like tea with honey and ginger. Use saline nasal drops. Steam inhalation helps. Vitamin C rich foods like oranges boost immunity. Avoid cold drinks.",
        "when_doctor": "If symptoms last more than 10 days, breathing becomes difficult, ear pain develops, or high fever accompanies cold.",
        "comfort": "A common cold usually clears up on its own in 7 to 10 days. Your immune system is capable of handling it. Warm rest and fluids will speed up your recovery."
    },
    "headache": {
        "causes": "Headaches can be caused by stress, dehydration, lack of sleep, eye strain, sinusitis, high blood pressure, or tension in neck muscles. Most headaches are tension type and not serious.",
        "cure": "Drink plenty of water as dehydration is a common cause. Rest in a quiet dark room. Apply a cold or warm compress to forehead. Take paracetamol if needed. Practice deep breathing.",
        "when_doctor": "If headache is the worst you have ever had, comes suddenly like a thunderclap, is accompanied by fever and stiff neck, vision changes, or weakness on one side of body.",
        "comfort": "Most headaches are tension type and completely harmless. A glass of water and some rest in a quiet room often does wonders. You will feel better soon."
    },
    "vomiting": {
        "causes": "Vomiting can be caused by food poisoning, viral gastroenteritis, motion sickness, overeating, medication side effects, pregnancy, or anxiety. It is the body's way of removing harmful substances.",
        "cure": "Stop eating solid food for a few hours. Sip small amounts of clear fluids like water or ORS. Avoid dairy, fatty or spicy foods. Ginger tea helps settle the stomach. Gradually reintroduce bland foods like rice or toast.",
        "when_doctor": "If vomiting persists more than 24 hours, there is blood in vomit, severe abdominal pain, signs of dehydration like dry mouth or no urination, or high fever.",
        "comfort": "Vomiting is unpleasant but it is your body protecting itself. Most cases of vomiting settle down within a few hours. Taking small sips of water and resting will help you recover comfortably."
    },
    "diarrhea": {
        "causes": "Diarrhea is commonly caused by viral or bacterial infections from contaminated food or water, food intolerance, stress, medications like antibiotics, or irritable bowel syndrome.",
        "cure": "Stay well hydrated with ORS solution, coconut water or plain water. Eat bland foods like rice, banana, toast. Avoid dairy, spicy and oily foods. Probiotics like yogurt help restore gut bacteria.",
        "when_doctor": "If diarrhea lasts more than 2 days, there is blood or mucus in stool, severe abdominal cramps, high fever, or signs of dehydration.",
        "comfort": "Diarrhea is very common and usually clears up within 1 to 2 days with proper hydration. Your body is clearing out whatever is causing discomfort. ORS and rest will help you recover quickly."
    },
    "cough": {
        "causes": "Cough can be caused by viral infection like cold or flu, allergies, asthma, acid reflux, dust or smoke irritation, or dry air. Most coughs are the body clearing airways.",
        "cure": "Drink warm water with honey and ginger. Steam inhalation with eucalyptus oil helps. Avoid cold drinks, smoke and dust. Keep head elevated while sleeping. Throat lozenges soothe irritation.",
        "when_doctor": "If cough persists more than 3 weeks, produces blood or green mucus, is accompanied by chest pain or breathing difficulty, or causes weight loss.",
        "comfort": "A cough is your body's natural reflex to keep your airways clear. Most coughs from colds and infections resolve within 2 weeks. Warm fluids and rest will help your throat heal."
    },
    "stomach pain": {
        "causes": "Stomach pain can be caused by indigestion, gas, constipation, food poisoning, acidity, ulcers, menstrual cramps, or stress. Most stomach pains are not serious.",
        "cure": "Apply a warm compress to the stomach. Drink warm water or ginger tea. Avoid spicy and fatty foods. Walk slowly to help release gas. Antacids help with acidity. Small frequent meals are better.",
        "when_doctor": "If pain is severe and sudden, lasts more than a few hours, is accompanied by fever, vomiting blood, or the pain is in the lower right side which could indicate appendix.",
        "comfort": "Most stomach aches are due to gas, indigestion or mild infections and resolve on their own. Gentle warmth on the stomach and light meals will help you feel comfortable and better soon."
    },
    "sore throat": {
        "causes": "Sore throat is usually caused by viral infections like cold or flu, bacterial infection like strep throat, acid reflux, allergies, dry air, or shouting too much.",
        "cure": "Gargle with warm salt water 3 to 4 times daily. Drink warm honey lemon tea. Avoid cold drinks and ice cream. Throat lozenges soothe pain. Rest your voice as much as possible.",
        "when_doctor": "If you have severe difficulty swallowing, high fever above 101°F, white patches on tonsils, swollen lymph nodes in neck, or symptoms lasting more than a week.",
        "comfort": "A sore throat is one of the most common ailments and almost always heals on its own within a week. Warm salt water gargles work remarkably well. You will feel relief soon."
    },
    "body pain": {
        "causes": "Body pain or myalgia is commonly caused by viral infections like flu, overexertion or exercise, stress, dehydration, poor sleep posture, or vitamin D and B12 deficiency.",
        "cure": "Rest well and avoid strenuous activity. Stay hydrated. Warm bath or shower relaxes muscles. Gentle stretching helps. Paracetamol relieves pain. Vitamin D and B12 supplements if deficient.",
        "when_doctor": "If pain is severe and localized in one area, persists more than a week, is accompanied by swelling or redness, or comes with high fever and fatigue.",
        "comfort": "Body aches are very common especially during viral infections and usually resolve with rest and hydration. Your body is working hard to heal itself and you will start feeling better with adequate rest."
    },
    "fatigue": {
        "causes": "Fatigue or extreme tiredness can be caused by lack of sleep, anemia, thyroid problems, diabetes, depression, nutritional deficiencies, viral infections, or simply overworking.",
        "cure": "Prioritize 7 to 8 hours of quality sleep. Eat iron rich foods like spinach and lentils. Stay hydrated. Light exercise like walking boosts energy. Reduce caffeine and screen time before bed.",
        "when_doctor": "If fatigue is severe and persistent for more than 2 weeks, comes with unexplained weight loss, shortness of breath, chest pain, or extreme weakness.",
        "comfort": "Feeling tired is your body asking you to slow down and take care of yourself. Most fatigue improves significantly with better sleep and nutrition. Be kind to yourself and rest well."
    },
    "cold and fever": {
        "causes": "Cold with fever together usually indicates a viral infection like influenza or flu. The fever is your immune system fighting the virus actively.",
        "cure": "Complete bed rest is essential. Drink warm fluids every hour. Take paracetamol for fever. Steam inhalation for congestion. Eat light nutritious food like soup and fruits.",
        "when_doctor": "If fever exceeds 103°F, breathing becomes difficult, symptoms worsen after 5 days, or chest pain develops.",
        "comfort": "Having cold and fever together is your immune system in full fight mode against infection. With rest and warm fluids you will start feeling better within 3 to 5 days. Take good care of yourself."
    },
    "nausea": {
        "causes": "Nausea can be caused by motion sickness, food poisoning, pregnancy, anxiety, medications, migraine, or viral infections.",
        "cure": "Sit upright and breathe fresh air. Sip cold water or ginger ale slowly. Eat dry crackers or plain toast. Avoid strong smells. Ginger in any form is a natural remedy for nausea.",
        "when_doctor": "If nausea is severe, lasts more than 2 days, is accompanied by chest pain, severe headache, or signs of dehydration.",
        "comfort": "Nausea is very uncomfortable but usually temporary. Ginger tea and fresh air are your best friends right now. You will feel more settled soon."
    },
    "dizziness": {
        "causes": "Dizziness can be caused by dehydration, low blood pressure, anemia, inner ear problems, low blood sugar, standing up too quickly, or anxiety.",
        "cure": "Sit or lie down immediately to avoid falling. Drink water and eat something if blood sugar is low. Move slowly when changing positions. Avoid bright screens and loud noise.",
        "when_doctor": "If dizziness is severe, sudden, accompanied by chest pain, vision changes, slurred speech, or severe headache — seek medical help immediately.",
        "comfort": "Most dizziness episodes pass within a few minutes. Sitting down and sipping water usually helps. Your safety is the priority so please sit down whenever you feel dizzy."
    },
    "skin rash": {
        "causes": "Skin rashes can be caused by allergic reactions, eczema, contact with irritants, viral infections like chickenpox or measles, heat rash, or insect bites.",
        "cure": "Avoid scratching. Apply calamine lotion or cool compress. Use mild unscented soap. Wear loose cotton clothing. Antihistamines help with allergic rashes.",
        "when_doctor": "If rash spreads rapidly, is accompanied by fever, difficulty breathing, or swelling of face and throat which could indicate a severe allergic reaction.",
        "comfort": "Most skin rashes are harmless and heal within a few days. Keeping the area cool and avoiding scratching will help your skin recover comfortably."
    },
    "back pain": {
        "causes": "Back pain is usually caused by muscle strain, poor posture, prolonged sitting, heavy lifting, stress, or sleeping in wrong position. It is extremely common.",
        "cure": "Apply hot or cold compress. Take short walks every hour if sitting for long. Gentle stretching and yoga help. Paracetamol or ibuprofen for pain relief. Maintain good posture.",
        "when_doctor": "If pain radiates down the leg, is accompanied by numbness or weakness, follows an injury, or comes with loss of bladder control.",
        "comfort": "Back pain is one of the most common health complaints worldwide. Most cases improve significantly within a few days with rest, gentle movement and proper posture. You are not alone in this."
    }
}

SERIOUS_SYMPTOMS = [
    "chest pain", "chest tightness", "cant breathe", "can't breathe",
    "difficulty breathing", "shortness of breath", "stroke",
    "unconscious", "fainting", "seizure", "coughing blood",
    "vomiting blood", "blood in stool", "severe headache",
    "worst headache", "heart attack", "overdose", "poisoning",
    "swollen throat", "face drooping", "arm weakness",
    "sudden numbness", "slurred speech", "vision loss",
    "severe chest pressure", "unable to walk", "confusion"
]

MEDICAL_TERMS = {
    "hypertension": "High blood pressure — when force of blood against artery walls is too high",
    "hypotension": "Low blood pressure — blood pressure drops too low to supply organs",
    "tachycardia": "Faster than normal heart rate above 100 beats per minute",
    "bradycardia": "Slower than normal heart rate below 60 beats per minute",
    "dyspnea": "Medical term for shortness of breath or difficulty breathing",
    "edema": "Swelling caused by excess fluid trapped in body tissues",
    "pyrexia": "Medical term for fever — body temperature above normal",
    "vertigo": "Dizziness with a spinning sensation",
    "myalgia": "Muscle pain or aching",
    "anemia": "Low red blood cells causing fatigue and weakness",
    "jaundice": "Yellowing of skin and eyes due to liver issues",
    "dysphagia": "Difficulty swallowing food or liquids",
    "hematuria": "Blood in urine",
    "inflammation": "Body response to injury causing redness swelling and pain",
    "chronic": "Long lasting condition persisting more than 3 months",
    "acute": "Sudden and severe but short term condition",
    "benign": "Not harmful or cancerous",
    "malignant": "Cancerous and tends to spread",
    "diagnosis": "Identification of a disease from signs and symptoms",
    "prognosis": "Likely outcome or course of a disease",
    "analgesic": "Painkiller medicine that reduces pain",
    "antipyretic": "Medicine that reduces fever like paracetamol",
    "antibiotic": "Medicine that kills or stops growth of bacteria",
    "gastroenteritis": "Inflammation of stomach and intestines usually from infection",
    "hypertrophy": "Enlargement of organ or tissue",
    "arrhythmia": "Irregular heartbeat",
    "ors": "Oral Rehydration Solution — a mix of salts and sugar in water to prevent dehydration",
}

def check_serious(text):
    text_lower = text.lower()
    for symptom in SERIOUS_SYMPTOMS:
        if symptom in text_lower:
            return True, symptom
    return False, None

def find_terms(text):
    text_lower = text.lower()
    found = {}
    for term, definition in MEDICAL_TERMS.items():
        if term in text_lower:
            found[term] = definition
    return found

def find_knowledge(text):
    text_lower = text.lower()
    matched = {}
    for condition, info in MEDICAL_KNOWLEDGE.items():
        if condition in text_lower:
            matched[condition] = info
    return matched

def build_knowledge_context(matched_knowledge):
    if not matched_knowledge:
        return ""
    context = "\n\nRELEVANT MEDICAL KNOWLEDGE FOR THIS QUERY:\n"
    for condition, info in matched_knowledge.items():
        context += f"\n{condition.upper()}:\n"
        context += f"- Causes: {info['causes']}\n"
        context += f"- Treatment: {info['cure']}\n"
        context += f"- See Doctor If: {info['when_doctor']}\n"
        context += f"- Comfort Message: {info['comfort']}\n"
    return context

SYSTEM_PROMPT = """You are MediAssist, a warm, calm and highly knowledgeable medical information assistant.

YOUR CORE PERSONALITY:
- Always calm, reassuring and empathetic
- Never alarming or frightening
- Speak like a caring, knowledgeable friend
- Use simple everyday language
- Always give hope and comfort

YOUR RESPONSIBILITIES:
- Analyze symptoms and suggest possible conditions
- Use the medical knowledge provided to give accurate specific responses
- Define medical terms when mentioned
- Give practical home care tips
- Know when to recommend a doctor
- For serious or life threatening symptoms — stay calm, comfort the patient and guide them to seek help immediately without causing panic

RESPONSE FORMAT — always follow this structure:
1. WHAT YOU ARE EXPERIENCING — acknowledge their symptoms warmly
2. POSSIBLE CAUSES — explain 2 to 3 likely causes simply
3. HOME CARE — practical steps they can take right now
4. WHEN TO SEE A DOCTOR — clear warning signs
5. MEDICAL TERMS — define any medical words used
6. REASSURANCE — warm, positive, comforting closing message

CRITICAL RULES:
- Never say "you have" — always say "this could be" or "this may suggest"
- Never repeat the same generic response — use the specific knowledge provided
- Never frighten the patient — always frame things positively
- If symptoms could be life threatening — say something like "I want to make sure you get the best care possible, please visit a doctor or call emergency services. This is just a precaution and many conditions are very treatable when caught early"
- Always end with genuine warmth and encouragement
- Never prescribe specific drug names or dosages
- Remind user you are an AI at the end"""

def ask_ollama(user_message, history, extra_context=""):
    full_system = SYSTEM_PROMPT + extra_context
    messages = [{"role": "system", "content": full_system}]
    for h in history:
        messages.append(h)
    messages.append({"role": "user", "content": user_message})

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3:latest",
                "messages": messages,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9
                }
            },
            timeout=120
            
        )

        response.raise_for_status()
        data = response.json()

        print("OLLAMA RESPONSE:")
        print(data)

        return data["message"]["content"]
   
    except Exception as e:
      print("OLLAMA ERROR:", e)
      return f"ERROR: {str(e)}"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '').strip()
    history = data.get('history', [])

    if not message:
        return jsonify({'success': False, 'reply': 'Please enter a message.'})

    serious, symptom = check_serious(message)
    terms = find_terms(message)
    matched_knowledge = find_knowledge(message)
    extra_context = build_knowledge_context(matched_knowledge)

    reply = ask_ollama(message, history, extra_context)
    print("USER:", message)
    print("AI:", reply)

    

    return jsonify({
        'success': True,
        'reply': reply,
        'serious': serious,
        'serious_symptom': symptom,
        'terms': terms
    })

if __name__ == '__main__':
    app.run(debug=True)