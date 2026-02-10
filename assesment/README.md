# HanuAi ML Assessment – Solution Report

## Task 1: Web Scraping and Sentiment Analysis

### My Approach & What I Faced
When I tried scraping reviews directly from the BestBuy Canada website, I quickly ran into roadblocks—anti-scraping protections kept blocking my requests. To work around this and still get meaningful data, I downloaded the review page as an HTML file and used that for all my analysis. This way, I could focus on the data without worrying about getting blocked or violating any site rules.

For the technical side, I used Python with BeautifulSoup to parse the HTML, Django ORM to store the reviews, and TextBlob for sentiment analysis. The code is flexible enough to handle pagination and filters if you ever want to run it on live data. For this project, though, everything came from the static HTML file.

I made sure to extract all the important details: review title, text, date, rating, reviewer name, and source. Sentiment was classified as Positive, Negative, or Neutral using TextBlob. The final results are saved in `task1_reviews_sentiment.xlsx`.

#### Dealing with Scraping Challenges
- Downloaded HTML files let me avoid IP bans and CAPTCHAs entirely.
- If you ever need to scrape live, I’d suggest using rotating proxies, changing user-agents, or even headless browsers.

#### What the Data Showed
- Happy customers talked about product quality, ease of use, and value for money.
- Complaints were mostly about reliability, short lifespan, or specific features.
- My main recommendation: focus on making products more reliable and offer better post-sale support.

---

## Task 2: EDA and Text Mining

### How I Tackled It
I started by loading the provided CSV, cleaning up missing values and duplicates, and making sure dates were parsed correctly. For EDA, I generated summary stats and exported them to `task2_eda_summary.xlsx`.

For text mining, I used spaCy to pull out entities from the free-text fields and grouped issues into categories like Battery Issue, Display Issue, or General. I also ran KMeans clustering to find patterns in the incident descriptions. Visualizations were created to show the distribution of issue types and clusters.

#### Insights and Takeaways
- Display and battery problems came up most often.
- Clustering pointed to recurring failures in certain components—these are likely root causes.
- Recommendation: Investigate and improve the components that show up most often in complaints.

#### Value for Stakeholders
- Turned messy text into clear, actionable insights.
- Provided recommendations that are easy to act on for product improvement.

---

## What I Learned & Next Steps
- Scraping real websites is tricky—anti-bot measures are tough!
- More advanced NLP (like large language models) could help with deeper analysis.
- If I had more time: automate live scraping with better anti-blocking, try topic modeling, and maybe build a dashboard for ongoing monitoring.

---

## What’s Included
- All Python scripts for both tasks (see the project folders)
- Excel outputs: `task1_reviews_sentiment.xlsx`, `task2_eda_summary.xlsx`
- This report (README)
