def generate_suggestions(missing_skills, score):

    suggestions = []

    if score >= 80:
        suggestions.append("Excellent resume! Your profile matches the job requirements very well.")

    elif score >= 60:
        suggestions.append("Good resume. Adding a few missing skills can improve your chances.")

    else:
        suggestions.append("Your resume needs improvement to match the job requirements.")

    # Suggestions based on missing skills
    for skill in missing_skills:

        if skill == "git":
            suggestions.append("Learn Git and GitHub for version control.")

        elif skill == "sql":
            suggestions.append("Improve your SQL and database management skills.")

        elif skill == "python":
            suggestions.append("Practice Python programming through projects.")

        elif skill == "reactjs":
            suggestions.append("Build ReactJS projects to strengthen your frontend skills.")

        elif skill == "javascript":
            suggestions.append("Improve your JavaScript concepts and DOM manipulation.")

        elif skill == "html":
            suggestions.append("Strengthen your HTML fundamentals.")

        elif skill == "css":
            suggestions.append("Improve your CSS and responsive web design skills.")

        elif skill == "nodejs":
            suggestions.append("Learn backend development using Node.js.")

        elif skill == "mysql":
            suggestions.append("Practice MySQL queries and database design.")

    suggestions.append("Keep your resume updated with your latest projects and certifications.")
    suggestions.append("Add your LinkedIn profile and GitHub profile if available.")

    return suggestions