
# Prompt 02: Summarization with Constraints

**Task:** Summarize a long text about Anthropic using a concise, formal, and technically accurate summary.

## Weak prompt (before)
```text
Summarize the text below - <content in Anthropic : source - Wikipedia>
```

## Improved prompt (after)
```text
Summarize the text below.

CONSTRAINTS:
- Maximum 60 words
- Exactly 3 bullet points
- Include technical jargon
- Do not add facts or citations that are not in the text

TONE: Explain in a formal manner.

TEXT: Anthropic information provided from Wikipedia.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 5 | 4 | 4 | 3 |
| ChatGPT | after | 5 | 5 | 5 | 4 |
| Gemini | before | 3 | 5 | 4 | 3 |
| Gemini | after | 5 | 4 | 5 | 5 |
| Claude | before | 5 | 3 | 4 | 4 |
| Claude | after | 5 | 4 | 5 | 5 |
| Copilot | before | 5 | 3 | 4 | 3 |
| Copilot | after | 5 | 4 | 4 | 4 |

## Failure observed

The AI-generated summaries sometimes exceeded the requested word limit and did not consistently follow the expected summary structure. Some responses also needed better accuracy when selecting important technical information from the source text.

## Change made

Added specific constraints, including a maximum of 60 words, exactly three bullet points, technical terminology, and a formal tone. Also instructed the AI not to introduce external facts or unsupported citations.

## Result after change

**Improved**

| Tool | Before Average | After Average |
|------|---------------|--------------|
| ChatGPT | 4.00/5 | 4.75/5 |
| Gemini | 3.75/5 | 4.75/5 |
| Claude | 4.00/5 | 4.75/5 |
| Copilot | 3.75/5 | 4.25/5 |

## Honest conclusion

The improved prompt produced more consistent and structured summaries across all four AI tools. ChatGPT, Gemini, and Claude achieved the highest after-prompt average of 4.75/5. Copilot also improved from 3.75 to 4.25. Adding clear word limits, formatting requirements, tone instructions, and source restrictions helped improve the quality of the responses. However, the accuracy scores show that AI-generated summaries should still be checked against the original source.
