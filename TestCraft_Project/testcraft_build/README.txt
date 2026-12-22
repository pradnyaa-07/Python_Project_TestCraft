TESTCRAFT - AI QUESTION GENERATOR

1. Extract this ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal in that folder.
4. Create a virtual environment (recommended):
   python -m venv venv
   venv\Scripts\activate        (Windows PowerShell)
5. Install libraries:
   pip install -r requirements.txt
6. Create the first admin account:
   python create_admin.py
7. Run the project:
   streamlit run app.py
8. Open the local URL shown in the terminal (usually http://localhost:8501).

HOW TO USE
- Admin: sign in with the account created in step 6. Create Faculty and Student accounts.
- Faculty: sign in with a Faculty account, upload a text-based PDF, choose a question type, generate, then publish each question.
- Student: sign in with a Student account. MCQ choices appear as selectable radio options. Students can check their selected answer.

MCQ OPTIONS FIX
- New options are saved as JSON, not Python string representations.
- Student page decodes options before displaying them.
- Existing options saved by the older version as Python lists are also supported.

NOTES
- The app uses Python + Streamlit. The visual theme uses HTML/CSS and a small JavaScript clock in the branded header. Streamlit handles secure login and interactive form controls.
- PDF extraction works with selectable text. Scanned/image-only PDFs need OCR before upload.
- Keep questions.db in this folder; it stores accounts and questions.
- Do not share your admin password or database file publicly.
