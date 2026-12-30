# Day 02 - Final Results

## 1. Project Overview
The project focuses on classifying customer support tickets
using AI-based prompting techniques.

## 2. Zero-Shot Classification
- The model classifies tickets without providing examples.
- It uses instructions to identify the correct category.
- Categories include Account Access, Billing,
  Technical Issue, Feature Request and Cancellation.

## 3. Few-Shot Classification
- The model receives sample tickets with their categories.
- It uses these examples to classify new tickets.
- Examples help guide the model's responses.

## 4. JSON Response Validation
- AI responses are generated in JSON format.
- Required fields are checked.
- JSON validity is verified using Python.

## 5. Results Comparison

| Method | Purpose |
|---|---|
| Zero-Shot | Classification without examples |
| Few-Shot | Classification with examples |
| JSON Validation | Checks response structure |

## 6. Limitation
AI models may sometimes assign an incorrect category
or return responses that do not follow the requested format.

## 7. Conclusion
The project demonstrates how prompting techniques
can be used to classify customer support tickets.
JSON validation helps maintain structured responses.