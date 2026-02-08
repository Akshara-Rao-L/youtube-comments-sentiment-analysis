Project Overview

This project is a **YouTube Comment Sentiment Analysis Web Application** built using Python and Streamlit.
It allows users to input a YouTube video URL and automatically:

* Fetch comments using the YouTube Data API v3
* Analyze audience sentiment using NLP (VADER)
* Visualize insights using interactive charts
* Display video analytics and engagement metrics

The goal is to help content creators, marketers, and analysts understand audience perception at scale.


##  Features

*  Automatic YouTube comment extraction
*  NLP-based sentiment classification (Positive / Neutral / Negative)
*  Interactive data visualization with Plotly
*  Real-time video statistics display
*  Modern SaaS-style dashboard UI
*  Fast and lightweight Streamlit application
*  Premium glassmorphism dark theme


##  Architecture

```
User Input (Video URL)
        ↓
Streamlit Frontend Dashboard
        ↓
YouTube Data API v3
        ↓
Python Data Processing (Pandas)
        ↓
VADER Sentiment Analysis (NLTK)
        ↓
Plotly Visualization Engine
        ↓
Interactive Analytics Dashboard
```


## Tech Stack

| Category        | Technology          |
| --------------- | ------------------- |
| Language        | Python              |
| NLP             | NLTK (VADER)        |
| Web App         | Streamlit           |
| Visualization   | Plotly              |
| Data Handling   | Pandas              |
| API Integration | YouTube Data API v3 |
| UI Styling      | Custom CSS          |


## Project Structure

```
youtube-comment-sentiment-analysis/
│
├── app.py
├── config.py
├── requirements.txt
│
├── assets/
│   └── style.css
│
└── utils/
    ├── youtube_api.py
    ├── sentiment.py
    └── helper.py
```


##  Installation

### 1.Clone Repository

```bash
git clone https://github.com/your-username/youtube-sentiment-analysis.git
cd youtube-sentiment-analysis
```


### 2.Install Dependencies

```bash
pip install -r requirements.txt
```


### 3.Setup YouTube API Key

Go to:

```
https://console.cloud.google.com
```

* Create a project
* Enable **YouTube Data API v3**
* Generate API Key

Add key in:

```
config.py
```

```python
API_KEY = "YOUR_API_KEY"
```


### 4.Run Application

```bash
streamlit run app.py
```

Open browser:

```
http://localhost:8501
```


## Dashboard Preview (Add Screenshots Here)

Dashboard
<img width="1295" height="693" alt="Screenshot 2026-02-08 at 12 40 55 PM" src="https://github.com/user-attachments/assets/f757219e-03e3-421d-ac1c-d633bd35a09e" />

Visual Charts
<img width="1301" height="612" alt="Screenshot 2026-02-08 at 12 41 54 PM" src="https://github.com/user-attachments/assets/3b6bfebd-0b68-4d42-a6df-fea38ab7cc6a" />

Comments Table
<img width="1289" height="541" alt="Screenshot 2026-02-08 at 12 42 52 PM" src="https://github.com/user-attachments/assets/4ce5cc76-c4de-495d-9c4c-764f6301069c" />



## How It Works

1. User enters YouTube video URL
2. System extracts video ID
3. Comments are fetched using YouTube API
4. VADER assigns sentiment scores
5. Data is processed using Pandas
6. Plotly generates charts
7. Streamlit renders interactive dashboard


## Example Insights Generated

* Sentiment distribution across comments
* Engagement analytics (likes/views/comments)
* Audience reaction trends
* Positive vs negative feedback ratio


## Limitations

* VADER works best with English comments
* Limited sarcasm/context understanding
* API quota restrictions
* Not real-time streaming (batch analysis)


## Future Improvements

*  Transformer-based sentiment models (BERT / RoBERTa)
*  Multilingual sentiment analysis
*  Cloud deployment (AWS / Render)
*  Authentication & user dashboards
*  Real-time comment streaming
*  Word cloud & keyword extraction
*  Multi-video comparison analytics


## License

This project is licensed under the MIT License.
