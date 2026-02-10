# AI Roadmap Generator
dev/creator = tubakhxn

## What is this project about?
AI Roadmap Generator is a Python Streamlit app that generates a personalized, beginner-friendly learning roadmap for your chosen AI or software career goal. Enter your goal, current level, and available time per day, and get a week-by-week plan with topics and projects. Export your roadmap as text or PDF. No complex styling, just practical guidance.

## How to Fork
1. Click the **Fork** button at the top right of this repository on GitHub.
2. Clone your fork to your local machine:
   ```sh
   git clone https://github.com/YOUR-USERNAME/AI-Roadmap-Generator.git
   ```
3. Make your changes and push to your forked repo.

## How to Run Locally
1. Install dependencies:
   ```sh
   pip install streamlit fpdf openai
   ```
2. (Optional) Set your OpenAI API key as an environment variable:
   ```sh
   set OPENAI_API_KEY=your-key-here
   ```
3. Start the app:
   ```sh
   streamlit run app.py
   ```

## Project Structure
- app.py — Streamlit UI
- roadmap_generator.py — Roadmap generation logic

---

- PDF export requires `fpdf` package.
- OpenAI API is optional; placeholder logic is used if not set.
