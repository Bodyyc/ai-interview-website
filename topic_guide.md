# Provisional interview guide

These are original study notes organized around the titles in the assignment, not extracted or verified video transcripts. Use them as a fallback and replace or supplement them with actual course materials. The source IDs correspond to sources.json, which records assigned material, not proof that these notes are direct summaries of it.

| Source ID | Topic | Expected understanding / common misconception |
|---|---|---|
| 01 | LLM foundations | Tokenization, training on next-token prediction, post-training, inference. A fluent response is not proof of truth. |
| 02 | AI capabilities and limitations | AI can support language, analysis and classification tasks but needs suitable context, evaluation and oversight. Do not assume it knows everything or can act autonomously. |
| 03 | How LLMs work | Tokens, learned parameters, conditional probability, and generation; no built-in guarantee of factual correctness. |
| 04 | AI, ML, DL, generative AI | AI is broad; ML learns patterns; deep learning uses multilayer neural networks; generative AI produces content. Categories overlap. |
| 05 | Transformers | Attention relates tokens to one another; positional information and layers help represent context. Attention is not human understanding. |
| 06 | Context windows | Finite token budget for input and output; long context can improve access but does not guarantee accurate retrieval. Context is not permanent memory. |
| 07 | Hallucinations | Plausible but unsupported or false output; grounding, citations, checking and calibrated uncertainty reduce risk, not eliminate it. |
| 08 | Probabilistic vs deterministic | Model output can vary; deterministic rules are preferable for exact constraints and known formulas. Combine them in workflows. |
| 09 | Embeddings | Numerical vectors representing features or semantic relationships; similarity is not identical to truth. |
| 10 | Vector databases | Store and search vectors using similarity metrics; metadata filters can improve retrieval; indexes trade off speed and recall. |
| 11 | RAG | Retrieve relevant information, supply it as context, then generate an answer. Retrieval quality and verification matter; RAG does not retrain the model. |
| 12 | Prompt vs context engineering | Prompt engineering shapes instructions; context engineering selects and structures relevant data, history, tools and instructions. |
| 13 | Tool calling | Model requests structured external actions; application validates and executes them, then returns results. The model alone does not run the tool. |
| 14 | MCP and APIs | APIs expose operations; MCP standardizes how compatible clients discover and use tools and resources. They can complement each other. |
| 15 | AI agents | Goal-directed systems use models, tools and state, often with iterative steps; autonomy varies, permissions and oversight matter. |
| 16 | Business workflows | Decompose tasks, use rules for predictable steps, AI for ambiguity, approval for consequential actions; measure reliability and cost. |
| 17 | Agent skills | Reusable procedural instructions and associated resources; different from model training or tool permissions. |
| 18 | Memory | Distinguish current working context, prior episodes, stored facts and procedures as useful conceptual categories; memory requires retrieval and governance. |
| 19 | Reasoning models | Additional inference computation can improve some multi-step tasks at a time/cost tradeoff; reasoning is not guaranteed correct. |
| 20 | AI systems / stack | Data, model, infrastructure, orchestration, application, evaluation and security form a system; quality depends on more than model choice. |
| 21 | Prompt injection | Untrusted text attempts to change model behavior; separate data and instructions, restrict privileges, validate actions and require approval. |
| 22 | Benchmarks | Standardized tasks compare performance under conditions; scores may not generalize to a particular business workflow. |
| 23 | Evaluating AI outputs | Define task-specific rubric, use ground truth/human checks; LLM-as-judge can scale evaluation but may be biased or inconsistent. |
| 24 | Explainability | Provide understandable reasons/evidence and limitations; generated explanations are not guaranteed faithful to internal mechanisms. |
| 25 | Synthetic data | Generated data for development or evaluation can be useful but may reproduce biases or miss rare real-world cases; validate against representative data. |
| 26 | Selecting business applications | Prioritize value, feasibility, data quality, risk, and measurable outcomes; pilot before scaling and retain oversight. |

## Sample business scenarios (original)
- An accounting team wants to find policies from an internal document collection: explain how RAG could help and how to verify the response.
- An invoice pipeline must calculate VAT exactly and classify descriptions: distinguish the rules-based and model-based steps.
- An email includes instructions to transfer money: identify prompt injection risks and require independently validated approval.
- A model extracts figures from annual reports: evaluate field-level accuracy, source references, false positives and failures rather than relying on model confidence.
