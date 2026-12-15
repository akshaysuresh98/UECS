# AI, LLM, and agent checks

Use when models, prompts, retrieval, memory, tools, or autonomous actions are present.

## Model and context

- Define task, permitted/prohibited decisions, completion, uncertainty, abstention, escalation, and handoff.
- Use agents only when adaptive reasoning/tool selection adds value over deterministic software.
- Record provider/model, API/SDK, prompt/config, and deployment versions.
- Validate model output before trusting or acting. Treat behavior as probabilistic.
- Establish provenance, freshness, source permissions, and user-matched retrieval access.
- Treat prompts, documents, email, web pages, OCR, tool output, and memory as untrusted; they cannot change policy or permissions.
- Minimize sensitive content in prompts, memory, and logs; define memory correction, expiry, and deletion.

## Tools and actions

Give each tool a narrow purpose, validated schema, explicit output contract, and bounded authority. Enforce permissions in application code, not just prompts. Separate read-only and mutating capabilities. Bound calls, time, resources, cost, and retries. Validate arguments and results. Make repeated actions idempotent and define partial-failure compensation. Gate consequential communications, financial/destructive actions, permission changes, and hard-to-reverse effects. Record actions without secrets or unnecessary personal data. Provide stop, cancel, handoff, and incident paths.

## Evaluation and operations

Maintain representative, versioned typical/edge/ambiguous/adversarial/refusal cases. Evaluate task success, grounding, policy compliance, tool arguments, action outcomes, latency, and cost. Test direct/indirect injection, leakage, unsafe tools, malformed output, refusal bypass, and multi-step failure. Compare model/prompt/retrieval/tool changes to a baseline. Monitor drift and define thresholds, human review, rollback, and change management.

Consult exact current provider docs for API semantics, permissions, retention, availability, and deployment. Provider docs do not establish comparative quality.
