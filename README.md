# 🎭 AI Tone Analyzer

AI Tone Analyzer is a web application built using **Python**, **Streamlit**, and the **OpenAI API** that analyzes the emotional tone and sentiment of text. It helps users understand how their writing may be perceived by identifying the overall tone, sentiment, confidence score, and providing suggestions for improvement.

This tool is useful for reviewing emails, business communication, blog posts, customer messages, and social media content before publishing or sending.

---

# 🚀 Features

* AI-powered tone detection
* Sentiment analysis
* Confidence score estimation
* Clear explanation of detected tone
* Suggestions to improve writing
* Clean and responsive Streamlit interface

---

# 📂 Project Structure

```text
ai-tone-analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── src/
│   ├── generator.py
│   └── prompts.py
│
└── screenshots/
    └── demo.png
```

---

# 🛠️ Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

---

# 📋 Prerequisites

Before running the application, ensure you have:

* Python 3.9 or above
* OpenAI API Key
* Git (optional)

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/summykumari567/ai-tone-analyzer.git

cd ai-tone-analyzer
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

---

# 💻 How to Use

1. Paste or type any text into the input box.
2. Click **Analyze Tone**.
3. Review the AI-generated tone analysis.
4. Use the suggestions to improve your writing if needed.

---

# 📌 Example Input

```text
I appreciate your hard work on this project. However, I believe a few improvements could make the final result even better.
```

---

# 📌 Example Output

```text
Overall Tone:
Professional and Constructive

Sentiment:
Positive

Confidence Score:
96%

Explanation:
The text expresses appreciation while offering constructive feedback in a respectful manner.

Suggestions:
Maintain the positive opening and provide specific examples for the suggested improvements.
```

---

# 📸 Screenshot

Save your application screenshot in:

```text
screenshots/demo.png
```

Display it in the README using:

```markdown
![Application Screenshot](screenshots/demo.png)
```

---

# 🔮 Future Enhancements

* Emotion detection
* Formality score
* Toxicity detection
* Multi-language support
* Export analysis as PDF
* Copy results with one click
* Writing style recommendations

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

# 👩‍💻 Author

**Summy Kumari**

GitHub: https://github.com/summykumari567

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub. Your support helps improve future AI projects.
