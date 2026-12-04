
import pandas as pd
import re

# Sample study materials
data = [
    {
        "Topic": "Python",
        "Concept": "Variables",
        "Explanation": "Variables are used to store data values in Python.",
        "Keywords": "python variables data storage",
        "Quiz_Question": "What is a variable?",
        "Difficulty": "Easy",
        "Answer": "A variable is a name used to store a value."
    },
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Machine Learning",
        "Explanation": "Machine Learning allows computers to learn from data.",
        "Keywords": "AI machine learning data training",
        "Quiz_Question": "What is Machine Learning?",
        "Difficulty": "Medium",
        "Answer": "It is a method that helps computers learn from data."
    },
    {
        "Topic": "Data Science",
        "Concept": "Data Visualization",
        "Explanation": "Data Visualization represents data using charts and graphs.",
        "Keywords": "data visualization charts graphs",
        "Quiz_Question": "What is Data Visualization?",
        "Difficulty": "Easy",
        "Answer": "It is the graphical representation of data."
    },
    {
        "Topic": "Python",
        "Concept": "Functions",
        "Explanation": "Functions are reusable blocks of code.",
        "Keywords": "python functions reusable code",
        "Quiz_Question": "What is a function?",
        "Difficulty": "Easy",
        "Answer": "A function is a reusable block of code."
    },
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Deep Learning",
        "Explanation": "Deep Learning uses neural networks to learn complex patterns.",
        "Keywords": "AI deep learning neural networks",
        "Quiz_Question": "What is Deep Learning?",
        "Difficulty": "Medium",
        "Answer": "It is a type of machine learning using neural networks."
    }
]

df = pd.DataFrame(data)


# Convert text into words
def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))


# Find matching study material
def retrieve_material(query):
    query_words = tokenize(query)
    scores = []

    for _, row in df.iterrows():
        searchable_text = " ".join([
            row["Topic"],
            row["Concept"],
            row["Explanation"],
            row["Keywords"]
        ])

        material_words = tokenize(searchable_text)

        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    best_index = scores.index(max(scores))

    if scores[best_index] == 0:
        return None, 0

    return df.iloc[best_index], scores[best_index]


# Study assistant
def study_assistant(query):
    material, score = retrieve_material(query)

    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])


# Main program
print("Available concepts:", ", ".join(df["Concept"].tolist()))

query = input("\nEnter a topic or concept to study: ")

study_assistant(query)

print("\nStudy assistant session completed.")
print("Note: Matching is based on keyword overlap, not a live Generative AI model.")
