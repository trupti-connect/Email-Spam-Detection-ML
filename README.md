# 📧 Email Spam Detection | Machine Learning & NLP

<div align="center">

![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=25&pause=1000&color=00C9A7&center=true&vCenter=true&width=650&lines=Email+Spam+Detection+using+ML;Detect+Spam+%26+Ham+Messages;Powered+by+Python+%7C+NLP+%7C+Streamlit)

<br>

[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/Machine-Learning-orange?style=for-the-badge)](https://scikit-learn.org/)
[![NLP](https://img.shields.io/badge/NLP-Text%20Processing-green?style=for-the-badge)](https://en.wikipedia.org/wiki/Natural_language_processing)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github)](https://github.com/trupti-connect/Email-Spam-Detection-ML)

**An intelligent Machine Learning application that detects unwanted spam messages using Natural Language Processing (NLP) and Multinomial Naive Bayes.**

</div>

---

## 📌 About The Project

Email Spam Detection is a Machine Learning and Natural Language Processing project designed to automatically classify messages into two categories:

- 🚨 **Spam:** Unwanted, promotional, fraudulent, or suspicious messages.
- ✅ **Ham:** Genuine and legitimate messages.

The project uses text preprocessing, TF-IDF feature extraction, and a Multinomial Naive Bayes classifier to identify spam patterns and predict message categories.

It also includes a Streamlit interface where users can enter a message and receive an instant prediction.

## ✨ Key Features

- 📩 **Spam Classification:** Identifies spam and legitimate messages.
- 🧹 **Text Preprocessing:** Cleans text using regular expressions.
- 🔍 **TF-IDF Vectorization:** Converts text into numerical features.
- 🤖 **Machine Learning:** Uses Multinomial Naive Bayes.
- ⚡ **Instant Prediction:** Classifies user-input messages.
- 🖥️ **Interactive UI:** Built with Streamlit.
- 💾 **Model Persistence:** Saves and loads the trained model using Joblib.

## 🛠️ Tech Stack

| Technology | Application |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Classification algorithm |
| Regex | Text cleaning |
| Joblib | Model serialization |
| Streamlit | Interactive web application |
| Jupyter Notebook | Model development |

## 🧠 Machine Learning Workflow

```mermaid
flowchart TD
    A["📂 Dataset: spam.csv"] --> B["🧹 Text Preprocessing"]
    B --> C["🔍 TF-IDF Vectorization"]
    C --> D["🤖 Multinomial Naive Bayes"]
    D --> E["📊 Model Evaluation"]
    E --> F["💾 Save Model & Vectorizer"]
    F --> G["🖥️ Streamlit Application"]
    G --> H["✉️ User Enters Message"]
    H --> I["⚡ Spam / Ham Prediction"]

    classDef start fill:#d1fae5,stroke:#059669,color:#064e3b
    classDef process fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef result fill:#fef3c7,stroke:#d97706,color:#78350f

    class A start
    class B,C,D,E,F process
    class G,H,I result
```

## 📂 Project Structure

```text
Email-Spam-Detection-ML/
│
├── 📁 .streamlit/       # Streamlit configuration (if present)
│
├── 📓 app.ipynb         # Model development and training
│
├── 🐍 app.py            # Streamlit web application
│
├── 📊 spam.csv          # Email/message dataset
│
├── 🤖 model.pkl         # Trained ML model
│
├── 🔠 vectorizer.pkl    # TF-IDF vectorizer
│
├── 📄 requirements.txt  # Project dependencies
│
├── 📜 LICENSE           # License information
│
└── 📘 README.md         # Project documentation
```

## ⚙️ How It Works

**1. Data Collection**

The spam dataset is loaded using Pandas and contains labeled messages.

**2. Text Preprocessing**

- Convert text into lowercase.
- Remove unnecessary characters.
- Clean unwanted symbols and spaces.
- Prepare text for feature extraction.

**3. Feature Extraction**

TF-IDF (Term Frequency–Inverse Document Frequency) converts text messages into numerical representations that the machine learning algorithm can understand.

**4. Model Training**

Multinomial Naive Bayes learns patterns from the processed text and identifies spam and legitimate messages.

**5. Model Saving**

The trained model and TF-IDF vectorizer are saved using Joblib for future predictions.

**6. Prediction**

The Streamlit application accepts a message, processes the text, and displays the classification result.

## 📊 Model Evaluation

The model can be evaluated using the following performance metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Overall correct predictions |
| Precision | Correct spam predictions |
| Recall | Ability to identify spam messages |
| F1-Score | Balance between precision and recall |
| Confusion Matrix | Visualizes correct and incorrect classifications |

*Actual evaluation scores can be added here after running the notebook.*

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/trupti-connect/Email-Spam-Detection-ML.git
```

### 2. Navigate to the Project Folder

```bash
cd Email-Spam-Detection-ML
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```

### 6. Open the Application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open it in your browser and start testing messages!

## 💻 Example Predictions

| Input Message | Expected Classification |
|---|---|
| Congratulations! You won a free lottery. Claim now! | 🚨 Spam |
| Hey, are we meeting tomorrow? | ✅ Ham |
| Click here to claim your free cash prize. | 🚨 Spam |
| Please send me the project report. | ✅ Ham |

*These are illustrative examples, not measured model outputs.*

## 🔮 Future Enhancements

- [ ] Improve model performance through algorithm comparison.
- [ ] Add message confidence scores.
- [ ] Develop a more advanced interactive dashboard.
- [ ] Deploy the application online.
- [ ] Extend classification to phishing email detection.
- [ ] Explore deep learning and advanced NLP techniques.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Machine Learning classification.
- Natural Language Processing.
- Text preprocessing and feature engineering.
- TF-IDF vectorization.
- Multinomial Naive Bayes.
- Model training and evaluation.
- Model serialization using Joblib.
- Building interactive applications using Streamlit.

## 👩‍💻 Author

<div align="center">

### Trupti Choure

**Aspiring AI/ML Engineer | Data Analyst**

[![GitHub](https://img.shields.io/badge/GitHub-trupti--connect-black?style=for-the-badge&logo=github)](https://github.com/trupti-connect)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Trupti_Choure-blue?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/trupti-choure-7466aa402)

</div>

---

<div align="center">

### ⭐ Support This Project

If you find this project useful, please consider giving it a ⭐ on GitHub!

**Built with ❤️ using Python, Machine Learning & NLP**

</div>
