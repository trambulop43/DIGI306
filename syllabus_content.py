# This module contains the content for the DIGI306 Syllabus
# It separates the data from the application logic for better modularity.

instructor_profile = {
    "name": "Paul Domenic Trambulo",
    "title": "Instructor",
    "email": "pptrambulo@firstasia.edu.ph",
    "subject_code": "DIGI306",
    "subject_name": "Advanced 3D Animation and Scripting",
    "units": "3 Units",
    "hours": "5 Hours/Week",
    "schedule_lecture": "12:00 PM - 2:00 PM",
    "schedule_lab": "3:00 PM - 6:00 PM"
}

# The weeks are modulated here.
syllabus_weeks = [
    {
        "id": "week1",
        "week": "Week 1",
        "title": "Course Orientation",
        "topics": [
            "Program and Course Outcomes",
            "Course expectations and assessments"
        ],
        "activity": "Small Group Discussion: Team-based explorations",
        "icon": "info",
        "status": "active"
    },
    {
        "id": "week2",
        "week": "Week 2",
        "title": "Python Basics: Syntax & Variables",
        "topics": [
            "Setting up the Environment",
            "Variables & Data Types",
            "Basic Operators (+, -, *, /)"
        ],
        "activity": "Create a 'Character Stats' script using variables",
        "icon": "code",
        "status": "active"
    },
    {
        "id": "week3",
        "week": "Week 3",
        "title": "Python Control Flow & Logic",
        "topics": [
            "Conditionals (If/Else)",
            "Looping Structures (For/While)",
            "Writing Functions"
        ],
        "activity": "Logic Gates & Automation Loops",
        "icon": "code-branch",
        "status": "upcoming"
    },
    {
        "id": "week4",
        "week": "Week 4",
        "title": "Mastering Python Data Structures",
        "topics": [
            "Lists and Tuples",
            "Dictionaries",
            "Use cases in animation data"
        ],
        "activity": "Script to manage character animation data",
        "icon": "database",
        "status": "locked"
    },
    {
        "id": "week5",
        "week": "Week 5",
        "title": "PRELIMINARY EXAMINATION",
        "topics": ["Coverage: Weeks 1-4"],
        "activity": "Written and Practical Assessment",
        "icon": "edit",
        "status": "locked"
    },
    {
        "id": "week6",
        "week": "Week 6",
        "title": "Python API in 3D Software (Blender)",
        "topics": [
            "Python API Overview",
            "bpy module basics",
            "Manipulating objects and scenes"
        ],
        "activity": "Script to automate camera movement",
        "icon": "cube",
        "status": "locked"
    },
    {
        "id": "week7",
        "week": "Week 7",
        "title": "Automating Animation Tasks",
        "topics": [
            "Scripting for Modeling",
            "Rigging automation",
            "Skinning automation"
        ],
        "activity": "Automate a rigging or skinning task",
        "icon": "tools",
        "status": "locked"
    },
    {
        "id": "week8",
        "week": "Week 8",
        "title": "Advanced Automation Pipelines",
        "topics": [
            "Batch processing",
            "File management automation",
            "Asset management scripts"
        ],
        "activity": "Implement a batch rendering pipeline",
        "icon": "layer-group",
        "status": "locked"
    },
    {
        "id": "week9",
        "week": "Week 9",
        "title": "Procedural Animation Concepts",
        "topics": [
            "Procedural generation principles",
            "Noise functions",
            "Math for organic motion"
        ],
        "activity": "Generate procedural terrain using noise",
        "icon": "wind",
        "status": "locked"
    },
    {
        "id": "week10",
        "week": "Week 10",
        "title": "Dynamic Procedural Animations",
        "topics": [
            "Particle Systems scripting",
            "Fluid and Cloth simulation control",
            "Dynamic effects"
        ],
        "activity": "Develop a procedural animation for a scene",
        "icon": "water",
        "status": "locked"
    },
    {
        "id": "week11",
        "week": "Week 11",
        "title": "MIDTERM EXAMINATION",
        "topics": ["Coverage: Weeks 6-10"],
        "activity": "Written and Practical Assessment",
        "icon": "edit",
        "status": "locked"
    },
    {
        "id": "week12",
        "week": "Week 12",
        "title": "Animation Data Manipulation",
        "topics": [
            "F-Curves and Keyframes",
            "Analyzing animation data structures",
            "Editing curves via script"
        ],
        "activity": "Script to analyze and clean animation curves",
        "icon": "chart-line",
        "status": "locked"
    },
    {
        "id": "week13",
        "week": "Week 13-18",
        "title": "Final Project Development",
        "topics": [
            "Project planning and pipeline setup",
            "Production phase",
            "Showcase preparation"
        ],
        "activity": "Final Project Presentation & Defense",
        "icon": "award",
        "status": "locked"
    }
]