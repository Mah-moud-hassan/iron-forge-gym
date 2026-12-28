"""IRON FORGE — Gym website (Flask).

Three pages:
    /           Home: gym name, slogan, links to Classes and Trainers
    /classes    4 classes with their days and times
    /trainers   3 trainers with their specialties

Run:  python app.py   then open http://127.0.0.1:5003
Port 5003 is used so it never clashes with other course projects.
"""

from flask import Flask, render_template

app = Flask(__name__)

GYM_NAME = "IRON FORGE"
SLOGAN = "Forge Your Strength"

CLASSES = [
    {
        "name": "Strength Training",
        "days": "Saturday · Monday · Wednesday",
        "time": "6:00 PM – 7:30 PM",
        "level": "All levels",
        "description": "Build raw power with barbells, dumbbells and progressive overload coaching.",
    },
    {
        "name": "Cardio Blast",
        "days": "Every day",
        "time": "7:00 AM – 8:00 AM",
        "level": "Beginner friendly",
        "description": "High-energy intervals that torch calories and boost endurance fast.",
    },
    {
        "name": "Yoga Flow",
        "days": "Monday · Wednesday · Friday",
        "time": "9:00 AM – 10:00 AM",
        "level": "All levels",
        "description": "Mobility, balance and breathing work to recover and move better.",
    },
    {
        "name": "Boxing Conditioning",
        "days": "Sunday · Tuesday · Thursday",
        "time": "8:00 PM – 9:30 PM",
        "level": "Intermediate",
        "description": "Footwork, pad work and fight conditioning with real boxing drills.",
    },
]

TRAINERS = [
    {
        "name": "Karim Adel",
        "specialty": "Strength & Powerlifting Coach",
        "initials": "KA",
        "bio": "10 years coaching lifters from first squat to competition platform.",
    },
    {
        "name": "Sara Nabil",
        "specialty": "Yoga & Mobility Instructor",
        "initials": "SN",
        "bio": "Certified yoga instructor focused on flexibility, posture and recovery.",
    },
    {
        "name": "Omar Fathy",
        "specialty": "Boxing & Conditioning Coach",
        "initials": "OF",
        "bio": "Former amateur boxer turning footwork and conditioning into results.",
    },
]


@app.route("/")
def home():
    return render_template("home.html", gym_name=GYM_NAME, slogan=SLOGAN, page="home")


@app.route("/classes")
def classes():
    return render_template(
        "classes.html", gym_name=GYM_NAME, classes=CLASSES, page="classes"
    )


@app.route("/trainers")
def trainers():
    return render_template(
        "trainers.html", gym_name=GYM_NAME, trainers=TRAINERS, page="trainers"
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003, debug=True)
