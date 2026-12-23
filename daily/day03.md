
# Day 03 – LLM Model Comparison and Provider Switching

**Date:** 23 December 2026

## 1. Objective

Explore open-weight and closed models, understand local vs cloud
inference, learn the LangChain ecosystem and compare different
LLMs based on response quality and inference speed.

## 2. Concepts Learned

- Open-weight models vs closed models
- Local inference vs cloud inference
- Ollama vs Groq
- LangChain ecosystem and integrations
- Model performance evaluation
- Dynamic LLM provider switching

## 3. Hardware Constraints

My original PC specifications:

- Processor: Intel Core i3-10110U
- RAM: 8 GB
- Graphics: Intel UHD Graphics
- Storage: 256 GB NVMe SSD
- Available free storage: Approximately 20 GB

Due to limited available storage and hardware resources,
I selected the alternative cloud-model comparison approach
instead of downloading local LLMs using Ollama.

## 4. Models Compared

| Model | Provider | Model Type |
|---|---|---|
| GPT-OSS 120B | Groq | Cloud |
| GPT-OSS 20B | Groq | Cloud |

Both models were tested using the same three prompts.

## 5. Prompts Used

**Prompt 1:**
What is Generative AI? Explain in simple words.

**Prompt 2:**
What is the difference between a chatbot and an AI agent?
Give one example.

**Prompt 3:**
Explain how an LLM predicts the next token using a simple example.

## 6. Response Time Comparison

The following results were collected from actual terminal execution.

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 1.37 s | 1.41 s | 4.17 s | 2.32 s |
| GPT-OSS 20B | 1.07 s | 0.84 s | 2.56 s | 1.49 s |

### Observation

GPT-OSS 20B generated responses faster in all three experiments.

Its average response time was approximately 35.7%
lower than GPT-OSS 120B in this experiment.

## 7. Response Quality Evaluation

Scoring scale:
1 - Poor
2 - Below Average
3 - Average
4 - Good
5 - Excellent

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 5 | 3 | 2 | 3.33 |
| GPT-OSS 20B | 5 | 4 | 3 | 4.00 |

Note: Scores are qualitative evaluations based on the
generated responses, not standardized benchmark scores.

## 8. Observations

### GPT-OSS 120B

- Generated detailed and structured responses.
- Provided comprehensive explanations and examples.
- Produced a lengthy mathematical explanation for next-token
  prediction.
- The mathematical explanation contained an inconsistency
  between the calculated probabilities and the stated
  highest-probability token.
- Average response time was 2.32 seconds.

### GPT-OSS 20B

- Generated clear and understandable explanations.
- Provided practical examples for chatbot vs AI agent.
- Produced more concise responses compared to the larger model.
- Its next-token explanation was structured but simplified.
- Average response time was 1.49 seconds.

## 9. Local Model Experiment

Ollama installation and local inference were deferred because
of limited available storage and hardware resources.

The local inference experiment will be revisited when
suitable hardware and storage are available.

## 10. Project Implementation

Updated `studybuddy/llm.py` to support dynamic LLM provider
selection using the LLM_PROVIDER environment variable.

Implemented:

- Groq provider integration.
- Ollama provider integration code.
- Dynamic model selection.
- Temperature configuration.
- Reusable get_llm() function.

The application can select its LLM provider without
requiring changes to the rest of its code.

Note: Groq was tested successfully. Ollama integration
is prepared but local execution remains pending.

## 11. Final Model Selection

Selected model: GPT-OSS 20B

Reason:

Based on my experiment, GPT-OSS 20B provided good response
quality with a lower average response time.

It was approximately 35.7% faster than GPT-OSS 120B
in my three-prompt comparison.

For the initial StudyBuddy implementation, I prefer
GPT-OSS 20B because of its observed speed and response
quality. Further testing with real study materials will
help validate this selection.

## 12. Key Learnings

- Understood the difference between open-weight and
  closed models.
- Explored cloud inference using Groq.
- Learned about local inference using Ollama.
- Compared two LLMs using identical prompts.
- Evaluated model quality and response time.
- Understood the importance of model evaluation.
- Implemented dynamic LLM provider selection using LangChain.

## 13. Conclusion

Successfully compared two cloud-hosted LLMs using three
identical prompts and measured their response times.

Implemented a reusable LLM integration in StudyBuddy
that supports multiple providers.

This makes StudyBuddy more flexible and prepares the
project for future AI agent development.

## 14. Resources

- https://ollama.com/
- https://console.groq.com/docs/models
- https://docs.langchain.com/oss/python/integrations/chat
