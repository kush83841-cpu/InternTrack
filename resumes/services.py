import re

import pymupdf


KNOWN_SKILLS = {
    'Python': ['python'],
    'Django': ['django'],
    'Flask': ['flask'],
    'JavaScript': ['javascript', 'js'],
    'HTML': ['html', 'html5'],
    'CSS': ['css', 'css3'],
    'Bootstrap': ['bootstrap'],
    'React': ['react', 'react.js', 'reactjs'],
    'Node.js': ['node.js', 'nodejs', 'node'],
    'Java': ['java'],
    'C': ['c programming', 'c language'],
    'C++': ['c++'],
    'C#': ['c#'],
    'SQL': ['sql'],
    'MySQL': ['mysql'],
    'PostgreSQL': ['postgresql', 'postgres'],
    'SQLite': ['sqlite'],
    'MongoDB': ['mongodb', 'mongo'],
    'Git': ['git'],
    'GitHub': ['github'],
    'Excel': ['excel', 'microsoft excel'],
    'Data Visualisation': ['data visualisation', 'data visualization'],
    'Power BI': ['power bi'],
    'Tableau': ['tableau'],
    'Machine Learning': ['machine learning'],
    'REST API': ['rest api', 'restful api'],
    'WordPress': ['wordpress'],
    'Figma': ['figma'],
    'Linux': ['linux'],
}


def extract_text_from_pdf(uploaded_file):
    uploaded_file.seek(0)
    pdf_bytes = uploaded_file.read()

    document = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    try:
        pages = [page.get_text() for page in document]
    finally:
        document.close()

    return '\n'.join(pages).strip()


def extract_skills(text):
    lowered_text = text.lower()
    found_skills = []

    for skill_name, aliases in KNOWN_SKILLS.items():
        for alias in aliases:
            pattern = (
                r'(?<![\w+#.])'
                + re.escape(alias)
                + r'(?![\w+#])'
            )
            if re.search(pattern, lowered_text):
                found_skills.append(skill_name)
                break

    return found_skills