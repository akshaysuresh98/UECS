# UECS 2.0 — 460-concept crosswalk (Part 4: concepts 327–460)

**Status:** Working crosswalk; mappings are candidate coverage, not proof of complete verification.  
**Source:** User-supplied numbered catalogue. Original numbering and labels are preserved.  
**Baseline:** 264 UECS 2.0 tests on `uecs-2.0-architecture`.

## Crosswalk

| # | Original concept | Classification | Candidate UECS test mapping / rationale |
|---:|---|---|---|
| 327 | Agent Evaluation Frameworks | Mapped | AI-01; AI-23; AI-34 |
| 328 | Task Completion Evaluation | Mapped | AI-01; AI-09; AI-23 |
| 329 | Trajectory Evaluation | Partial | AI-09; AI-23; AI-38 |
| 330 | Tool Selection Accuracy | Mapped | AI-08; AI-01; AI-23 |
| 331 | Tool Execution Accuracy | Mapped | AI-08; AI-01; AI-23 |
| 332 | Reasoning Trace Evaluation | Partial | AI-23; AI-24; AI-09 |
| 333 | Context Retrieval Evaluation | Mapped | AI-04; AI-01; AI-38 |
| 334 | Memory Retrieval Evaluation | Partial | AI-04; AI-05; AI-38 |
| 335 | Multi-Agent Evaluation | Mapped | AI-22; AI-01; AI-23 |
| 336 | LLM-as-a-Judge | Mapped | AI-23 |
| 337 | Agent Benchmarking | Partial | AI-01; AI-23; AI-34 |
| 338 | Adversarial Agent Testing | Mapped | AI-13; AI-09; AI-10 |
| 339 | Regression Testing for Agents | Mapped | AI-19; AI-01; CORE-05 |
| 340 | Evaluation Dataset Management | Partial | AI-01; AI-23; DATA-02 |
| 341 | Online Agent Evaluation | Partial | AI-01; AI-32; AI-23 |
| 342 | Agent Quality Scoring | Partial | AI-38; AI-01; AI-23 |
| 343 | Agent Execution Tracing | Partial | AI-09; OPS-18; AI-18 |
| 344 | Agent Trajectory Tracing | Partial | AI-09; AI-23; OPS-18 |
| 345 | LLM Call Tracing | Partial | AI-18; AI-09; OPS-18 |
| 346 | Tool Call Tracing | Partial | AI-08; AI-09; OPS-18 |
| 347 | Agent Handoff Tracing | Partial | AI-22; AI-09; OPS-18 |
| 348 | Token Consumption Tracking | Mapped | AI-12; COST-02; COST-13 |
| 349 | Model Latency Monitoring | Mapped | AI-18; OPS-06; OPS-07 |
| 350 | Agent Cost Attribution | Partial | AI-12; COST-02; COST-13 |
| 351 | Agent Failure Attribution | Partial | AI-09; AI-23; OPS-18 |
| 352 | Reasoning Step Inspection | Partial | AI-23; AI-24; AI-25 |
| 353 | Context Inspection | Partial | AI-05; AI-15; GOV-06 |
| 354 | Memory Access Auditing | Partial | AI-20; GOV-06; OPS-18 |
| 355 | Agent Replay & Debugging | Partial | AI-23; AI-30; DATA-20 |
| 356 | Agent Performance Profiling | Partial | AI-18; AI-12; PERF-06 |
| 357 | Agent Execution Analytics | Partial | AI-01; AI-32; DATA-12 |
| 358 | Prompt Injection Defence | Mapped | AI-03; AI-13; AI-29 |
| 359 | Indirect Prompt Injection | Partial | AI-03; AI-13; AI-29 |
| 360 | Tool Poisoning | Partial | AI-26; AI-29; AI-13 |
| 361 | Malicious Agent Detection | Partial | AI-32; AI-13; AI-27 |
| 362 | Agent Identity Management | Mapped | AI-27; AI-10; SEC-03 |
| 363 | Agent Access Control | Mapped | AI-10; AI-27; SEC-04 |
| 364 | Least-Privilege Agent Execution | Mapped | AI-10; AI-27; AI-28 |
| 365 | Human Authorization for Actions | Mapped | AI-11; AI-36; AI-10 |
| 366 | Agent Permission Boundaries | Mapped | AI-10; AI-27; AI-28 |
| 367 | Untrusted Context Isolation | Partial | AI-03; AI-15; SEC-23 |
| 368 | Secret Leakage Prevention | Mapped | AI-15; SEC-08; SEC-06 |
| 369 | Agent Supply Chain Security | Partial | AI-26; AI-29; SEC-09 |
| 370 | Model Output Validation | Mapped | AI-16; AI-02; AI-17 |
| 371 | Agent Behaviour Guardrails | Mapped | AI-13; AI-10; AI-32 |
| 372 | Agent Policy Enforcement | Partial | AI-10; AI-32; GOV-06 |
| 373 | Agent Audit Trails | Mapped | GOV-06; OPS-18; AI-27 |
| 374 | Agent Trust & Reputation Scoring | Partial | AI-38; AI-32; AI-23 |
| 375 | Model Abstraction Layers | Partial | AI-19; AI-26; COST-10 |
| 376 | Multi-Provider Model Routing | Mapped | AI-19; AI-18; AI-12 |
| 377 | Model Selection Policies | Partial | AI-19; AI-12; AI-01 |
| 378 | Model Fallback Strategies | Mapped | AI-19; AI-18; PERF-14 |
| 379 | Model Cascading | Partial | AI-19; AI-12; AI-18 |
| 380 | Model Load Balancing | Partial | AI-18; AI-19; PERF-05 |
| 381 | Model Capability Routing | Partial | AI-19; AI-01; AI-16 |
| 382 | Model Context Window Routing | Partial | AI-19; AI-12; AI-18 |
| 383 | Model Cost-Based Routing | Partial | AI-12; AI-19; COST-02 |
| 384 | Model Latency-Based Routing | Partial | AI-18; AI-19; AI-12 |
| 385 | Model Quota Management | Mapped | AI-12; AI-21; COST-09 |
| 386 | Model Rate Limit Management | Mapped | AI-18; AI-19; SEC-12 |
| 387 | Structured Output Enforcement | Mapped | AI-16; AI-08 |
| 388 | Constrained Decoding | Partial | AI-16; AI-01 |
| 389 | Model Response Normalization | Partial | AI-16; AI-19; CORE-10 |
| 390 | Model Provider Failover | Mapped | AI-19; AI-18; PERF-15 |
| 391 | Token Budget Allocation | Mapped | AI-12; AI-21; COST-09 |
| 392 | Per-Agent Cost Attribution | Partial | AI-12; COST-02; COST-13 |
| 393 | Per-Task Cost Attribution | Partial | AI-12; COST-02; COST-13 |
| 394 | Agent Compute Budgeting | Mapped | AI-12; AI-21; COST-09 |
| 395 | Tool Invocation Budgets | Partial | AI-10; AI-12; AI-21 |
| 396 | Model Usage Metering | Mapped | AI-12; COST-02; COST-13 |
| 397 | Cost-Aware Planning | Partial | AI-12; AI-09; COST-08 |
| 398 | Adaptive Model Selection | Partial | AI-19; AI-12; AI-07 |
| 399 | Agent Resource Quotas | Mapped | AI-21; AI-12; COST-09 |
| 400 | Agent Concurrency Limits | Partial | AI-21; PERF-05; CORE-12 |
| 401 | Agent Priority Scheduling | Partial | AI-09; AI-21; PERF-05 |
| 402 | Execution Cost Forecasting | Partial | AI-12; COST-07; COST-08 |
| 403 | Cost-Based Workflow Optimization | Partial | AI-12; COST-08; COST-03 |
| 404 | Knowledge Graph Construction | Partial | DATA-01; DATA-07; AI-04 |
| 405 | Entity Resolution | Partial | DATA-02; DATA-03; AI-38 |
| 406 | Entity Linking | Partial | DATA-02; DATA-03; AI-04 |
| 407 | Relationship Extraction | Partial | AI-04; AI-01; DATA-02 |
| 408 | Graph Traversal & Reasoning | Partial | AI-04; AI-01; AI-23 |
| 409 | Graph-Based Retrieval | Partial | AI-04; AI-01 |
| 410 | Hybrid Retrieval | Mapped | AI-04; AI-01; AI-38 |
| 411 | Semantic Reranking | Partial | AI-04; AI-01; AI-23 |
| 412 | Knowledge Graph Synchronization | Partial | DATA-10; DATA-11; DATA-20 |
| 413 | Knowledge Graph Versioning | Partial | DATA-07; DATA-20; AI-19 |
| 414 | Knowledge Conflict Detection | Partial | DATA-01; DATA-20; AI-02 |
| 415 | Incremental Knowledge Updates | Partial | DATA-11; DATA-20; DATA-01 |
| 416 | Data-to-Context Pipelines | Partial | DATA-11; AI-04; AI-05 |
| 417 | Agent Knowledge Grounding | Mapped | AI-02; AI-04; AI-15 |
| 418 | Knowledge Freshness Management | Partial | DATA-20; DATA-09; AI-04 |
| 419 | Coding Agent Architecture | Partial | AI-35; AI-09; ARCH-01 |
| 420 | Repository Understanding & Codebase Indexing | Partial | AI-35; AI-04; OPS-25 |
| 421 | Codebase Context Retrieval | Partial | AI-35; AI-04; AI-05 |
| 422 | Agentic Code Planning | Partial | AI-35; AI-09; AI-23 |
| 423 | Autonomous Code Generation | Partial | AI-35; AI-28; CORE-05 |
| 424 | Multi-File Code Editing | Partial | AI-35; AI-28; CORE-05 |
| 425 | Code Change Validation | Mapped | AI-35; CORE-05; CORE-10 |
| 426 | Automated Test Generation | Partial | AI-35; CORE-02; CORE-03 |
| 427 | Agentic Debugging | Partial | AI-35; AI-23; CORE-05 |
| 428 | Autonomous Code Review | Partial | AI-35; CORE-20; AI-23 |
| 429 | Dependency-Aware Code Modification | Partial | AI-35; SEC-09; COST-06 |
| 430 | Git-Based Agent Workflows | Partial | AI-35; OPS-25; SEC-31 |
| 431 | Branch & Worktree Isolation | Partial | AI-35; AI-28; SEC-32 |
| 432 | Terminal & Shell Tool Execution | Mapped | AI-28; AI-35; SEC-36 |
| 433 | Computer-Use Agent Infrastructure | Partial | AI-28; AI-10; AI-13 |
| 434 | Autonomous Software Development Lifecycle | Partial | AI-35; AI-31; GOV-09 |
| 435 | Agent Feedback Loops | Partial | AI-07; AI-23; AI-32 |
| 436 | Experience-Based Learning | Partial | AI-20; AI-07; AI-34 |
| 437 | Reflection & Self-Correction | Partial | AI-24; AI-23; AI-09 |
| 438 | Self-Evaluation | Mapped | AI-23; AI-01; AI-24 |
| 439 | Adaptive Planning | Partial | AI-09; AI-07; AI-23 |
| 440 | Strategy Selection | Partial | AI-09; AI-01; AI-23 |
| 441 | Skill Acquisition | Partial | AI-26; AI-34; AI-20 |
| 442 | Skill Discovery | Partial | AI-26; AI-29; AI-08 |
| 443 | Skill Registry & Versioning | Partial | AI-26; AI-29; CORE-24 |
| 444 | Skill Composition | Partial | AI-08; AI-09; AI-22 |
| 445 | Skill Execution Sandboxing | Mapped | AI-28; AI-10; SEC-32 |
| 446 | Agent Behaviour Adaptation | Partial | AI-07; AI-19; AI-24 |
| 447 | Continuous Agent Improvement | Partial | AI-07; AI-19; AI-23; AI-32 |
| 448 | Multimodal Context Processing | Partial | AI-33; AI-04; AI-05 |
| 449 | Vision-Based Agent Reasoning | Partial | AI-33; AI-01; AI-13 |
| 450 | Audio Input & Output Processing | Mapped | AI-33; AI-01 |
| 451 | Speech-to-Action Pipelines | Partial | AI-33; AI-10; AI-11 |
| 452 | Document Intelligence | Partial | AI-33; SEC-29; AI-04 |
| 453 | Video Understanding | Mapped | AI-33; AI-01 |
| 454 | Multimodal Embeddings | Partial | AI-33; AI-04; AI-01 |
| 455 | Cross-Modal Retrieval | Partial | AI-33; AI-04; AI-01 |
| 456 | Spatial & Temporal Reasoning | Partial | AI-33; AI-01; DATA-20 |
| 457 | Real-Time Agent Interaction | Partial | AI-18; AI-33; SEC-37 |
| 458 | Streaming Agent Responses | Partial | AI-18; AI-33; SEC-37 |
| 459 | Multimodal Tool Execution | Partial | AI-33; AI-08; AI-28 |
| 460 | Multimodal Memory | Partial | AI-33; AI-05; AI-20 |

## Review notes

- Agent evaluation and security have comparatively direct mappings in the existing AI catalogue. Tracing, detailed cost attribution, knowledge graph quality, coding-agent lifecycle and multimodal memory often have only partial coverage.
- Priority specification reviews include judge reliability and benchmark validity; trace completeness and sensitive-context redaction; per-task cost reconciliation; entity resolution ground truth; graph temporal consistency and provenance; coding-agent repository/worktree boundaries; and multimodal cross-modal retrieval evaluation.
- Existing AI-33 is broad. It should not be assumed to fully cover every modality, modality-specific safety concern, synchronization, or cross-modal failure mode without explicit test cases.
- No new test IDs are proposed in this part.

## Completion status

This part completes the item-by-item candidate mapping for concepts 327–460. Combined with Parts 1–3, the four crosswalk files cover the supplied numbering range 1–460. The consolidated deduplication decision and proposed-test gap register remain separate review steps.
