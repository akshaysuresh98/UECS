# UECS source register

**Audit date: 2026-12-15** (re-audit of the 2026-12-14 register). Audited means the named primary/maintainer page was inspected on that date for stated use; it is not exhaustive conformance or proof of target security. Recheck living docs.

| ID | Source and URL | Version/date | Audit status and use |
|---|---|---|---|
| OAI-01 | [OpenAI Build skills](https://developers.openai.com/plugins/build/skills) | Living, unversioned | Audited skill format, routing, resources, eval guidance |
| OAI-02 | [OpenAI Skills safety](https://developers.openai.com/api/docs/guides/tools-skills) | Living | Audited privileged-instruction risk/approval guidance |
| OAI-03 | [OpenAI skill evals](https://developers.openai.com/blog/eval-skills) | Exact article date not shown | Audited activation, negative control, edge cases |
| OAI-04 | [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) | Living | Audited tool loop and limits |
| OAI-05 | [OpenAI agent guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) | 2026-01-15 | Audited agent selection/design, guardrail types, human-intervention triggers |
| OAI-06 | [Codex reusable skills](https://learn.chatgpt.com/use-cases/reusable-codex-skills) | Living | Audited user skill folder (`~/.codex/skills`) and `$name` invocation |
| ANTH-01 | [Claude Code Security](https://code.claude.com/docs/en/security) | Living | Audited permissions and sandbox |
| ANTH-02 | [Anthropic injection guidance](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) | Living | Audited direct/indirect injection; layered defences |
| ANTH-03 | [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | Living | Audited loading levels, install paths, skill security |
| SPEC-01 | [Agent Skills specification](https://agentskills.io/specification) | Living | Audited frontmatter limits, folder conventions, 500-line guidance |
| XAI-01 | [xAI function calling](https://docs.grok.com/developers/tools/function-calling) | Living; examples Grok 4.7 | Audited API flow only, not security claims |
| OWASP-01 | [GenAI LLM Top 10](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | 2026 edition; 2026-08-03 | Audited threats/mappings |
| OWASP-02 | [Agentic Applications Top 10](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | 2026 edition; announced 2025-12-09 | Audited edition; category detail needs full guide |
| OWASP-03 | [ASVS](https://asvs.owasp.org/) | 5.0.0, 2025-05-30 | Audited security requirements/version |
| OWASP-04 | [API Security Top 10](https://api-security.owasp.org/) | 2023 | Audited API risk categories |
| NIST-01/02 | [SSDF publications](https://csrc.nist.gov/projects/ssdf/publications) | 1.1 final 2022-02-03; 1.2 draft 2025-12-17 | Audited status/practices; draft is not final |
| NIST-03 | [SP 800-218A](https://doi.org/10.6028/NIST.SP.800-218A) | Final 2024-07-26 | Audited AI secure-development profile |
| NIST-04 | [AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | 1.0 final (2023); draft 2.0 revision released 2026-12-09, comments to 2027-02-08 | Audited status; the draft is not final |
| NIST-05 | [AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) | 2024-07-26; page updated 2026-04-08 | Audited GenAI profile and its 12 risk categories |
| CLOUD-01 | [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/) and [release notes](https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.html) | Updated 2026-11-16 | Audited current framework |
| CLOUD-02 | [Google Cloud framework](https://docs.cloud.google.com/architecture/framework?hl=en) | Reviewed 2026-10-13 | Audited overview |
| CLOUD-03 | [Google AI/ML perspective](https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml) | Reviewed 2026-10-29 | Audited AI workload guidance |
| CLOUD-04 | [Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/what-is-well-architected-framework) | Living | Audited pillars; Azure-specific |
| DEV-01 | [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) | Living | Audited token/secrets/supply-chain controls |
| DEV-02 | [Docker Engine security](https://docs.docker.com/engine/security/) | Living | Audited isolation/capabilities |
| DEV-03 | [Git revert](https://git-scm.com/docs/git-revert) | Current docs | Audited revert vs reset/restore |
| VIBE-01 | [CSA research note: vibe coding security debt](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/04/CSA_research_note_ai_codegen_vulnerability_debt_20260406-csa-styled.pdf) | 2026-04-06; not officially CSA-reviewed | Audited common AI-codegen failures (authorization, BaaS access rules, secrets, slopsquatting) and recommendations; cites secondary studies |
| VIBE-02 | [Package hallucinations by code LLMs](https://arxiv.org/html/2406.10279v3) | arXiv v3, 2025-03-02 (preprint) | Audited hallucinated-package rates (about 5% commercial, 22% open-source) and persistence |
| VIBE-03 | [Supabase: Securing your API](https://supabase.com/docs/guides/api/securing-your-api) | Living | Audited RLS on exposed tables, grants, anon vs secret keys, functions |
| VIBE-04 | [Firebase: Avoid insecure rules](https://firebase.google.com/docs/rules/insecure-rules) | Living | Audited open-access and owner-only rule patterns |
| VIBE-05 | [Field report: 25 AI-built apps](https://dev.to/vibesolutions/i-checked-25-ai-built-apps-for-security-holes-the-same-5-mistakes-every-time-1hjl) | Blog post, date not checked | Practitioner checks (secrets in bundle, RLS, UI-only auth, public buckets, headers); anecdotal, not a study |
| RE-01 | [Ponytail rules](https://github.com/DietrichGebert/ponytail/blob/main/AGENTS.md) and [releases](https://github.com/DietrichGebert/ponytail/releases) | v5.4.0, 2026-12-12 (not re-confirmed on 2026-12-15) | Audited reuse/root cause/minimal dependencies, closing skipped/risk line; maintainer guidance |
| RE-02 | [Ghidra guide](https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GettingStarted.md) and [releases](https://github.com/NationalSecurityAgency/ghidra/releases) | 12.2, 2026-10-22 (not re-confirmed on 2026-12-15); guide requires JDK 25 | Audited guide; review advisories |
| RE-03 | [mitmproxy](https://docs.mitmproxy.org/stable/) | Stable, unversioned | Audited purpose; authorization separate |
| RE-04 | [Playwright](https://playwright.dev/docs/release-notes) and [intro](https://playwright.dev/docs/intro) | Docs show v1.66 (was v1.56); date not shown; Node 22/24/26 | Audited authorized browser tests |
| RE-05 | [Wireshark User Guide](https://www.wireshark.org/docs/wsug_html/) | 5.1.0 | Audited index; match installed version |
| RE-06 | [Frida releases](https://frida.re/news/) | 17.32.0, 2026-12-15 (was 17.29.0) | Audited instrumentation; authorized use only |
| RE-07 | [JADX releases](https://github.com/skylot/jadx/releases) | 1.5.7, 2026-11-18 (not re-confirmed on 2026-12-15) | Audited Android analysis; output is approximate |

## Sources for the test catalogue

Used to write the steps, pass evidence, and added tests in `tests-*.md`. Same audit date and meaning as above.

| ID | Source and URL | Version/date | Audit status and use |
|---|---|---|---|
| CAT-01 | [ISO/IEC 25010](https://www.iso.org/standard/78176.html) | 2023 edition | Nine quality characteristics, including the new Safety, Interaction capability, and Flexibility; basis for COST-11 and GOV-07 |
| CAT-02 | [OWASP Top 10](https://owasp.org/Top10/2025/) | 2025 edition | A01 to A10, including Software Supply Chain Failures and Mishandling of Exceptional Conditions; basis for SEC-09, SEC-17, SEC-21 |
| CAT-03 | [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) | Stable v4.2; newer version in development | Penetration, session, business-logic, and payment tests |
| CAT-04 | [OWASP API4:2023 Unrestricted Resource Consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/) | 2023 | Rate limits and provider spend caps for SEC-12 and COST-02 |
| CAT-05 | [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Living | Secrets Management, Webhook Security, and Bot Management and Anti-Automation sheets for SEC-08, SEC-12, SEC-18 |
| CAT-06 | [OWASP MASVS](https://mas.owasp.org/MASVS/) | MASVS 2.1.0 (2024-01); MASTG 2.0.0 (2026-07-04) | Mobile control groups for SEC-22 and RE-12 |
| CAT-07 | [OWASP AI Testing Guide](https://owasp.org/www-project-ai-testing-guide/) | v1, 2025-11-26 | AI red-team and leakage tests |
| CAT-08 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Recommendation 2023-10-05, updated 2024-12-12; WCAG 3 still a draft | UX-02 target is level AA |
| CAT-09 | [Grafana k6 test types](https://grafana.com/docs/k6/latest/testing-guides/test-types/) | Living | Smoke, average-load, stress, soak, spike, breakpoint for PERF tests |
| CAT-10 | [Core Web Vitals](https://web.dev/articles/vitals) | Living | LCP 2.5 s, INP 200 ms, CLS 0.1 at the 75th percentile for PERF-12 |
| CAT-11 | [Google SRE error budget policy](https://sre.google/workbook/error-budget-policy/) | SRE Workbook | 4-week window and release freeze when the budget is spent, for OPS-09 |
| CAT-12 | [Principles of Chaos Engineering](https://principlesofchaos.org/) | Living | Steady state, real-world events, small blast radius, automation, for PERF-10 |
| CAT-13 | [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Final, April 2025 | Incident response practice for OPS-08 |
| CAT-14 | [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) | Final, 2008 | Security testing and assessment method for SEC-01, SEC-02 |
| CAT-15 | [SLSA](https://slsa.dev/spec/v1.2/) | v1.2, 2025-11-24, adds Source track | Build provenance for SEC-09 and RE-09 |
| CAT-16 | [MITRE ATLAS](https://atlas.mitre.org/) | Monthly releases; data seen 2026.07 | AI attack techniques for AI-13 and AI-20 |
| CAT-17 | [DORA metrics](https://dora.dev/) | Living | Five delivery metrics for OPS-19 |
| CAT-18 | India Digital Personal Data Protection Rules, 2025 | Notified 2025-11-13; staged dates to 2027-05-13 | Notice, consent, security, breach, retention, and erasure duties for DATA-06 and GOV-02; dates taken from a law-firm summary, so check the official MeitY text before relying on them |
| CAT-19 | [Ragas metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) | Living | Context precision and recall, faithfulness, response relevancy, tool call accuracy, for AI-04 and AI-08 |
| CAT-20 | [OpenAI evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices) | Living | Eval-driven development, continuous evals, model-grader bias, for AI-01, AI-07, AI-23 |
| CAT-21 | [Anthropic: define success criteria and build evals](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) | Living | Specific and measurable criteria; code, then model, then human grading |
| CAT-22 | [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Engineering post | Capability vs regression evals, outcome grading, clean environments, start with 20 to 50 tasks, for AI-09 |
| CAT-23 | xAI Grok 4.7 model card | 2026-09-21 | Abuse, jailbreak, dual-use, honesty, sycophancy, and over-refusal evaluation areas for AI-13, AI-17, AI-24; it has no prompt-injection section |
| CAT-24 | [Stripe webhooks](https://docs.stripe.com/webhooks) and [API key best practices](https://docs.stripe.com/keys-best-practices) | Living | Signature on raw body, 5-minute tolerance, duplicate events, key rotation, for SEC-08 and SEC-13 |
| CAT-25 | [Razorpay payment verification](https://razorpay.com/docs/payments/payment-gateway/web-integration/standard/integration-steps/) | Living | Server-created order and HMAC-SHA256 signature check, for SEC-13 |
| CAT-26 | [OpenSSF Scorecard](https://scorecard.dev/), [FinOps Framework](https://www.finops.org/framework/), [Pact](https://docs.pact.io/), [GitHub push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) | Living | Dependency risk, cost practice, contract tests, and secret blocking |

OWASP-01/02 landing pages give edition and date but not the category list; read the downloadable guide before citing category IDs. "Not re-confirmed" means the 2026-12-15 fetch returned an older cached page, so the earlier value stands unverified. Cloud/provider docs are specific to those platforms. Ponytail benchmark claims are project-reported, not independent proof. Tool docs do not authorize target inspection.
