
# Prompt 03: Few-Shot Prompting for Text Classification

**Task:** Classify customer messages as a query, complaint, or feedback.

## Zero Shot (before)
```text
Classify as complaint, query or a feedback:
"My order has not arrived"
```

## Few Shot (after)
```text
Classify as complaint, query or a feedback.

"Where is my invoice?" -> query
"Great service, thanks!" -> feedback
"Item arrived broken" -> complaint

user-message-to-classify: "My order has not arrived."
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | zero | 5 | 5 | 5 | 4 |
| ChatGPT | Few | 5 | 5 | 4 | 5 |
| Gemini | zero | 5 | 5 | 4 | 5 |
| Gemini | Few | 5 | 5 | 5 | 5 |
| Claude | zero | 5 | 4 | 4 | 5 |
| Claude | Few | 5 | 4 | 5 | 5 |
| Copilot | zero | 5 | 5 | 4 | 5 |
| Copilot | Few | 5 | 5 | 4 | 5 |

## Failure observed

The zero-shot prompt did not provide examples of the three classification categories. This could lead to inconsistent classification when handling different customer messages. ChatGPT also received a lower accuracy score of 4/5.

## Change made

Used few-shot prompting by providing three examples representing a query, feedback, and complaint. This helped establish clear classification patterns before asking the AI to classify the actual customer message.

## Result after change

**Improved**

| Tool | Before Average | After Average |
|------|---------------|--------------|
| ChatGPT | 4.75/5 | 4.75/5 |
| Gemini | 4.75/5 | 5.00/5 |
| Claude | 4.50/5 | 4.75/5 |
| Copilot | 4.75/5 | 4.75/5 |

## Honest conclusion

Few-shot prompting improved classification consistency by providing clear examples. Gemini achieved the highest after-prompt average of 5/5. ChatGPT, Claude, and Copilot also maintained or improved their performance. However, the improvement was relatively small because the zero-shot prompt was already effective. This demonstrates that few-shot prompting is especially useful when consistent classification labels are required.
