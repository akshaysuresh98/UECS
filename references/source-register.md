# UECS source register

**Audit date: 2026-12-22** (re-audit of the 2026-12-15 register). Audited means the named primary/maintainer page was inspected on that date for stated use; it is not exhaustive conformance or proof of target security. Recheck living docs.

`python3 scripts/check_sources.py` opens every link here and fails when one is gone or this audit is over 90 days old. A link that opens does not prove the version beside it is still right, so read the page again when you re-audit.

| ID | Source and URL | Version/date | Audit status and use |
|---|---|---|---|
| OAI-01 | [OpenAI Build skills](https://developers.openai.com/plugins/build/skills) | Living, unversioned | Audited skill format, routing, resources, eval guidance |
| OAI-02 | [OpenAI Skills safety](https://developers.openai.com/api/docs/guides/tools-skills) | Living | Audited privileged-instruction risk/approval guidance |
| OAI-03 | [OpenAI skill evals](https://developers.openai.com/blog/eval-skills) | Exact article date not shown | Audited activation, negative control, edge cases |
| OAI-04 | [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) | Living | Audited tool loop and limits |
| OAI-05 | [OpenAI agent guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) | 2026-01-15 | Audited agent selection/design, guardrail types, human-intervention triggers |
| OAI-06 | [Codex skills](https://learn.chatgpt.com/docs/build-skills) and [reusable skills example](https://learn.chatgpt.com/use-cases/reusable-codex-skills) | Living | Audited skill folders (`.agents/skills` in a repository, `$HOME/.agents/skills` for one user) and `$name` invocation. The older example page still says `~/.codex/skills` |
| ANTH-01 | [Claude Code Security](https://code.claude.com/docs/en/security) | Living | Audited permissions and sandbox |
| ANTH-02 | [Anthropic injection guidance](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) | Living | Audited direct/indirect injection; layered defences |
| ANTH-03 | [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | Living | Audited loading levels, install paths, skill security |
| SPEC-01 | [Agent Skills specification](https://agentskills.io/specification) | Living | Audited frontmatter limits, folder conventions, 500-line guidance |
| XAI-01 | [xAI function calling](https://docs.grok.com/developers/tools/function-calling) | Living; examples Grok 4.7; docs now carry the SpaceXSI name | Audited API flow only, not security claims |
| OWASP-01 | [GenAI LLM Top 10](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | 2026 edition; 2026-08-03 | Audited threats/mappings |
| OWASP-02 | [Agentic Applications Top 10](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | 2026 edition; announced 2025-12-09 | Audited edition; category detail needs full guide |
| OWASP-03 | [ASVS](https://asvs.owasp.org/) | 5.0.0, 2025-05-30 | Audited security requirements/version |
| OWASP-04 | [API Security Top 10](https://api-security.owasp.org/) | 2023 | Audited API risk categories |
| NIST-01/02 | [SSDF publications](https://csrc.nist.gov/projects/ssdf/publications) | 1.1 final 2022-02-03; 1.2 draft 2025-12-17 | Audited status/practices; draft is not final |
| NIST-03 | [SP 800-218A](https://doi.org/10.6028/NIST.SP.800-218A) | Final 2024-07-26 | Audited AI secure-development profile |
| NIST-04 | [AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | 1.0 final (2023); draft 2.0, renamed Super Intelligence Risk Management Framework (SI RMF), released 2026-12-09, comments to 2027-02-08 | Audited status; the draft is not final |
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
| VIBE-05 | [Field report: 25 AI-built apps](https://dev.to/vibesolutions/i-checked-25-ai-built-apps-for-security-holes-the-same-5-mistakes-every-time-1hjl) | Blog post, 2026-07-14 | Practitioner checks (secrets in bundle, RLS, UI-only auth, public buckets, headers); anecdotal, not a study |
| TOOL-01 | [Ponytail rules](https://github.com/DietrichGebert/ponytail/blob/main/AGENTS.md) and [releases](https://github.com/DietrichGebert/ponytail/releases) | v5.4.0, 2026-12-12 | Audited reuse/root cause/minimal dependencies, closing skipped/risk line; maintainer guidance |
| TOOL-02 | [Ghidra guide](https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GettingStarted.md) and [releases](https://github.com/NationalSecurityAgency/ghidra/releases) | 12.2, 2026-10-22; guide requires JDK 25 | Audited guide; review advisories |
| TOOL-03 | [mitmproxy](https://docs.mitmproxy.org/stable/) | 12.3.2, 2026-12-15 | Audited purpose; authorization separate |
| TOOL-04 | [Playwright](https://playwright.dev/docs/release-notes) and [intro](https://playwright.dev/docs/intro) | 1.66.1, 2026-12-18; Node 22/24/26 | Audited authorized browser tests |
| TOOL-05 | [Wireshark User Guide](https://www.wireshark.org/docs/wsug_html/) | 5.1.0 | Audited index; match installed version |
| TOOL-06 | [Frida releases](https://frida.re/news/) | 17.32.2 on the news page; newest GitHub release 17.32.1, 2026-12-16 | Audited instrumentation; authorized use only |
| TOOL-07 | [JADX releases](https://github.com/skylot/jadx/releases) | 1.5.7, 2026-11-18 | Audited Android analysis; output is approximate |

## Sources for the test catalogue

Used to write the steps, pass evidence, and added tests in `tests-*.md`. Same audit date and meaning as above; CAT-57 to CAT-68 were added and read on 2026-12-24, some from copies saved up to eight weeks earlier. CAT-69 to CAT-80 were added and read on 2026-12-28; a date is given where the copy was older.

| ID | Source and URL | Version/date | Audit status and use |
|---|---|---|---|
| CAT-01 | [ISO/IEC 25010](https://www.iso.org/standard/78176.html) | 2023 edition; the page refuses scripts, so not re-opened on 2026-12-22 | Nine quality characteristics, including the new Safety, Interaction capability, and Flexibility; basis for COST-11 and GOV-07 |
| CAT-02 | [OWASP Top 10](https://top10.owasp.org/2025/) | 2025 edition | A01 to A10, including Software Supply Chain Failures and Mishandling of Exceptional Conditions; basis for SEC-09, SEC-17, SEC-21 |
| CAT-03 | [OWASP Web Security Testing Guide](https://owasp.org/projects/web-security-testing-guide) | Stable v4.2; 5.0 in development | Penetration, session, business-logic, client-side, and payment tests |
| CAT-04 | [OWASP API4:2023 Unrestricted Resource Consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/) | 2023 | Rate limits and provider spend caps for SEC-12 and COST-02 |
| CAT-05 | [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Living | Secrets Management, Webhook Security, and Bot Management sheets for SEC-08, SEC-12, SEC-18; [MCP Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) for AI-29; [Subdomain Takeover](https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html) for SEC-26; [File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) for SEC-29; [GraphQL](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html) and [WebSocket](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html) for SEC-37 |
| CAT-06 | [OWASP MASVS](https://mas.owasp.org/MASVS/) | MASVS 2.1.0 (2024-01); MASTG 2.0.0 (2026-06-30) | Mobile control groups for SEC-22 and RE-12 |
| CAT-07 | [OWASP AI Testing Guide](https://owasp.org/projects/ai-testing-guide) | v1, 2025-11-26 | AI red-team and leakage tests |
| CAT-08 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Recommendation 2023-10-05, updated 2024-12-12; WCAG 3 still a draft | UX-02 target is level AA |
| CAT-09 | [Grafana k6 test types](https://grafana.com/docs/k6/latest/testing-guides/test-types/) | Living | Smoke, average-load, stress, soak, spike, breakpoint for PERF tests |
| CAT-10 | [Core Web Vitals](https://web.dev/articles/vitals) | Living | LCP 2.5 s, INP 200 ms, CLS 0.1 at the 75th percentile for PERF-12 |
| CAT-11 | [Google SRE error budget policy](https://sre.google/workbook/error-budget-policy/) | SRE Workbook | 4-week window and release freeze when the budget is spent, for OPS-09 |
| CAT-12 | [Principles of Chaos Engineering](https://principlesofchaos.org/) | Living | Steady state, real-world events, small blast radius, automation, for PERF-10 |
| CAT-13 | [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Final, April 2025 | Incident response practice for OPS-08 |
| CAT-14 | [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) | Final, 2008 | Security testing and assessment method for SEC-01, SEC-02 |
| CAT-15 | [SLSA](https://slsa.dev/spec/v1.2/) | v1.2, 2025-11-24, adds Source track | Build provenance for SEC-09 and RE-09 |
| CAT-16 | [MITRE ATLAS](https://atlas.mitre.org/) | v2026.11, 2026-11-27; monthly releases | AI attack techniques for AI-13 and AI-20 |
| CAT-17 | [DORA metrics](https://dora.dev/guides/dora-metrics/) | Living | Five delivery metrics for OPS-19 |
| CAT-18 | [India Digital Personal Data Protection Rules, 2025](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190655) | Government notice: notified 2025-11-14, 18-month phase-in | Notice, consent (verifiable parental consent for children), security, breach, retention, and erasure duties for DATA-06, GOV-02, and ABUSE-11. Law-firm summaries put consent managers at 2026-11-13 and most duties at 2027-05-13; check the gazette before relying on those two dates |
| CAT-19 | [Ragas metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) | Living | Context precision and recall, faithfulness, response relevancy, tool call accuracy, for AI-04 and AI-08 |
| CAT-20 | [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | Living | Eval-driven development, continuous evals, model-grader bias, for AI-01, AI-07, AI-23 |
| CAT-21 | [Anthropic: define success criteria and build evals](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) | Living | Specific and measurable criteria; code, then model, then human grading |
| CAT-22 | [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | 2026-01-09 | Capability vs regression evals, outcome grading, clean environments, start with 20 to 50 tasks, for AI-09 |
| CAT-23 | [xAI Grok 4.7 model card](https://media.x.ai/v1/website/4p7card-5eccc980.pdf) | 2026-09-21 | Jailbreak, dual-use, honesty, sycophancy, and over-refusal evaluation areas for AI-13, AI-17, AI-24; the card does not mention prompt injection |
| CAT-24 | [Stripe webhooks](https://docs.stripe.com/webhooks), [API keys](https://docs.stripe.com/keys), and [key best practices](https://docs.stripe.com/keys-best-practices) | Living | Signature on raw body, 5-minute tolerance, duplicate events, `sk_` and `rk_` keys both secret, key rotation, for SEC-08 and SEC-13 |
| CAT-25 | [Razorpay payment verification](https://razorpay.com/docs/payments/payment-gateway/web-integration/standard/integration-steps/) | Living | Server-created order and HMAC-SHA256 signature check, for SEC-13 |
| CAT-26 | [OpenSSF Scorecard](https://scorecard.dev/), [FinOps Framework](https://www.finops.org/framework/), [Pact](https://docs.pact.io/), [GitHub push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) | Living | Dependency risk, cost practice, contract tests, and secret blocking |
| CAT-27 | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) | Final, July 2025 | Password length, breached-password blocklist, no composition rules or forced changes, for SEC-03 |
| CAT-28 | [OWASP Top 10 CI/CD Security Risks](https://owasp.org/projects/top-10-cicd-security-risks) | Living | Pipeline attack paths for SEC-31 |
| CAT-29 | [OWASP Automated Threats to Web Applications](https://owasp.org/projects/automated-threats-to-web-applications) | Living; OAT-001 to OAT-021 | Abuse patterns for the ABUSE tests |
| CAT-30 | [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10) | 2025, beta | MCP risks for AI-29; names may change before the final version |
| CAT-31 | [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) and [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | Specification 2026-07-28 | Token audience, no token passthrough, confused deputy, local servers, for AI-29 |
| CAT-32 | [OWASP AISVS](https://github.com/OWASP/AISVS) | 1.01, 2026-10-16 | AI security requirements for AI-26 to AI-30 and AI-34 |
| CAT-33 | [PCI SSC FAQ on SAQ A eligibility](https://blog.pcisecuritystandards.org/faq-clarifies-new-saq-a-eligibility-criteria-for-e-commerce-merchants) | FAQ 1588 | Payment-page script protection (requirements 6.4.3 and 11.6.1) for SEC-30 |
| CAT-34 | [RFC 9116 security.txt](https://www.rfc-editor.org/info/rfc9116/) and [RFC 6585](https://www.rfc-editor.org/info/rfc6585/) | April 2022; April 2012 | Required `Contact` and `Expires` fields for SEC-34; 429 and `Retry-After` for SEC-12 |
| CAT-35 | [Gmail sender requirements](https://support.google.com/mail/answer/81126) | Living | SPF, DKIM, DMARC, one-click unsubscribe, and spam rate under 0.3% for CORE-21 and SEC-26 |
| CAT-36 | [NIST post-quantum cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography) | FIPS 203, 204, 205, 2024-08-13 | Replacement algorithms for SEC-41 |
| CAT-37 | [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | Living | Platform configuration baselines for SEC-32 |
| CAT-38 | [Electron security](https://www.electronjs.org/docs/latest/tutorial/security) | Living | Desktop app settings for SEC-36 |
| CAT-39 | [npm trusted publishing](https://docs.npmjs.com/trusted-publishers/) and [PyPI trusted publishers](https://docs.pypi.org/trusted-publishers/) | Living | Short-lived OIDC publishing for SEC-31 |
| CAT-40 | [Stripe card testing](https://docs.stripe.com/risk/fraud/card-testing) and [Twilio toll fraud](https://www.twilio.com/docs/verify/preventing-toll-fraud) | Living | Payment and SMS abuse controls for ABUSE-05 and ABUSE-03 |
| CAT-41 | [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/) and [reliable product launches](https://sre.google/sre-book/reliable-product-launches/) | SRE Book | Launch planning, traffic estimates, client behaviour, staged rollout, for the LAUNCH tests and PERF-19 |
| CAT-42 | [AWS operational readiness reviews](https://docs.aws.amazon.com/wellarchitected/latest/operational-readiness-reviews/wa-operational-readiness-reviews.html) | Living | Evidence-based launch questions for LAUNCH-01 |
| CAT-43 | [Cloudflare outage of 18 November 2025](https://blog.cloudflare.com/18-november-2025-outage/) | 2025-11-18 | An oversized generated file, pushed everywhere, stopped a global service; basis for OPS-21 and LAUNCH-05 |
| CAT-44 | [Microsoft SDL practices](https://www.microsoft.com/en-us/securityengineering/sdl/practices) and [CISA Secure by Design pledge](https://www.cisa.gov/securebydesign/pledge) | Living | Programme practices for SEC-34, SEC-38, SEC-39, and GOV-14 |
| CAT-45 | [LINDDUN privacy threat modelling](https://linddun.org/) | Living | Privacy threat types for DATA-14 |
| CAT-46 | [Diagnosing sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) | Microsoft Research article | Split check for DATA-16 |
| CAT-47 | [ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/) | IEEE Big Data, 2017 | Trained-model readiness for AI-34 |
| CAT-48 | [Android vitals](https://developer.android.com/google/play/vitals) | Living | Crash, freeze, memory, and battery thresholds for PERF-22 |
| CAT-49 | [GDPR Article 33](https://gdpr-info.eu/art-33-gdpr/) | Regulation (EU) 2016/679, unofficial copy | 72-hour breach notice for GOV-10 |
| CAT-50 | [EU Cyber Resilience Act reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) | Reporting duties since 2026-09-11; open-source stewards from 2027-12-11 | 24-hour warning, 72-hour notice, and final report for GOV-02 and GOV-10 |
| CAT-51 | [EU AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | Transparency duties since 2026-08-02; high-risk duties from 2027-12-02 and 2028-08-02 | AI-25, GOV-02, and GOV-11 |
| CAT-52 | [EU Digital Services Act](https://digital-strategy.ec.europa.eu/en/policies/digital-services-act) and [Ofcom guide for services](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/guide-for-services) | Living | Reporting, reasons, appeals, and risk assessments for ABUSE-09 and ABUSE-13 |
| CAT-53 | [India IT Rules, 2026 amendment](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2295500) | Amended 2026-02-10; government note 2026-08-06 | 3 hours to act on a court or government order, and labels on AI-generated content, for ABUSE-09 and AI-25 |
| CAT-54 | [US COPPA Rule amendments](https://www.govinfo.gov/content/pkg/FR-2025-04-22/html/2025-05904.htm) | Effective 2025-06-23; most duties due by 2026-04-22 | Children's data and parental consent for ABUSE-11 |
| CAT-55 | [DTSP Safe Framework](https://dtspartnership.org/) | Published as ISO/IEC 25389 | Trust and safety practice for ABUSE-09, ABUSE-13, and ABUSE-14 |
| CAT-56 | [Trivy misconfiguration scanning](https://trivy.dev/docs/latest/scanner/misconfiguration/) | Living | Replaces tfsec, whose maintainers now point to Trivy, for OPS-12 |
| CAT-57 | [Google: optimizing for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) and [structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) | Updated 2026-12-02; 2026-07-10 | No special markup or `llms.txt` needed for Google's AI answers; markup must match what readers see, for UX-13 |
| CAT-58 | [OpenAI crawlers](https://developers.openai.com/api/docs/bots) and [Anthropic crawlers](https://support.claude.com/en/articles/8896518) | Living | Separate `robots.txt` controls for search and training crawlers, for UX-13 |
| CAT-59 | [web.dev image performance](https://web.dev/learn/performance/image-performance) and [Optimize LCP](https://web.dev/articles/optimize-lcp) | Living | Display-size images, `srcset` with `sizes`, WebP and AVIF, lazy loading, for PERF-23 |
| CAT-60 | [GitHub: About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | Living | What a README should tell a newcomer, for GOV-15 |
| CAT-61 | [Next.js data security](https://nextjs.org/docs/app/guides/data-security) and [CVE-2025-29927 advisory](https://github.com/vercel/next.js/security/advisories/GHSA-f82v-jwr5-mffw) | Updated 2026-11-11; fixed in 12.3.5, 13.5.9, 14.2.25, 15.2.3 | Server functions can be called directly and need their own check; middleware is not enough, for SEC-04 and SEC-06 |
| CAT-62 | [PostgreSQL CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html) | Version 19 docs | How row rules apply to new rows. An update rule with only `USING` also checks the new row, so a missing `WITH CHECK` there is not a hole by itself |
| CAT-63 | [Supabase database functions](https://supabase.com/docs/guides/database/functions) and [column-level security](https://supabase.com/docs/guides/database/postgres/column-level-security) | Living | `search_path`, `execute`, and ownership checks in `security definer` functions; a separate table is preferred to column privileges, for row A2 |
| CAT-64 | [Firestore rules behavior](https://firebase.google.com/docs/rules/rules-behavior) and [Convex best practices](https://docs.convex.dev/understanding/best-practices/) | Living | Firestore rules do not carry down to subcollections; public Convex functions can be called by anyone, for row A2 |
| CAT-65 | [Claude Code Action security](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md) | Living | Who can start an agent in a workflow, and which outside text reaches it, for AI-35 |
| CAT-66 | [Semgrep editions compared](https://docs.semgrep.dev/semgrep-pro-vs-oss), [Semgrep metrics](https://docs.semgrep.dev/metrics), and [About the CodeQL CLI](https://docs.github.com/en/code-security/codeql-cli/getting-started-with-the-codeql-cli/about-the-codeql-cli) | Living | What the free Semgrep edition can follow and what it reports back; CodeQL licence limits, for SEC-42 step 5 |
| CAT-67 | [Trivy filesystem scanning](https://trivy.dev/docs/latest/guide/target/filesystem/) and [March 2026 compromise](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23) | Living; 2026-03-19 | Which scans are on by default, and why to pin scanners by commit SHA, for SEC-42 step 5 |
| CAT-68 | [CodeRabbit tool catalog](https://docs.coderabbit.ai/tools/list) | Living | Example of a paid AI review service that also runs scanners, for SEC-42 step 5; not tested by UECS |
| CAT-69 | PostgreSQL: [row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html), [SET](https://www.postgresql.org/docs/current/sql-set.html), [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), and [SQL dump](https://www.postgresql.org/docs/current/backup-dump.html) | Current docs (19) | Who skips row rules, how long a setting lasts, invalid indexes, and roles left out of `pg_dump`, for DATA-05, DATA-18, and OPS-04. The DATA-18 queries were run on PostgreSQL 16 |
| CAT-70 | [PgBouncer features](https://www.pgbouncer.org/features.html) | Living | What transaction pooling does not support, for DATA-18 and DATA-19 |
| CAT-71 | [Supabase API keys](https://supabase.com/docs/guides/getting-started/api-keys) | Living | Secret keys skip row rules and belong in backend code with its own checks, for DATA-18 |
| CAT-72 | [OWASP SSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) | Living | Connect to the checked address, check every answer, no redirects, for SEC-43 |
| CAT-73 | [Unicode UTS 39](https://www.unicode.org/reports/tr39/tr39-19.html) | Revision 19 read; newer ones exist | Look-alike comparison that is never stored or shown, for SEC-45 |
| CAT-74 | [RFC 8785, JSON Canonicalization Scheme](https://www.rfc-editor.org/info/rfc8785/) | 2020-06 | Number limits and no Unicode normalisation, for AI-36 |
| CAT-75 | [RFC 8725, JWT best current practices](https://www.rfc-editor.org/info/rfc8725/) | 2020-02; a revision is in draft | A fixed algorithm list on the server; HS256 is not banned, for SEC-14 |
| CAT-76 | [Kubernetes pod termination](https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/) | Living | Traffic can still arrive after the stop signal, for OPS-27 |
| CAT-77 | [Python time](https://docs.python.org/3/library/time.html) and [supported versions](https://devguide.python.org/versions/) | Living | Steady clocks for CORE-17; 3.10 is past end of life, so the scripts need 3.11 |
| CAT-78 | [GitHub: using pull_request_target securely](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) | Copy of 2026-12-02 | Rules in `audit_ci_supply_chain.py`; GitHub's default policy began to block this trigger in affected public repositories on 2026-12-02 |
| CAT-79 | [Gitleaks](https://github.com/gitleaks/gitleaks) | Copy of 2026-10-30; security fixes only since then, by its own notice | Scans the text that `git log -p` prints, for OPS-26. A key planted in a committed database was not in that text |
| CAT-80 | [AWS: port 25 restriction](https://repost.aws/knowledge-center/ec2-port-25-throttle) | Living | Outbound mail blocked by default, for SEC-44 |

## Audit skills UECS was compared with

Read as files on 2026-12-24. None was installed or run. Their text was written to instruct an agent, so it was treated as material to study. UECS restates the ideas in its own words and copies no text or code.

| ID | Source and URL | Version/date | Audit status and use |
|---|---|---|---|
| SKILL-01 | [raroque/vibe-security-skill](https://github.com/raroque/vibe-security-skill) | MIT; commit 850938f, 2026-03-15 | All files read. Row and field rules, server functions, limits users can reset, live plan checks, mobile storage. Its advice on `WITH CHECK` and column privileges was not taken; see CAT-62 and CAT-63 |
| SKILL-02 | [trailofbits/skills](https://github.com/trailofbits/skills) | CC BY-SA 4.0; commit c8b8821, 2026-12-10 | Thirteen of its 48 plugins read at least in part, those that fit web, SaaS, and AI apps. Method for SEC-42, AI-35, OPS-02, and SEC-38 |
| SKILL-03 | [lachydotmcg/slopsec](https://github.com/lachydotmcg/slopsec) | MIT; commit f369743, 2026-07-24 | All files read. The app's own database user in OPS-14; the rest was already covered |
| SKILL-04 | [benavlabs/vibe-check](https://github.com/benavlabs/vibe-check) | MIT; commit 3afad99, 2026-09-18 | Checklists read, scanner script not. Reading a CSP line by line, live headers, and 200 answers from single-page apps, for SEC-17 and SEC-33 |

OWASP-01/02 landing pages give edition and date but not the category list; the names in the [coverage map](coverage-map.md) come from the OWASP repositories on GitHub. Legal entries are a starting point, not legal advice: check the current text for each country. Cloud/provider docs are specific to those platforms. Ponytail benchmark claims are project-reported, not independent proof. Tool docs do not authorize target inspection.
