import re

def extract_keywords(text):
    common_skills = [
        'python', 'django', 'sql', 'rest', 'api',
        'html', 'css', 'javascript', 'git', 'oop'
    ]
    text = text.lower()
    return [skill for skill in common_skills if skill in text]
