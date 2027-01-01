# UECS 2.0 — 460-concept crosswalk (Part 3: concepts 219–326)

**Status:** Working crosswalk; mappings are candidate coverage, not proof of complete verification.  
**Source:** User-supplied numbered catalogue. Original numbering and labels are preserved.  
**Baseline:** 264 UECS 2.0 tests on `uecs-2.0-architecture`.

## Crosswalk

| # | Original concept | Classification | Candidate UECS test mapping / rationale |
|---:|---|---|---|
| 219 | Agent Runtime Architecture | Partial | AI-09; AI-10; AI-28; ARCH-04 |
| 220 | Agent Execution Loops | Mapped | AI-09; AI-21; AI-30 |
| 221 | ReAct (Reasoning and Acting) | Concept | Agent reasoning pattern; assess with AI-09; AI-23; AI-24 |
| 222 | Plan-and-Execute Architecture | Partial | AI-09; AI-22; AI-30 |
| 223 | Agent State Machines | Partial | AI-09; AI-22; AI-30; DATA-20 |
| 224 | Agent Lifecycle Management | Partial | AI-09; AI-30; AI-31 |
| 225 | Agent Runtime Isolation | Mapped | AI-28; AI-10; SEC-32 |
| 226 | Agent Scheduling & Dispatching | Partial | AI-09; AI-21; PERF-05 |
| 227 | Concurrent Agent Execution | Partial | AI-09; AI-22; CORE-12 |
| 228 | Agent Process Supervision | Partial | AI-30; AI-21; OPS-08 |
| 229 | Agent Termination & Cancellation | Mapped | AI-30; AI-21 |
| 230 | Agent Execution Budgets | Mapped | AI-12; AI-21; COST-09 |
| 231 | Agent Step Limits & Loop Detection | Mapped | AI-21; AI-30 |
| 232 | Runtime Sandboxing | Mapped | AI-28; SEC-32 |
| 233 | Context Engineering | Partial | AI-04; AI-05; AI-15; AI-38 |
| 234 | Context Assembly Pipelines | Partial | AI-04; AI-05; DATA-11 |
| 235 | Context Window Optimization | Partial | AI-12; AI-05; AI-18 |
| 236 | Context Compression | Partial | AI-12; AI-05 |
| 237 | Context Compaction | Partial | AI-05; AI-12 |
| 238 | Context Prioritization | Partial | AI-04; AI-05; AI-38 |
| 239 | Contextual Retrieval | Mapped | AI-04; AI-01 |
| 240 | Contextual Relevance Scoring | Partial | AI-04; AI-38; AI-23 |
| 241 | Context Provenance | Partial | DATA-06; DATA-14; GOV-06; AI-15 |
| 242 | Context Versioning | Partial | DATA-07; DATA-20; AI-19 |
| 243 | Context Isolation | Partial | SEC-23; AI-10; AI-15 |
| 244 | Context Propagation | Partial | AI-05; AI-22; DATA-11 |
| 245 | Context Injection & Grounding | Mapped | AI-02; AI-03; AI-04; AI-15 |
| 246 | Context Freshness & Expiration | Partial | DATA-09; DATA-20; AI-04 |
| 247 | Context Conflict Resolution | Partial | DATA-01; DATA-20; AI-02 |
| 248 | Context Graphs | Partial | DATA-01; DATA-07; AI-04; AI-38 |
| 249 | Short-Term Agent Memory | Partial | AI-05; AI-20 |
| 250 | Long-Term Agent Memory | Partial | AI-05; AI-20; DATA-09 |
| 251 | Episodic Memory | Partial | AI-05; AI-20; AI-04 |
| 252 | Semantic Memory | Partial | AI-05; AI-04; AI-20 |
| 253 | Procedural Memory | Partial | AI-05; AI-20; AI-08 |
| 254 | Working Memory | Partial | AI-05; AI-12; AI-21 |
| 255 | Memory Consolidation | Partial | AI-20; DATA-11; DATA-01 |
| 256 | Memory Retrieval & Ranking | Mapped | AI-04; AI-05; AI-38 |
| 257 | Memory Decay & Forgetting | Partial | AI-05; DATA-09; DATA-20 |
| 258 | Memory Deduplication | Partial | DATA-01; DATA-02; AI-20 |
| 259 | Memory Provenance | Partial | DATA-06; DATA-14; GOV-06; AI-15 |
| 260 | Cross-Session Memory | Partial | AI-05; AI-20; DATA-09 |
| 261 | Shared Multi-Agent Memory | Partial | AI-22; AI-05; SEC-23; DATA-18 |
| 262 | Tool Discovery | Partial | AI-08; AI-29; AI-26 |
| 263 | Dynamic Tool Selection | Mapped | AI-08; AI-09; AI-10 |
| 264 | Tool Registry & Catalogues | Partial | AI-26; AI-29; GOV-05 |
| 265 | Tool Schema Design | Mapped | AI-16; AI-08; CORE-10 |
| 266 | Tool Calling Protocols | Mapped | AI-08; AI-29; SEC-37 |
| 267 | Tool Execution Sandboxing | Mapped | AI-28; AI-10; SEC-32 |
| 268 | Tool Permissioning | Mapped | AI-10; AI-27; SEC-04 |
| 269 | Tool Authorization | Mapped | AI-10; AI-27; SEC-04 |
| 270 | Tool Result Validation | Mapped | AI-08; AI-16; CORE-11 |
| 271 | Tool Output Normalization | Partial | AI-16; AI-08; CORE-10 |
| 272 | Tool Chaining | Partial | AI-08; AI-09; AI-21 |
| 273 | Tool Composition | Partial | AI-08; AI-09; AI-22 |
| 274 | Tool Execution Timeouts | Mapped | AI-18; PERF-14 |
| 275 | Tool Execution Retries | Partial | PERF-19; AI-18; AI-21 |
| 276 | Tool Versioning | Partial | CORE-24; AI-26; AI-29 |
| 277 | Tool Reliability Scoring | Partial | AI-08; AI-38; AI-23 |
| 278 | Tool Lifecycle Management | Partial | AI-26; AI-29; GOV-05 |
| 279 | Model Context Protocol (MCP) | Mapped | AI-29; AI-26; SEC-18 |
| 280 | MCP Client & Server Architecture | Mapped | AI-29; SEC-05; SEC-32 |
| 281 | MCP Resources, Prompts & Tools | Mapped | AI-29; AI-08; AI-16 |
| 282 | MCP Transport Mechanisms | Partial | AI-29; SEC-37; RE-05 |
| 283 | MCP Capability Negotiation | Partial | AI-29; AI-16; CORE-10 |
| 284 | MCP Authorization & Security | Mapped | AI-29; AI-10; AI-27; SEC-04 |
| 285 | Agent-to-Agent Protocol (A2A) | Partial | AI-22; AI-27; AI-26 |
| 286 | Agent Cards & Capability Discovery | Partial | AI-22; AI-26; AI-16 |
| 287 | Agent Task Lifecycle | Partial | AI-09; AI-22; AI-30 |
| 288 | Agent Handoffs | Mapped | AI-22; AI-09 |
| 289 | Agent Communication Protocols | Partial | AI-22; SEC-37; RE-05 |
| 290 | Agent Identity & Authentication | Mapped | AI-27; AI-10; SEC-03 |
| 291 | Agent Federation | Partial | AI-27; AI-22; SEC-28 |
| 292 | Agent Protocol Versioning | Partial | CORE-24; AI-29; AI-26 |
| 293 | Agent-to-Tool Interoperability | Mapped | AI-08; AI-29; CORE-10 |
| 294 | Protocol Gateway & Translation Layers | Partial | AI-29; SEC-05; CORE-10 |
| 295 | Multi-Agent Orchestration | Mapped | AI-22; AI-09; AI-30 |
| 296 | Hierarchical Agent Architecture | Partial | AI-22; AI-09 |
| 297 | Supervisor Agent Pattern | Partial | AI-22; AI-09; AI-30 |
| 298 | Coordinator-Worker Pattern | Partial | AI-22; AI-09; CORE-12 |
| 299 | Swarm Architecture | Partial | AI-22; AI-09; AI-21 |
| 300 | Collaborative Agent Planning | Partial | AI-22; AI-09; AI-23 |
| 301 | Agent Delegation | Mapped | AI-27; AI-10; AI-22 |
| 302 | Agent Negotiation | Partial | AI-22; AI-24; AI-23 |
| 303 | Agent Consensus | Partial | AI-22; AI-23; AI-24 |
| 304 | Agent Handoff Management | Mapped | AI-22; AI-09; AI-30 |
| 305 | Shared Task Coordination | Partial | AI-22; AI-09; CORE-12 |
| 306 | Inter-Agent State Synchronization | Partial | AI-22; DATA-10; DATA-20 |
| 307 | Agent Dependency Graphs | Partial | AI-22; AI-09; AI-21 |
| 308 | Parallel Agent Workflows | Partial | AI-22; CORE-12; PERF-05 |
| 309 | Multi-Agent Conflict Resolution | Partial | AI-22; AI-23; AI-24 |
| 310 | Agent Communication Overhead | Partial | AI-12; AI-18; AI-22 |
| 311 | Agent Team Failure Recovery | Partial | AI-22; AI-30; PERF-07; PERF-08 |
| 312 | Durable Agent Execution | Partial | AI-09; AI-30; OPS-05 |
| 313 | Execution Checkpointing | Partial | AI-30; DATA-01; OPS-05 |
| 314 | State Persistence & Recovery | Partial | DATA-01; DATA-10; OPS-05 |
| 315 | Workflow Resumption | Partial | AI-30; DATA-10; OPS-05 |
| 316 | Human-in-the-Loop Interrupts | Mapped | AI-11; AI-30 |
| 317 | Approval Gates | Mapped | AI-11; AI-36; AI-10 |
| 318 | Long-Running Agent Workflows | Partial | AI-09; AI-18; AI-30 |
| 319 | Workflow Replay | Partial | AI-23; AI-30; DATA-20 |
| 320 | Deterministic Workflow Orchestration | Partial | AI-09; AI-23; CORE-27 |
| 321 | Workflow Compensation | Partial | DATA-10; AI-30; CORE-11 |
| 322 | Workflow Versioning | Partial | CORE-24; AI-19; DATA-07 |
| 323 | Task Queues & Dispatch | Partial | PERF-21; AI-09; OPS-03 |
| 324 | Asynchronous Agent Jobs | Partial | AI-09; AI-18; PERF-21 |
| 325 | Agent Workflow Scheduling | Partial | AI-09; AI-21; OPS-03 |
| 326 | Execution History & State Inspection | Partial | AI-09; AI-30; OPS-18; GOV-06 |

## Review notes

- Agent runtime, context, memory, tool, protocol, orchestration, and durable-execution concepts have related coverage in the existing AI and data tests. However, many are only partially represented by broad test titles.
- Particularly important detailed-specification reviews: context provenance and tenant isolation; memory poisoning and deletion; tool discovery and registry trust; MCP transport and authorization; agent identity propagation and revocation; multi-agent conflict handling; checkpoint consistency; replay determinism; and compensation after partial side effects.
- Do not interpret a mapping to AI-29 or AI-27 as blanket coverage of every MCP or agent identity concern. Detailed acceptance criteria are required.
- No new test IDs are proposed in this part.

## Next part

Part 4: concepts 327–460, followed by the final coverage-gap and count reconciliation.
