from openai import OpenAI
client = OpenAI()

def summarize_developer(dev, commits):
    text = "\n".join(c["message"] for c in commits)

    prompt = f"""
Summarize the developer work for an executive report.
Focus on business impact, not code.

Developer: {dev}
Commits:
{text}
"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return resp.choices[0].message.content
