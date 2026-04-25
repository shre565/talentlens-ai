import os
import json
from google import genai
from google.genai import types

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '') or os.getenv('GOOGLE_API_KEY', '')
GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')

_client = None


def _get_client():
    """Lazy-load the Gemini client."""
    global _client
    if _client is None:
        _client = genai.Client(api_key=GEMINI_API_KEY)
    return _client


def _generate(system_instruction, user_prompt, temperature=0.7, max_output_tokens=500):
    """Helper to generate content with Gemini."""
    client = _get_client()
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=temperature,
            max_output_tokens=max_output_tokens
        )
    )
    return response.text


def extract_skills_from_text(text):
    """Use Gemini to extract skills from profile text."""
    try:
        content = _generate(
            system_instruction="You are a skill extraction assistant. Extract technical and professional skills from the given text. Return ONLY a JSON array of skill strings. No explanations.",
            user_prompt=f"Extract skills from this text:\n{text}",
            temperature=0.3,
            max_output_tokens=400
        )
        # Try to parse as JSON
        try:
            skills = json.loads(content)
            if isinstance(skills, list):
                return skills
            return []
        except:
            # If not valid JSON, extract lines that look like skills
            lines = [l.strip('- "\'').strip() for l in content.split('\n') if l.strip()]
            return [l for l in lines if len(l) > 1 and len(l) < 50]
    except Exception as e:
        print(f"Skill extraction error: {e}")
        return []


def analyze_career_path(text):
    """Generate a career trajectory summary using Gemini."""
    try:
        return _generate(
            system_instruction="You are a career analyst. Given a person's profile text, generate a 2-3 sentence summary of their career trajectory. Be concise and professional.",
            user_prompt=f"Analyze this career profile:\n{text}",
            temperature=0.5,
            max_output_tokens=200
        )
    except Exception as e:
        print(f"Career analysis error: {e}")
        return "Career analysis unavailable."


def chat_search_response(user_message, context_profiles=None):
    """Generate conversational search response using Gemini."""
    try:
        context = ""
        if context_profiles:
            context = "\n\nRelevant profiles:\n" + "\n".join([
                f"- {p.get('name')}: {p.get('title')} at {p.get('company')}"
                for p in context_profiles[:5]
            ])

        return _generate(
            system_instruction="You are TalentLens AI, a professional talent discovery assistant. Help users find professionals. Be friendly, concise, and suggest relevant profiles based on the context provided.",
            user_prompt=f"User query: {user_message}{context}",
            temperature=0.7,
            max_output_tokens=500
        )
    except Exception as e:
        print(f"Chat error: {e}")
        return "I'm here to help you find professionals! Please try again with more details."

