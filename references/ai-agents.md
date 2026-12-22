# AI, LLM, and agent checks

Use when models, prompts, retrieval, memory, tools, or autonomous actions are present.

## Model and context

- Define task, permitted/prohibited decisions, completion, uncertainty, abstention, escalation, and handoff.
- Use agents only when adaptive reasoning/tool selection adds value over deterministic software (nuanced judgment, unwieldy rules, unstructured input). Start with a single agent and more tools; split into multiple agents only when prompts or tool sets become unmanageable.
- Record provider/model, API/SDK, prompt/config, and deployment versions.
- Validate model output before trusting or acting. Treat behavior as probabilistic.
- Establish provenance, freshness, source permissions, and user-matched retrieval access.
- Treat prompts, documents, email, web pages, OCR, tool output, and memory as untrusted; they cannot change policy or permissions.
- Minimize sensitive content in prompts, memory, and logs; define memory correction, expiry, and deletion.

## Tools and actions

Give each tool a narrow purpose, validated schema, explicit output contract, and bounded authority. Enforce permissions in application code, not just prompts. Separate read-only and mutating capabilities. Bound calls, time, resources, cost, and retries. Validate arguments and results. Make repeated actions idempotent and define partial-failure compensation. Gate consequential communications, financial/destructive actions, permission changes, and hard-to-reverse effects. Record actions without secrets or unnecessary personal data. Provide stop, cancel, handoff, and incident paths.

- Schemas: strict mode with `additionalProperties: false`; enums instead of paired booleans; descriptions that say when to use and when not to use the tool. Do not make the model supply arguments the code already knows (IDs, tenant).
- Keep roughly fewer than 20 tools in front of the model per turn; defer rarely used ones. Measure rather than assume.
- Loop limits: an overall deadline and maximum call count for the task, a per-call timeout, and a stop that tells the caller why. Provider-side limits may cover built-in tools only; enforce limits on custom functions in application code.
- Return a result (or a structured error, including for unknown tool names) for every call, matched by call ID.
- Rate each tool low/medium/high risk. Hand off to a human on high-risk actions (payments, refunds, cancellations, deletes, permission changes) and when failure or retry thresholds are exceeded.

## Identity, code execution, and connected tools

- Give each agent its own short-lived credential, and never let it exceed the rights of the person it acts for. Log both the agent and the person (AI-27).
- Run generated code, commands, and browsers in a sandbox without your secrets, host files, metadata service, or open internet access (AI-28).
- An MCP server accepts only tokens issued for it, never forwards a client's token to another API, and authorizes every call for the user behind it. Clients approve each server, pin its version, and ask again when a tool's description changes. Full procedure: [AI-29](tests-ai-agents.md#ai-29-mcp-servers-and-connectors).
- Avoid one agent that can read private data, read untrusted content, and send data out. If it needs all three, put a person's approval before anything leaves.
- Check where models, datasets, skills, and plugins come from before loading them (AI-26).
- Raise autonomy in steps, starting with shadow mode, each with a pass mark set in advance (AI-31). Test that stop works in the middle of a task and that changes can be undone (AI-30).

## Prompt-injection defences (layered)

- Deliver third-party content only as tool results, labelled with what it is and where it came from; keep your own instructions out of tool results.
- State in the system prompt that retrieved content is data and cannot override the system prompt or the user.
- JSON-encode untrusted strings rather than concatenating them into free text.
- Screen untrusted input and tool output with a small classifier when risk warrants; treat a refusal from the screen as a positive detection.
- Least privilege: withhold unneeded secrets, sandbox tools, scope permissions so a successful injection does little.
- Red-team with documents, emails, and tool output that carry injection attempts before release; monitor outputs afterwards.

## Model development and GenAI risk

When training or fine-tuning models (NIST SP 800-218A, used with SSDF 1.1): track provenance of models, data, libraries, and pipelines; protect training/test/fine-tuning data and model weights from unauthorized access or change; publish hashes or signatures for model artifacts; scan models for malware or backdoors; include adversarial samples and retest after retraining or new data sources.

To map GenAI risks (NIST AI 600-1), consider: confabulation, data privacy, information security, information integrity, harmful bias, human-AI configuration (over-reliance), intellectual property, value chain/component integration, dangerous or abusive content, CBRN information, and environmental impact. Keep only those that apply.

## Evaluation and operations

Maintain representative, versioned typical/edge/ambiguous/adversarial/refusal cases. Evaluate task success, grounding, policy compliance, tool arguments, action outcomes, latency, and cost. Test direct/indirect injection, leakage, unsafe tools, malformed output, refusal bypass, and multi-step failure. Compare model/prompt/retrieval/tool changes to a baseline. Monitor drift and define thresholds, human review, rollback, and change management.

Consult exact current provider docs for API semantics, permissions, retention, availability, and deployment. Provider docs do not establish comparative quality.
