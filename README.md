# Course Recommender System

A Flask-based web application that recommends similar Coursera courses based on a user-selected course. The app uses precomputed similarity scores and course metadata to return a short list of related course recommendations through a simple browser interface.

## Features

- Search Coursera courses with browser suggestions
- Get up to 6 similar course recommendations
- Friendly validation when a course is not found
- Lightweight Flask app with a simple HTML frontend
- Uses preprocessed `.pkl` files for fast recommendation results

## Project Demo Flow

1. Open the web app in your browser
2. Start typing a course name
3. Select or enter a course from the suggestion list
4. Submit the form
5. View recommended related courses

## Tech Stack

- Python
- Flask
- Pandas
- HTML

## Project Structure

```text
.
|-- app.py
|-- Coursera.csv
|-- courses.pkl
|-- course_list.pkl
|-- similarity.pkl
|-- FIRSTSTEP.ipynb
`-- templates/
    `-- index.html
```

## How It Works

- `courses.pkl` stores the processed course dataset
- `similarity.pkl` stores similarity scores between courses
- The user submits a course name from the UI
- The backend looks for the first matching course
- The app sorts similarity scores and returns the top recommendations

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Subue/Course-Recommender-System-.git
cd Course-Recommender-System-
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Requirements

- Python 3.9 or newer recommended
- Flask
- Pandas

## Notes

- `similarity.pkl` is a large file and is required for recommendations
- The application currently uses a simple HTML template without advanced styling
- The recommendation logic returns the first matching course when multiple titles match the search text

## Future Improvements

- Improve the frontend design and responsiveness
- Add exact-match prioritization and better search quality
- Show course metadata such as rating, level, and platform
- Deploy the application on Render, Railway, or Heroku alternatives
- Add unit tests and input validation improvements

## Author

Maintained in this repository: [Subue](https://github.com/Subue)
