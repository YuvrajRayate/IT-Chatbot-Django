# CodingBit AI Support Bot 🤖

A professional, intelligent chatbot built for **CodingBit IT Solutions (Nashik)**. This assistant uses a hybrid AI approach to handle customer inquiries regarding IT services, SEO, and company details with high accuracy and speed.

## 🚀 Key Features

* **Hybrid AI Engine**: Uses `ChatterBot` for instant local database retrieval and **Groq (Llama 3.3-70B)** for advanced technical explanations.
* **Detailed One-Liners**: Specifically programmed to deliver information-dense, one-sentence responses to keep the conversation concise.
* **Domain Gatekeeper**: Intelligent filtering to ensure the bot stays focused on IT and service-related topics.
* **Security First**: Fully integrated with `.env` environment variables to keep API credentials secure and out of the public codebase.
* **Automated Learning**: The bot automatically saves new, high-quality answers to its local `db.sqlite3` to improve over time.

## 🛠️ Tech Stack

* **Backend**: Django (Python 3.8+)
* **AI Integration**: Groq Cloud API, OpenAI SDK, ChatterBot
* **Environment**: Python-dotenv
* **Frontend**: HTML5, CSS3 (Bootstrap 5), JavaScript (AJAX)
* **Database**: SQLite

## 📋 IT Services Covered
This bot represents the full service catalog of **CodingBit IT Solutions**:
* **SEO (Search Engine Optimization)**: Comprehensive ranking and digital growth strategies.
* **Software Development**: Custom Web and Mobile App (Android/iOS) development.
* **Design**: UI/UX Design and Branding.
* **IT Consulting**: Full-scale technical consulting and system maintenance.

## 🔧 Installation & Local Setup

1.  **Clone the Repository**:
    ```bash
    git clone [https://github.com/YuvrajRayate/IT-Chatbot-Django.git](https://github.com/YuvrajRayate/IT-Chatbot-Django.git)
    cd IT-Chatbot-Django
    ```

2.  **Set Up Virtual Environment**:
    ```bash
    python -m venv myworld
    # Windows:
    myworld\Scripts\activate
    # Linux/Mac:
    source myworld/bin/activate
    ```

3.  **Install Requirements**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    Create a `.env` file in the root directory:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    ```

5.  **Run Migrations & Start Server**:
    ```bash
    python manage.py migrate
    python manage.py runserver
    ```

## 📍 Company Details
* **Location**: Near Sahyadri Hospital, Hirve Nagar, Dr. Homi Bhabha Nagar, Nashik, Maharashtra 422011.
* **Hours**: Mon-Sat, 10:00 AM - 6:00 PM
* **Contact**: +91 9511803947 | contact@codingbit.com

---
Developed by [YOURAJ](https://github.com/YuvrajRayate)