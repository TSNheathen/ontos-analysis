1: # OntOS application
2: 
3: > [!IMPORTANT] Read [Development](./DEVELOPMENT.md) before feature work. Use an isolated Locki sandbox and treat `app/` as the application root.
4: 
5: ## Read by trigger
6: 
7: Read this guide, then only the rows that govern the task.
8: 
9: | Concern                                               | Current authority                                                                                                   |
10: | ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
11: | MicroVertical seams, BFFs, and staff identity         | [MicroVertical Architecture](docs/architecture/MICROVERTICALS.md)                                                   |
12: | State-changing operations                             | [Action Execution](docs/architecture/ACTIONS.md)                                                                    |
13: | Typed failures and HTTP responses                     | [Effect Error and HTTP Contracts](docs/architecture/ERRORS.md)                                                      |
14: | PostgreSQL ownership and governed access              | [Database Architecture](docs/architecture/DATABASE.md) and [Governed Data Access](docs/architecture/DATA_ACCESS.md) |
15: | Drizzle cohort, migration layout, and re-proof steps  | [Drizzle v1 Upgrade](docs/architecture/DRIZZLE_V1_UPGRADE.md)                                                       |
16: | Asynchronous consumers                                | [Outbox Worker Architecture](docs/architecture/OUTBOX_WORKERS.md)                                                   |
17: | Pages, APIs, components, search, reports, and workers | [Module Entrypoints](docs/architecture/MODULE_ENTRYPOINTS.md)                                                       |
18: | Deployment contracts and module identity              | [Module Manifests](docs/architecture/MODULE_MANIFESTS.md)                                                           |
19: | Commerce surfaces                                     | [Commerce Application Boundaries](docs/architecture/COMMERCE_APPLICATIONS.md)                                       |
20: | Shared Party identity and operational boundaries      | [Party Registry](docs/architecture/PARTY_REGISTRY.md)                                                               |
21: | Entities versus value objects                         | [Value Objects](docs/architecture/VALUE_OBJECTS.md)                                                                 |
22: | Deployment and release work                           | [Deployment Playbook](docs/architecture/DEPLOYMENT.md)                                                              |
23: | Frontend work, including Figma                        | [Frontend Architecture](docs/frontend/FRONTEND.md)                                                                  |
24: | ARES provider lookup and Party application            | [ARES reference](docs/integrations/ares.md) and [Party Registry](docs/architecture/PARTY_REGISTRY.md)               |
25: 
26: Read a specification only when the task or GitHub issue names it. A specification with `status: done`, `status: complete`, or `status: superseded` is historical implementation evidence, not current guidance. Do not browse `specs/` for background.
27: 
28: ## Non-negotiable rules
29: 
30: - Use Effect for application behavior, I/O, resource management, concurrency, dependencies, BFF contracts and clients, schemas, and expected failures. Pure synchronous transformations and reusable presentation may stay plain TypeScript or React.
31: - Model expected failures as tagged Effect errors. Do not throw, reject a Promise, return an untyped error object, or collapse an expected failure into a string.
32: - Preserve strict independently deployable MicroVertical seams. Never import another deployment's private manifest, registration, table, handler, repository, route, migration, fixture, or test.
33: - Frontends call only the owning MicroVertical's generated Effect BFF client. Run an Effect at the framework edge without erasing its typed failure channel.
34: - All public writes and governed reads pass through Core-owned operation lifecycles. Tenant/system entrypoint scope and legal-entity scope are independent; invalid or indeterminate context fails closed before private code resolves.
35: - Prefer direct values and typed references over stringly typed metadata. Reuse existing concepts and files; add an abstraction only for a concrete reuse case.
36: - Business handlers receive owner-local transaction-scoped services, never a raw database executor.
37: - Start supported business artifacts with Codesmith. If a category has no approved generator or gateway, extend or approve that boundary before creating the artifact.
38: - Infrastructure and architecture files may be created directly when no generator applies.
39: - Keep third-party HTTP adapters private to their owner. Define provider schemas, typed failures, request construction, resilience, diagnostics, and business mapping; use the generated Effect `HttpClient` service as the test seam.
40: - Run pnpm commands from `app/` through `mise exec -- pnpm`.
41: 
42: ## Codesmith
43: 
44: `package.json#scripts` is the command source of truth. Inspect supported flags with `mise exec -- pnpm <script> -- --help` before planning or generating.
45: 
46: ```sh
47: mise exec -- pnpm run
48: mise exec -- pnpm <scaffold-script> -- --help
49: ```
50: 
51: Create a new full-stack MicroVertical with the workspace-pinned `@modern-js/create` binary:
52: 
53: ```sh
54: mise exec -- pnpm exec modern-js-create <vertical> --vertical
55: ```
56: 
57: Then generate its MicroVertical module contract before its business artifacts. Generated files and registration slots are the required starting point and may then be adapted. The same rule applies to delegated work. Do not replace the pinned binary with an unversioned `pnpm dlx` invocation.
58: 
59: ## Sources of truth
60: 
61: | Fact                                    | Source                                                                                         |
62: | --------------------------------------- | ---------------------------------------------------------------------------------------------- |
63: | Workspace packages and scripts          | `package.json`, `pnpm-workspace.yaml`                                                          |
64: | Node and pnpm versions                  | `.mise.toml`, `package.json#packageManager`                                                    |
65: | Framework release and package aliases   | `pnpm-workspace.yaml#catalogs.ultramodern` and the installed generator's `release-cohort.json` |
66: | Deployments, remotes, ports, and owners | `topology/` and generated ownership metadata                                                   |
67: | Agent skill sources and install target  | `.agents/skills-lock.json` and its bootstrap script                                            |
68: | CI and stage delivery                   | `../.github/workflows/ultramodern-workspace-gates.yml`                                         |
69: | Local database defaults                 | `.env.example`, Compose configuration, and database scripts                                    |
70: 
71: Do not cache current versions, vertical inventory, generated fields, or package-source strategy in prose. Where source files describe the same contract, they must agree; a mismatch is a generator or validation defect, not a choice for documentation to resolve. Use the mise-managed toolchain; do not reintroduce Corepack or alternate pnpm aliases. The repository typecheck script owns the TS-Go/TS7 invocation; do not replace it with an ad hoc compiler command.
72: 
73: ## Private-first routes and public output
74: 
75: Generated routes are private and non-indexable by default. Colocated `src/routes/**/route.meta.ts` files own route metadata; `ultramodern-create ultramodern routes-generate` derives `src/routes/ultramodern-route-metadata.ts` from them, and the build derives public output. A route emits discovery output only when metadata explicitly marks it `public && indexable`. JSON-LD is explicit, never inferred, and uses the generated helpers for supported schema types. Dynamic public routes may provide a Node-safe `route.sitemap.mjs`. Generated public files belong in `dist/public` and `.output/public`, not hand-authored source directories.
76: 
77: Use [Frontend Architecture](docs/frontend/FRONTEND.md) for user-facing behavior and [Module Entrypoints](docs/architecture/MODULE_ENTRYPOINTS.md) for governed page resolution, dynamic parameters, and lazy remote loading.
78: 
79: ## Local database
80: 
81: `.env.example`, Compose, Drizzle journals, and database scripts own local role and connection details. Never read `.env`. For an existing volume, set the required URLs outside source control, then run:
82: 
83: ```sh
84: mise exec -- pnpm db:bootstrap-runtime-role
85: mise exec -- pnpm db:migrate
86: mise exec -- pnpm db:verify
87: ```
88: 
89: Each owner keeps its own schema, migration journal, and verifier. See [Database Architecture](docs/architecture/DATABASE.md).
90: 
91: ## Public URLs and Cloudflare proof
92: 
93: | Variable                          | Role                                         |
94: | --------------------------------- | -------------------------------------------- |
95: | `MODERN_PUBLIC_SITE_URL`          | Canonical origin for public SEO output       |
96: | `MODERN_ASSET_PREFIX`             | Preferred JS, CSS, and static-asset prefix   |
97: | `ULTRAMODERN_ASSET_PREFIX`        | Compatibility asset prefix                   |
98: | `ULTRAMODERN_PUBLIC_URL_<APP_ID>` | Per-app deployment, proof, and remote origin |
99: 
100: Do not bake absolute localhost URLs into production asset configuration. Shell assets resolve `MODERN_ASSET_PREFIX`, then `ULTRAMODERN_ASSET_PREFIX`, then origin-relative `/`. Module Federation remotes use the same prefix precedence, then their configured per-app origin. `MODERN_PUBLIC_SITE_URL` is SEO-only and never an asset-prefix fallback. When it is unset, local and preview output remains non-public. App-specific public URL keys are generated from topology; hyphens become underscores and letters become uppercase.
101: 
102: ```sh
103: mise exec -- pnpm cloudflare:build
104: mise exec -- pnpm cloudflare:deploy
105: ULTRAMODERN_PUBLIC_URL_SHELL_SUPER_APP=https://shell-super-app.example.workers.dev \
106:   mise exec -- pnpm cloudflare:proof --require-public-urls
107: ```
108: 
109: The live proof checks route discovery consistency, preview noindex behavior, unknown-route status, asset headers, byte budgets, and public sourcemap exposure. Local checks do not prove live Worker access. See [Deployment](docs/architecture/DEPLOYMENT.md) for release and rollback gates.
110: 
111: ## Strict Effect API
112: 
113: Generated HTTP APIs use one direct topology:
114: 
115: - contract: `shared/api.ts`;
116: - runtime entry: `api/index.ts`;
117: - browser clients: `src/api/*-client.ts`;
118: - Modern configuration: Effect runtime with `strictEffectApproach: true`.
119: 
120: Codesmith-generated module API, search-provider, and report clients construct their typed clients through `makeEffectBffClient` from `@app/shared-contracts/client-runtime`. The generated owner wrapper still imports its owner-local API contract, acquires a fresh audience-scoped assertion from its owner-local operation gateway for every attempt, and supplies the bearer authorization and correlation headers explicitly. If validation reports a governed client-runtime failure, restore that shared factory import and rerun the governing scaffold instead of recreating low-level framework client or HTTP request transforms.
121: 
122: Generated report descriptor `label` and `dimensions` are owner-adaptable presentation and report shape metadata. Search/report `accessFiltering` may also be adapted; `tenant_scope` requires an explicit `tenantPermission`. Reruns preserve these adaptations but keep the generated descriptor identity, owning module, and resource types fixed.
123: 
124: Client `baseUrl` overrides are trusted application/test transport configuration, never request, form, query-string, or tenant-controlled input. Callers supplying an override are responsible for selecting the owning BFF destination; payload data must not choose where an assertion is sent.
125: 
126: Do not add legacy nested API paths, Hono server imports, raw handlers, manual body parsing, manual `Response` construction, or generic JSON schemas in API modules. `api:check`, type checking, and linting enforce the boundary. Staff authentication and service identity remain Shell/Core capabilities; use [MicroVertical Architecture](docs/architecture/MICROVERTICALS.md) rather than duplicating those contracts here.
127: 
128: Prepare an existing MicroVertical once before its BFF accepts Shell-user Action calls:
129: 
130: ```sh
131: mise exec -- pnpm scaffold:microvertical-action-boundary -- --vertical <vertical>
132: ```
133: 
134: For an older generated workspace, inspect and run the repository-owned migration wrapper, then validate the API and workspace contracts:
135: 
136: ```sh
137: mise exec -- pnpm migrate:strict-effect -- --help
138: mise exec -- pnpm migrate:strict-effect -- <supported-arguments>
139: mise exec -- pnpm api:check
140: mise exec -- pnpm contract:check
141: ```
142: 
143: Do not copy a generator release into prose or add compatibility shims around source that still needs migration.
144: 
145: ## Protected-entrypoint authorization rollout
146: 
147: Codesmith-generated entrypoint descriptors carry explicit authorization classification for Actions, reads, pages, public components, APIs, search providers, reports, and Workers. Repository checks reject missing or invalid classification. Each protected surface retains its owning runtime gate; do not infer one universal runtime policy from shared metadata or add an unconfigured allow path. The focused contracts live in [Actions](docs/architecture/ACTIONS.md), [Module Entrypoints](docs/architecture/MODULE_ENTRYPOINTS.md), and [Deployment](docs/architecture/DEPLOYMENT.md).
148: 
149: Use the source-owned operator evidence commands:
150: 
151: ```sh
152: mise exec -- pnpm authorization:inventory:check
153: mise exec -- pnpm authorization:impact:report -- .codex/reports/authorization/would-deny.json
154: mise exec -- pnpm authorization:readiness:check -- stage
155: mise exec -- pnpm deployment-impact:plan -- --authorization-environment stage --outbox-worker-mode host
156: mise exec -- pnpm test:scripts
157: ```
158: 
159: Readiness accepts a fixed environment name and loads source-controlled contexts from `topology/authorization-contexts/` plus fixed report paths. Those files are reproducible rollout evidence, not runtime policy. Production remains blocked until its source-controlled context, required evidence, and governance approval exist; do not weaken that gate in documentation.
160: 
161: ## Validation
162: 
163: For quality reports and their explicit blocking/advisory policy, see [Quality audits](docs/quality-audit.md). Run `mise exec -- pnpm quality:check` from this directory to produce a fresh full report and enforce the gate. `quality:audit` alone produces reports without rejecting Knip findings; `quality:audit:gate` applies the blocking checks to that report. Knip findings and report-integrity failures block; duplication, complexity, and semantic similarity findings are advisory. Upstream Effect TSGo, Ultracite, and custom Oxlint enforcement are unchanged.
164: 
165: Use the explicit local feedback scopes instead of repeatedly running the aggregate gate while editing:
166: 
167: ```sh
168: mise exec -- pnpm check:local --scope quality
169: mise exec -- pnpm check:local --scope scripts
170: mise exec -- pnpm check:local --scope lint-rules
171: mise exec -- pnpm check:local --scope unit
172: mise exec -- pnpm check:local --dry-run
173: ```
174: 
175: Scopes run existing package scripts; they do not infer impacted packages or replace the full gate.
176: No scope means `full`, which runs `pnpm check`; an unknown scope fails rather than silently skipping
177: validation. Use existing package-filtered tests for more focused application feedback. CI coverage
178: is unchanged. `--dry-run` prints the selected commands without running them and is not validation.
179: 
180: Installation bootstraps agent skills but does not format source. Format deliberately with
181: `mise exec -- pnpm exec oxfmt <edited-files>` or `mise exec -- pnpm format`; CI and the full gate
182: use `format:check`. Do not disable lifecycle scripts globally as a substitute for this separation.
183: 
184: Run focused tests first. Before completion, run the required task commands and the repository gate:
185: 
186: ```sh
187: mise install
188: mise exec -- pnpm install
189: mise exec -- pnpm check
190: ```
191: 
192: Run `mise exec -- pnpm build` when build output, routes, public surfaces, Module Federation, deployment artifacts, or runtime bundling changed.
193: 
194: ## Troubleshooting
195: 
196: | Symptom                      | First source or check                                                           |
197: | ---------------------------- | ------------------------------------------------------------------------------- |
198: | Toolchain mismatch           | `.mise.toml`, `package.json#packageManager`, then `mise install`                |
199: | Package cohort mismatch      | `pnpm-workspace.yaml`, installed generator cohort, then a frozen install        |
200: | Old API path                 | `mise exec -- pnpm api:check`                                                   |
201: | Type, lint, or contract fail | Run the matching primitive script from `package.json` before the aggregate gate |
202: | Missing public URL           | The app key in `topology/reference-topology.json`                               |
203: | Asset or CSS 404             | Rebuild and inspect emitted asset paths; do not hardcode URLs                   |
204: | Federation failure           | Build host and remote, then verify each configured `mf-manifest.json`           |
205: | Deployment or rollback issue | [Deployment Playbook](docs/architecture/DEPLOYMENT.md)                          |
