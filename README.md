# 📝 LinkedIn Post Generator

An AI-powered LinkedIn Post Generator that creates personalized, ready-to-post LinkedIn content based on the selected topic, post length, and language.

The application uses **Few-Shot Learning and Large Language Models (LLMs)** to generate posts that follow the style and patterns of existing posts.

---

## 🚀 Features

- ✨ Generate AI-powered LinkedIn posts
- 📌 Select a specific topic
- 📏 Choose post length:
  - Short
  - Medium
  - Long
- 🌐 Choose language:
  - English
  - Hinglish
- 🔁 Regenerate posts with the same settings
- ✏️ Edit generated posts before publishing
- 📊 View word and line count
- ⬇️ Download posts as `.txt`
- 📋 Easily copy generated posts
- 🕘 Maintain generated post history
- 🎨 Clean light-blue and dark-blue Streamlit UI

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Framework
- Streamlit

### AI / NLP
- Large Language Models (LLMs)
- Few-Shot Learning
- Prompt Engineering

### Libraries
- Streamlit
- Python-dotenv
- JSON

---

## 📂 Project Structure

```text
Linkedin_post_genrator/
│
├── data/
│   ├── raw_posts.json
│   └── processed_posts.json
│
├── main.py
├── few_shot.py
├── llm_helper.py
├── post_generator.py
├── preprocess.py
│
├── .gitignore
├── requirements.txt
└── README.md
```
How it works??
User selects topic
        ↓
Selects post length
        ↓
Selects language
        ↓
Few-Shot examples are retrieved
        ↓
Prompt is generated
        ↓
LLM generates LinkedIn post
        ↓
Post displayed in Streamlit
        ↓
User can edit / copy / download

uture Improvements

Some planned improvements include:

🤖 Support for multiple LLM providers
🎯 Improved personalization based on user writing style
📈 LinkedIn engagement prediction
🧠 Sentiment and tone analysis
#️⃣ Automatic hashtag generation
🖼️ AI-generated post images
💾 Database-based post history
👤 User authentication
☁️ Deployment using Streamlit Cloud

Dipti Mahato

Computer Science Engineering Student

Interested in:

Data Analytics
Artificial Intelligence
Machine Learning
Generative AI
Software Development

## 🙏 Credits & Acknowledgements

This project was developed with reference to the **Codebasics** YouTube tutorial on building an AI-powered LinkedIn Post Generator.

### 📺 Learning Reference
- **YouTube Channel:** Codebasics
- **Reference:** Codebasics LinkedIn Post Generator tutorial

The tutorial provided the foundation for understanding the project architecture, few-shot learning approach, and LLM-based post generation.

### 🚀 My Contributions & Improvements

Building on the tutorial, I extended and customized the project by:

- 📚 Added multiple additional datasets for generating more diverse posts
- 🎨 Redesigned the UI with a custom light-blue and dark-blue theme
- 📌 Added multiple topic options
- 📏 Added Short, Medium, and Long post-length options
- 🌐 Added English and Hinglish language options
- 🔁 Added post regeneration functionality
- 🕘 Added post history to keep track of previously generated posts
- ✏️ Added an editable generated-post section
- 📊 Added word and line count
- ⬇️ Added `.txt` download functionality
- 📋 Added easy copy functionality
- 🎨 Improved the overall user experience and interface

This project was created as a learning and portfolio project, with additional features and customizations implemented beyond the original tutorial.

APPLICATION:
<img width="1748" height="803" alt="image" src="https://github.com/user-attachments/assets/cb758ff5-e10c-4b87-8954-3ac336badbd5" />
<img width="1687" height="809" alt="image" src="https://github.com/user-attachments/assets/b0f3c807-84cb-43c1-87c4-771e972a774b" />


