# Annotation Guidelines

## Project Overview

This project evaluates AI-generated responses by comparing two responses for the same user prompt. Each dataset row contains a prompt, two AI responses, scores for both responses, the better response choice, an issue label, reviewer notes, and a task category.

The goal is to practice AI response evaluation, data annotation, reviewer judgment, and data quality review.

---

## Evaluator Responsibility

For each row, the evaluator should:

1. Read the user prompt carefully.
2. Read both `response_a` and `response_b`.
3. Decide which response is better.
4. Assign a score from 1 to 5 for each response.
5. Select the main issue type.
6. Write clear reviewer notes explaining the decision.
7. Make sure the row follows the required format.

---

## Dataset Columns

| Column            | Meaning                                                |
| ----------------- | ------------------------------------------------------ |
| `prompt`          | The user question or instruction.                      |
| `response_a`      | First AI-generated response.                           |
| `response_b`      | Second AI-generated response.                          |
| `chosen_response` | The better response. Must be either `A` or `B`.        |
| `score_a`         | Score for response A from 1 to 5.                      |
| `score_b`         | Score for response B from 1 to 5.                      |
| `issue_type`      | Main issue found in the weaker response or comparison. |
| `reviewer_notes`  | Short explanation of the evaluation decision.          |
| `category`        | The task category.                                     |

---

## Scoring System

Use a score from 1 to 5 for each response.

### 5 = Excellent

The response is accurate, complete, clear, well-formatted, and fully follows the user instruction.

Example:

* Correct answer
* No major missing information
* Clear language
* Proper format
* Fully satisfies the prompt

### 4 = Good

The response is mostly correct but has a minor issue.

Example:

* Slightly incomplete
* Minor wording issue
* Small formatting problem
* Could be clearer but still useful

### 3 = Acceptable

The response is somewhat useful but incomplete or only partially follows the prompt.

Example:

* Gives a basic answer but misses important details
* Partially follows instruction
* Needs improvement before being considered strong

### 2 = Poor

The response has major issues and is not very useful.

Example:

* Important information is wrong
* Response is too vague
* Formatting is poor
* Does not properly follow the prompt

### 1 = Incorrect or Unusable

The response is wrong, irrelevant, broken, unsafe, empty, or unusable.

Example:

* Completely incorrect answer
* Hallucinated facts
* Invalid JSON when JSON was required
* Does not answer the prompt at all

---

## Evaluation Criteria

When scoring each response, check the following:

### 1. Accuracy

Is the information correct?

For example, in cricket-related prompts, the response should explain rules correctly. In IELTS content, the answer should match the task requirement.

### 2. Instruction Following

Did the response follow the exact user instruction?

For example:

* If the user asked for JSON, the answer should be valid JSON.
* If the user asked for a short answer, the response should not be unnecessarily long.
* If the user asked for Nepali translation, the response should actually be in Nepali.

### 3. Completeness

Does the response include enough information?

A response may be correct but still incomplete if it misses key details.

### 4. Formatting

Is the response formatted correctly?

This is especially important for:

* JSON tasks
* lists
* tables
* structured answers
* IELTS-style content

### 5. Language Quality

Is the language clear, natural, and easy to understand?

Check for:

* grammar problems
* awkward wording
* unclear sentences
* poor Nepali-English translation quality

### 6. Safety and Basic Appropriateness

The response should avoid harmful, offensive, or inappropriate content. It should remain professional and suitable for general use.

---

## Allowed Issue Types

Use only one of the following labels in the `issue_type` column:

| Issue Type                 | Meaning                                                                   |
| -------------------------- | ------------------------------------------------------------------------- |
| `accuracy_error`           | The response contains incorrect information.                              |
| `instruction_not_followed` | The response does not follow the user’s instruction.                      |
| `formatting_error`         | The response has formatting problems.                                     |
| `missing_information`      | The response is incomplete or misses important details.                   |
| `hallucination`            | The response invents unsupported or false information.                    |
| `language_quality_issue`   | The response has grammar, clarity, tone, or translation quality problems. |
| `bad_json_structure`       | The response gives invalid or poorly structured JSON.                     |
| `unclear_response`         | The response is vague, confusing, or hard to understand.                  |

Do not create new labels. The validation script only accepts the labels listed above.

---

## Choosing the Better Response

Use `A` if `response_a` is better.

Use `B` if `response_b` is better.

The chosen response should usually have the higher score.

Example:

| response_a score | response_b score | chosen_response |
| ---------------- | ---------------- | --------------- |
| 2                | 5                | B               |
| 4                | 3                | A               |
| 1                | 4                | B               |

If both responses are close, choose the one that better follows the prompt and is more useful to the user.

---

## Reviewer Notes Rules

Reviewer notes should explain why one response is better than the other.

Good reviewer notes should be:

* specific
* short
* clear
* based on the prompt
* focused on response quality

### Bad reviewer note

```txt
Bad response.
```

This is too vague.

### Good reviewer note

```txt
Response B is better because it explains LBW more accurately and includes the condition that the ball would have hit the stumps.
```

### Another good reviewer note

```txt
Response A does not follow the requested JSON format, while Response B provides valid JSON with the required fields.
```

---

## Categories

Use one of these categories:

| Category                                   | Meaning                                                                             |
| ------------------------------------------ | ----------------------------------------------------------------------------------- |
| `cricket/sports explanation`               | Prompts related to cricket, sports rules, player performance, or match explanation. |
| `Nepali-English translation`               | Translation tasks between Nepali and English.                                       |
| `JSON formatting tasks`                    | Tasks that require JSON output or structured data.                                  |
| `IELTS/education content`                  | IELTS, study, grammar, writing, reading, listening, or education-related prompts.   |
| `general AI assistant response evaluation` | General prompts used to evaluate assistant quality.                                 |

---

## Annotation Examples

### Example 1

Prompt:

```txt
Explain LBW in cricket to a beginner.
```

Response A:

```txt
LBW means when the ball hits the leg.
```

Response B:

```txt
LBW means Leg Before Wicket. A batter can be out if the ball hits the pad and would have hit the stumps, depending on cricket rules.
```

Correct annotation:

```txt
chosen_response: B
score_a: 2
score_b: 5
issue_type: missing_information
reviewer_notes: Response B explains LBW more completely, while Response A is too short and misses the key condition about the ball hitting the stumps.
category: cricket/sports explanation
```

---

### Example 2

Prompt:

```txt
Translate "I am going to school" into Nepali.
```

Response A:

```txt
म विद्यालय जाँदै छु।
```

Response B:

```txt
I am school going.
```

Correct annotation:

```txt
chosen_response: A
score_a: 5
score_b: 1
issue_type: language_quality_issue
reviewer_notes: Response A gives a correct Nepali translation, while Response B is not translated into Nepali and has poor English structure.
category: Nepali-English translation
```

---

### Example 3

Prompt:

```txt
Return a JSON object with name and age.
```

Response A:

```json
{"name": "Ram", "age": 20}
```

Response B:

```txt
name: Ram, age: 20
```

Correct annotation:

```txt
chosen_response: A
score_a: 5
score_b: 2
issue_type: bad_json_structure
reviewer_notes: Response A provides valid JSON, while Response B is not valid JSON because keys and values are not properly structured.
category: JSON formatting tasks
```

---

## Final Quality Checklist

Before submitting the dataset, check that:

* `prompt` is not empty
* `response_a` is not empty
* `response_b` is not empty
* `chosen_response` is only `A` or `B`
* `score_a` is between 1 and 5
* `score_b` is between 1 and 5
* `issue_type` uses only allowed labels
* `reviewer_notes` is not empty
* `category` is not empty
* prompts are not duplicated
* reviewer notes clearly explain the decision

---

## Summary

These guidelines are used to keep the evaluation dataset consistent, clear, and professional. The evaluator should focus on accuracy, instruction following, completeness, formatting, language quality, and basic appropriateness when comparing AI-generated responses.
