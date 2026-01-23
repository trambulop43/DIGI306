# from flask import Flask, render_template, abort, url_for
# from syllabus_content import instructor_profile, syllabus_weeks

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return render_template(
#         'index.html', 
#         profile=instructor_profile, 
#         syllabus=syllabus_weeks
#     )

# @app.route('/week/<week_id>')
# def week_detail(week_id):
#     # 1. Verify the week exists in our data list
#     week_data = next((item for item in syllabus_weeks if item['id'] == week_id), None)
    
#     if week_data is None:
#         abort(404) # 404 if user types a wrong URL
        
#     # 2. Calculate Navigation (Previous / Next IDs)
#     current_index = syllabus_weeks.index(week_data)
    
#     prev_id = None
#     if current_index > 0:
#         prev_id = syllabus_weeks[current_index - 1]['id']

#     next_id = None
#     if current_index < len(syllabus_weeks) - 1:
#         next_id = syllabus_weeks[current_index + 1]['id']

#     # 3. Load the SPECIFIC unique file for this week
#     # If week_id is "week1", it looks for "templates/week1.html"
#     template_name = f"{week_id}.html"

#     try:
#         return render_template(
#             template_name, 
#             week=week_data,     # Pass current week info
#             prev_id=prev_id,    # Pass ID for "Back" button
#             next_id=next_id,    # Pass ID for "Next" button
#             syllabus=syllabus_weeks # Pass full syllabus for overview sections
#         )
#     except:
#         return f"Error: You haven't created the file 'templates/{template_name}' yet!", 404

# if __name__ == '__main__':
#     app.run(debug=True)



# from flask import Flask, render_template, abort, url_for
# from syllabus_content import instructor_profile, syllabus_weeks

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return render_template(
#         'index.html', 
#         profile=instructor_profile, 
#         syllabus=syllabus_weeks
#     )

# @app.route('/week/<week_id>')
# def week_detail(week_id):
#     # 1. Verify the week exists in our data list
#     week_data = next((item for item in syllabus_weeks if item['id'] == week_id), None)
    
#     if week_data is None:
#         abort(404) # 404 if user types a wrong URL
        
#     # 2. Calculate Navigation (Previous / Next IDs)
#     current_index = syllabus_weeks.index(week_data)
    
#     prev_id = None
#     if current_index > 0:
#         prev_id = syllabus_weeks[current_index - 1]['id']

#     next_id = None
#     if current_index < len(syllabus_weeks) - 1:
#         next_id = syllabus_weeks[current_index + 1]['id']

#     # 3. Load the SPECIFIC unique file for this week
#     template_name = f"{week_id}.html"

#     try:
#         return render_template(
#             template_name, 
#             week=week_data,     # Pass current week info
#             prev_id=prev_id,    # Pass ID for "Back" button
#             next_id=next_id,    # Pass ID for "Next" button
#             syllabus=syllabus_weeks # Pass full syllabus for overview sections
#         )
#     except:
#         return f"Error: You haven't created the file 'templates/{template_name}' yet!", 404

# # --- NEW ROUTE FOR QUIZ ---
# @app.route('/quiz')
# def quiz():
#     return render_template('css_quiz.html')

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, abort, url_for
from syllabus_content import instructor_profile, syllabus_weeks

app = Flask(__name__)

@app.route('/')
def home():
    return render_template(
        'index.html', 
        profile=instructor_profile, 
        syllabus=syllabus_weeks
    )

@app.route('/week/<week_id>')
def week_detail(week_id):
    # 1. Verify the week exists in our data list
    week_data = next((item for item in syllabus_weeks if item['id'] == week_id), None)
    
    if week_data is None:
        abort(404) # 404 if user types a wrong URL
        
    # 2. Calculate Navigation (Previous / Next IDs)
    current_index = syllabus_weeks.index(week_data)
    
    prev_id = None
    if current_index > 0:
        prev_id = syllabus_weeks[current_index - 1]['id']

    next_id = None
    if current_index < len(syllabus_weeks) - 1:
        next_id = syllabus_weeks[current_index + 1]['id']

    # 3. Load the SPECIFIC unique file for this week
    template_name = f"{week_id}.html"

    try:
        return render_template(
            template_name, 
            week=week_data,     # Pass current week info
            prev_id=prev_id,    # Pass ID for "Back" button
            next_id=next_id,    # Pass ID for "Next" button
            syllabus=syllabus_weeks # Pass full syllabus for overview sections
        )
    except:
        return f"Error: You haven't created the file 'templates/{template_name}' yet!", 404

# --- NEW ROUTE FOR QUIZ ---
@app.route('/quiz')
def quiz():
    return render_template('css_quiz.html')

if __name__ == '__main__':
    app.run(debug=True)