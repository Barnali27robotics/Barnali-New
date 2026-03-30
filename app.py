from flask import Flask, render_template, request
import spacy

app = Flask(__name__)

nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):
    doc = nlp(text)
    return list(set([token.text for token in doc if token.pos_ in ["NOUN", "PROPN"]]))

@app.route('/')
def home():
    return render_template('index.html')

print()
@app.route('/generate', methods=['POST'])
def generate():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    objective = request.form['objective']
    skills = request.form['skills']
    projects = request.form['projects']
    education = request.form['education']
    achievements = request.form['achievements']
    languages = request.form['languages']
    hobbies = request.form['hobbies']

    skill_keywords = extract_keywords(skills)
    project_keywords = extract_keywords(projects)

    summary = f"{name} is a motivated student skilled in {', '.join(skill_keywords)} with experience in {', '.join(project_keywords)}."

    return render_template('result.html',
        name=name,
        email=email,
        phone=phone,
        objective=objective,
        skills=skill_keywords,
        projects=projects,
        education=education,
        achievements=achievements,
        languages=languages,
        hobbies=hobbies,
        summary=summary
    )

if __name__ == '__main__':
    app.run(debug=True)