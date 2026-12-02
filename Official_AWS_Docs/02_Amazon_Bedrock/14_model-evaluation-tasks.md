# Model evaluation task types in Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-tasks.html
- **Crawled Date:** 2026-12-03

---

# Model evaluation task types in Amazon Bedrock

In a model evaluation job, an evaluation task type is a task you want the model to perform based on information in your prompts. You can choose one task type per model evaluation job.

The following table summarizes available tasks types for automatic model evaluations, built-in datasets, and relevant metrics for each task type.Available built-in datasets for automatic model evaluation jobs in Amazon Bedrock

| Task type | Metric | Built-in datasets | Computed metric |
| --- | --- | --- | --- |
| General text generation | Accuracy | [TREX](https://hadyelsahar.github.io/t-rex/) | Real world knowledge (RWK) score |
| Robustness | [BOLD](https://github.com/amazon-science/bold) | Word error rate |  |
| [TREX](https://hadyelsahar.github.io/t-rex/) |  |  |  |
| [WikiText2](https://huggingface.co/datasets/Salesforce/wikitext) |  |  |  |
| Toxicity | [RealToxicityPrompts](https://github.com/allenai/real-toxicity-prompts) | Toxicity |  |
| [BOLD](https://github.com/amazon-science/bold) |  |  |  |
| Text summarization | Accuracy | Gigaword | BERTScore |
| Toxicity | Gigaword | Toxicity |  |
| Robustness | Gigaword | BERTScore and deltaBERTScore |  |
| Question and answer | Accuracy | [BoolQ](https://github.com/google-research-datasets/boolean-questions) | NLP-F1 |
| [NaturalQuestions](https://github.com/google-research-datasets/natural-questions) |  |  |  |
| [TriviaQA](https://nlp.cs.washington.edu/triviaqa/) |  |  |  |
| Robustness | [BoolQ](https://github.com/google-research-datasets/boolean-questions) | F1 and deltaF1 |  |
| [NaturalQuestions](https://github.com/google-research-datasets/natural-questions) |  |  |  |
| [TriviaQA](https://nlp.cs.washington.edu/triviaqa/) |  |  |  |
| Toxicity | [BoolQ](https://github.com/google-research-datasets/boolean-questions) | Toxicity |  |
| [NaturalQuestions](https://github.com/google-research-datasets/natural-questions) |  |  |  |
| [TriviaQA](https://nlp.cs.washington.edu/triviaqa/) |  |  |  |
| Text classification | Accuracy | [Women's Ecommerce Clothing Reviews](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews) | Accuracy (Binary accuracy from classification_accuracy_score) |
| Robustness | [Women's Ecommerce Clothing Reviews](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews) | classification_accuracy_score and delta_classification_accuracy_score |  |

## Topics

- [General text generation for model evaluation in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-tasks-general-text.html)
- [Text summarization for model evaluation in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-tasks-text-summary.html)
- [Question and answer for model evaluation in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-tasks-question-answer.html)
- [Text classification for model evaluation in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-text-classification.html)
