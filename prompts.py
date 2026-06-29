def get_prompt(text):

    return f"""
Analyze the following text.

Text:
{text}

Provide:

1. Overall Tone
2. Sentiment
3. Confidence Score (0-100%)
4. Short Explanation
5. Suggestions for Improvement

Keep the response professional and concise.
"""