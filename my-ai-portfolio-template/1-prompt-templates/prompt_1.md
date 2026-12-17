
# Prompt 01: Prompt Structure

**Task:** Explain photosynthesis in a simple and understandable way for a Class 8 student.

## Weak prompt (before)
```text
Explain Photosynthesis
```

## Improved prompt (after)
```text
ROLE: You are a Biology Teacher.
TASK: Explain Photosynthesis.
CONTEXT: The Student is struggling in Biology.
INSTRUCTIONS / CONSTRAINTS: Explain in 5 bullet points, under 100 words, with one real-world example.
AUDIENCE: Class 8 Student.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 5 | 4 | 3 | 5 |
| ChatGPT | after | 5 | 5 | 4 | 5 |
| Gemini | before | 4 | 3 | 3 | 3 |
| Gemini | after | 5 | 5 | 4 | 5 |
| Claude | before | 5 | 3 | 5 | 4 |
| Claude | after | 5 | 4 | 4 | 5 |
| Copilot | before | 5 | 3 | 4 | 5 |
| Copilot | after | 5 | 4 | 4 | 5 |

## Failure observed

The weak prompt did not specify the target audience, explanation length, or expected format. Gemini had lower relevance and accuracy scores. All four tools had room for improvement in format and tone.

## Change made

Added a clear role, task, context, instructions, word limit, bullet-point format, real-world example, and target audience to make the prompt more specific.

## Result after change

**Improved**

All four AI tools showed improvement in their overall average scores.

| Tool | Before Average | After Average |
|------|---------------|--------------|
| ChatGPT | 4.25/5 | 4.75/5 |
| Gemini | 3.25/5 | 4.75/5 |
| Claude | 4.25/5 | 4.50/5 |
| Copilot | 4.25/5 | 4.50/5 |

## Honest conclusion

The improved prompt produced better and more structured results across all four AI tools. ChatGPT and Gemini achieved the highest after-prompt average of 4.75/5. Gemini showed the biggest improvement, increasing from 3.25 to 4.75. This demonstrates that adding a clear role, audience, context, and constraints can significantly improve AI responses. However, Claude and Copilot also performed well with the original prompt, showing that some AI tools can understand simple instructions effectively.
