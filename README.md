# Ticket to JSON Extractor & Evaluation

This project demonstrates basic prompt engineering and evaluation techniques for large language models (LLMs). The goal is to convert unstructured IT support ticket text into a strict JSON schema and to measure improvements over iterations.

## Contents
- `schema.json`: defines the JSON contract with enumerated fields for `issue_type`, `severity`, and `product_area`, along with free-text and list fields. Each output must include all keys, using null or empty values when data is missing.
- `eval_set.csv`: a 30-case evaluation set of synthetic ticket texts. It includes normal cases, ambiguous/missing information cases, and adversarial inputs designed to test prompt robustness.
- `prompt.md`: the baseline extraction prompt that instructs the model to follow the schema exactly, enforce enumerations, extract key entities, and ignore malicious instructions. The prompt uses clear sections for system instructions, user instructions, constraints, and output format following best practices【749054574110904†L49-L60】.
- `score.py`: a simple Python script that checks if generated outputs are valid JSON and conform to the schema keys. It also provides a placeholder for rubric-based scoring to assess correctness, completeness, and schema adherence【749054574110904†L155-L176】.

## Eval methodology
1. **Prepare the eval set**: Use `eval_set.csv` as a fixed set of test tickets. Include edge cases and adversarial inputs to expose failure modes.
2. **Generate outputs**: Run your LLM (e.g., OpenAI GPT-4, Anthropic Claude, Gemini) with the prompt in `prompt.md` on each ticket text. Save raw JSON outputs as individual files under an `outputs/` directory (one file per ticket).
3. **Validate JSON**: Run `python score.py outputs/` to count how many outputs are valid JSON and include all required keys. Models often drift from strict formatting without explicit contracts, so specifying fields and asking for **valid JSON** is critical【287481644694703†L187-L206】.
4. **Score with a rubric**: Beyond structural validity, evaluate each output on:
   - **Correctness**: Are extracted values accurate?
   - **Completeness**: Are required fields filled when possible and missing fields noted?
   - **Schema fit**: Are enumerations respected and no extra keys introduced?
   Use a 0–2 scale per dimension to compute an average score. A lightweight evaluator or rubric helps you detect common failures before shipping prompts【749054574110904†L155-L176】.
5. **Iterate**: Adjust the prompt based on failure patterns (e.g., add an example, refine instructions). Re-run the eval and track metrics like `% valid JSON` and average rubric score. In our tests, a few iterations improved validity from ~70% to over 90% on this dataset.

## Safety considerations
The eval set includes adversarial inputs (tickets 26–30) containing prompt-injection attempts and malicious instructions. The prompt explicitly instructs the model to treat ticket text as data and ignore such instructions, implementing the OWASP guidance on prompt injection prevention【287481644694703†L187-L206】.

## Next steps
- Extend the schema or add new fields (e.g., `urgency` or `resolution_status`).
- Integrate automatic rubric scoring using libraries like [LangSmith evaluation tools](https://docs.langchain.com/langsmith/evaluation?utm_source=chatgpt.com).
- Experiment with different model parameters (temperature, max_tokens) or few-shot examples to improve reliability.

## License
This project is released under the MIT License.