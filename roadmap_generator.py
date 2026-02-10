import os
from typing import List, Dict

try:
    import openai
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
except ImportError:
    openai = None
    OPENAI_API_KEY = None

def generate_roadmap(career_goal: str, current_level: str, time_per_day: float) -> List[Dict]:
    """
    Generate a week-by-week roadmap. Uses OpenAI API if available, else uses a placeholder logic.
    Returns a list of dicts: [{"topics": ..., "project": ...}, ...]
    """
    if openai and OPENAI_API_KEY:
        try:
            prompt = f"""
            Create a {current_level.lower()}-friendly, week-by-week learning roadmap for someone who wants to become a {career_goal}. Each week should include topics to learn and a practical project. Assume the user can study {time_per_day} hours per day. Output as a numbered list: for each week, list topics and a project.
            """
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800,
                temperature=0.7
            )
            text = response.choices[0].message['content']
            return parse_roadmap_text(text)
        except Exception as e:
            pass  # fallback to placeholder
    # Placeholder logic
    weeks = 8 if current_level == "Beginner" else 6
    roadmap = []
    for week in range(1, weeks+1):
        topics = f"Core topic {week} for {career_goal} ({current_level})"
        project = f"Mini project {week} related to {career_goal}"
        roadmap.append({"topics": topics, "project": project})
    return roadmap

def parse_roadmap_text(text: str) -> List[Dict]:
    """Parse LLM output into roadmap sections."""
    import re
    roadmap = []
    week_blocks = re.split(r'\n?\d+\. ', text)
    for block in week_blocks:
        if block.strip():
            lines = block.strip().split('\n')
            topics = lines[0] if lines else ""
            project = ""
            for line in lines[1:]:
                if "project" in line.lower():
                    project = line.strip()
            roadmap.append({"topics": topics, "project": project})
    return roadmap

def export_roadmap_text(roadmap: List[Dict]) -> str:
    lines = []
    for i, section in enumerate(roadmap, 1):
        lines.append(f"Week {i}\nTopics: {section['topics']}\nProject: {section['project']}\n")
    return "\n".join(lines)

def export_roadmap_pdf(roadmap: List[Dict]):
    try:
        from fpdf import FPDF
    except ImportError:
        return None
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, "AI Roadmap", ln=True, align="C")
    for i, section in enumerate(roadmap, 1):
        pdf.ln(5)
        pdf.set_font("Arial", style="B", size=12)
        pdf.cell(0, 10, f"Week {i}", ln=True)
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 8, f"Topics: {section['topics']}\nProject: {section['project']}")
    return pdf.output(dest='S').encode('latin1')
