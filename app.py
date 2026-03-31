from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load pickle files
courses_list = pickle.load(open('courses.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Recommendation function
def recommend(course):
    matches = courses_list[
        courses_list['course_name'].str.contains(course, case=False, na=False)
    ]

    if matches.empty:
        return []

    index = matches.index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_course_names = []

    for i in distances[1:7]:
        recommended_course_names.append(courses_list.iloc[i[0]].course_name)

    return recommended_course_names


@app.route('/', methods=['GET', 'POST'])
def home():
    recommended_courses = []
    error = ""

    if request.method == 'POST':
        selected_course = request.form['course']
        recommended_courses = recommend(selected_course)

        if not recommended_courses:
            error = "Course not found. Please select from suggestion list."

    course_list = courses_list['course_name'].values

    return render_template(
        'index.html',
        course_list=course_list,
        recommended_courses=recommended_courses,
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True)