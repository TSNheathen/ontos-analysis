BASELINE 70519ca01b2e725d796a784f6c18ddc1b93ea7ca
PATH app/README.md

00001 # OntOS application
00002 
00003 > [!IMPORTANT] Read [Development](./DEVELOPMENT.md) before feature work. Use an isolated Locki sandbox and treat `app/` as the application root.
00004 
00005 ## Read by trigger
00006 
00007 Read this guide, then only the rows that govern the task.
00008 
00009 | Concern                                               | Current authority                                                                                                   |
00010 | ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
00011 | MicroVertical seams, BFFs, and staff identity         | [MicroVertical Architecture](docs/architecture/MICROVERTICALS.md)                                                   |
00012 | State-changing operations                             | [Action Execution](docs/architecture/ACTIONS.md)                                                                    |
00013 | Typed failures and HTTP responses                     | [Effect Error and HTTP Contracts](docs/architecture/ERRORS.md)                                                      |
00014 | PostgreSQL ownership and governed access              | [Database Architecture](docs/architecture/DATABASE.md) and [Governed Data Access](docs/architecture/DATA_ACCESS.md) |
00015 | Drizzle cohort, migration layout, and re-proof steps  | [Drizzle v1 Upgrade](docs/architecture/DRIZZLE_V1_UPGRADE.md)                                                       |
00016 | Asynchronous consumers                                | [Outbox Worker Architecture](docs/architecture/OUTBOX_WORKERS.md)                                                   |
00017 | Pages, APIs, components, search, reports, and workers | [Module Entrypoints](docs/architecture/MODULE_ENTRYPOINTS.md)                                                       |
00018 | Deployment contracts and module identity              | [Module Manifests](docs/architecture/MODULE_MANIFESTS.md)                                                           |
00019 | Commerce surfaces                                     | [Commerce Application Boundaries](docs/architecture/COMMERCE_APPLICATIONS.md)                                       |
00020 | Shared Party identity and operational boundaries      | [Party Registry](docs/architecture/PARTY_REGISTRY.md)                                                               |
00021 | Entities versus value objects                         | [Value Objects](docs/architecture/VALUE_OBJECTS.md)                                                                 |
00022 | Deployment and release work                           | [Deployment Playbook](docs/architecture/DEPLOYMENT.md)                                                              |
00023 | Frontend work, including Figma                        | [Frontend Architecture](docs/frontend/FRONTEND.md)                                                                  |
00024 | ARES provider lookup and Party application            | [ARES reference](docs/integrations/ares.md) and [Party Registry](docs/architecture/PARTY_REGISTRY.md)               |
00025 
00026 Read a specification only when the task or GitHub issue names it. A specification with `status: done`, `status: complete`, or `status: superseded` is historical implementation evidence, not current guidance. Do not browse `specs/` for background.
00027 
00028 ## Non-negotiable rules
00029 
00030 - Use Effect for application behavior, I/O, resource management, concurrency, dependencies, BFF contracts and clients, schemas, and expected failures. Pure synchronous transformations and reusable presentation may stay plain TypeScript or React.
00031 - Model expected failures as tagged Effect errors. Do not throw, reject a Promise, return an untyped error object, or collapse an expected failure into a string.
00032 - Preserve strict independently deployable MicroVertical seams. Never import another deployment's private manifest, registration, table, handler, repository, route, migration, fixture, or test.
00033 - Frontends call only the owning MicroVertical's generated Effect BFF client. Run an Effect at the framework edge without erasing its typed failure channel.
00034 - All public writes and governed reads pass through Core-owned operation lifecycles. Tenant/system entrypoint scope and legal-entity scope are independent; invalid or indeterminate context fails closed before private code resolves.
00035 - Prefer direct values and typed references over stringly typed metadata. Reuse existing concepts and files; add an abstraction only for a concrete reuse case.
00036 - Business handlers receive owner-local transaction-scoped services, never a raw database executor.
00037 - Start supported business artifacts with Codesmith. If a category has no approved generator or gateway, extend or approve that boundary before creating the artifact.
00038 - Infrastructure and architecture files may be created directly when no generator applies.
00039 - Keep third-party HTTP adapters private to their owner. Define provider schemas, typed failures, request construction, resilience, diagnostics, and business mapping; use the generated Effect `HttpClient` service as the test seam.
00040 - Run pnpm commands from `app/` through `mise exec -- pnpm`.
00041 
00042 ## Codesmith
00043 
00044 `package.json#scripts` is the command source of truth. Inspect supported flags with `mise exec -- pnpm <script> -- --help` before planning or generating.
00045 
00046 ```sh
00047 mise exec -- pnpm run
00048 mise exec -- pnpm <scaffold-script> -- --help
00049 ```
00050 
00051 Create a new full-stack MicroVertical with the workspace-pinned `@modern-js/create` binary:
00052 
00053 ```sh
00054 mise exec -- pnpm exec modern-js-create <vertical> --vertical
00055 ```
00056 
00057 Then generate its MicroVertical module contract before its business artifacts. Generated files and registration slots are the required starting point and may then be adapted. The same rule applies to delegated work. Do not replace the pinned binary with an unversioned `pnpm dlx` invocation.
00058 
00059 ## Sources of truth
00060 
00061 | Fact                                    | Source                                                                                         |
00062 | --------------------------------------- | ---------------------------------------------------------------------------------------------- |
00063 | Workspace packages and scripts          | `package.json`, `pnpm-workspace.yaml`                                                          |
00064 | Node and pnpm versions                  | `.mise.toml`, `package.json#packageManager`                                                    |
00065 | Framework release and package aliases   | `pnpm-workspace.yaml#catalogs.ultramodern` and the installed generator's `release-cohort.json` |
00066 | Deployments, remotes, ports, and owners | `topology/` and generated ownership metadata                                                   |
00067 | Agent skill sources and install target  | `.agents/skills-lock.json` and its bootstrap script                                            |
00068 | CI and stage delivery                   | `../.github/workflows/ultramodern-workspace-gates.yml`                                         |
00069 | Local database defaults                 | `.env.example`, Compose configuration, and database scripts                                    |
00070 
00071 Do not cache current versions, vertical inventory, generated fields, or package-source strategy in prose. Where source files describe the same contract, they must agree; a mismatch is a generator or validation defect, not a choice for documentation to resolve. Use the mise-managed toolchain; do not reintroduce Corepack or alternate pnpm aliases. The repository typecheck script owns the TS-Go/TS7 invocation; do not replace it with an ad hoc compiler command.
00072 
00073 ## Private-first routes and public output
00074 
00075 Generated routes are private and non-indexable by default. Colocated `src/routes/**/route.meta.ts` files own route metadata; `ultramodern-create ultramodern routes-generate` derives `src/routes/ultramodern-route-metadata.ts` from them, and the build derives public output. A route emits discovery output only when metadata explicitly marks it `public && indexable`. JSON-LD is explicit, never inferred, and uses the generated helpers for supported schema types. Dynamic public routes may provide a Node-safe `route.sitemap.mjs`. Generated public files belong in `dist/public` and `.output/public`, not hand-authored source directories.
00076 
00077 Use [Frontend Architecture](docs/frontend/FRONTEND.md) for user-facing behavior and [Module Entrypoints](docs/architecture/MODULE_ENTRYPOINTS.md) for governed page resolution, dynamic parameters, and lazy remote loading.
00078 
00079 ## Local database
00080 
00081 `.env.example`, Compose, Drizzle journals, and database scripts own local role and connection details. Never read `.env`. For an existing volume, set the required URLs outside source control, then run:
00082 
00083 ```sh
00084 mise exec -- pnpm db:bootstrap-runtime-role
00085 mise exec -- pnpm db:migrate
00086 mise exec -- pnpm db:verify
00087 ```
00088 
00089 Each owner keeps its own schema, migration journal, and verifier. See [Database Architecture](docs/architecture/DATABASE.md).
00090 
00091 ## Public URLs and Cloudflare proof
00092 
00093 | Variable                          | Role                                         |
00094 | --------------------------------- | -------------------------------------------- |
00095 | `MODERN_PUBLIC_SITE_URL`          | Canonical origin for public SEO output       |
00096 | `MODERN_ASSET_PREFIX`             | Preferred JS, CSS, and static-asset prefix   |
00097 | `ULTRAMODERN_ASSET_PREFIX`        | Compatibility asset prefix                   |
00098 | `ULTRAMODERN_PUBLIC_URL_<APP_ID>` | Per-app deployment, proof, and remote origin |
00099 
00100 Do not bake absolute localhost URLs into production asset configuration. Shell assets resolve `MODERN_ASSET_PREFIX`, then `ULTRAMODERN_ASSET_PREFIX`, then origin-relative `/`. Module Federation remotes use the same prefix precedence, then their configured per-app origin. `MODERN_PUBLIC_SITE_URL` is SEO-only and never an asset-prefix fallback. When it is unset, local and preview output remains non-public. App-specific public URL keys are generated from topology; hyphens become underscores and letters become uppercase.
00101 
00102 ```sh
00103 mise exec -- pnpm cloudflare:build
00104 mise exec -- pnpm cloudflare:deploy
00105 ULTRAMODERN_PUBLIC_URL_SHELL_SUPER_APP=https://shell-super-app.example.workers.dev \
00106   mise exec -- pnpm cloudflare:proof --require-public-urls
00107 ```
00108 
00109 The live proof checks route discovery consistency, preview noindex behavior, unknown-route status, asset headers, byte budgets, and public sourcemap exposure. Local checks do not prove live Worker access. See [Deployment](docs/architecture/DEPLOYMENT.md) for release and rollback gates.
00110 
00111 ## Strict Effect API
00112 
00113 Generated HTTP APIs use one direct topology:
00114 
00115 - contract: `shared/api.ts`;
00116 - runtime entry: `api/index.ts`;
00117 - browser clients: `src/api/*-client.ts`;
00118 - Modern configuration: Effect runtime with `strictEffectApproach: true`.
00119 
00120 Codesmith-generated module API, search-provider, and report clients construct their typed clients through `makeEffectBffClient` from `@app/shared-contracts/client-runtime`. The generated owner wrapper still imports its owner-local API contract, acquires a fresh audience-scoped assertion from its owner-local operation gateway for every attempt, and supplies the bearer authorization and correlation headers explicitly. If validation reports a governed client-runtime failure, restore that shared factory import and rerun the governing scaffold instead of recreating low-level framework client or HTTP request transforms.
00121 
00122 Generated report descriptor `label` and `dimensions` are owner-adaptable presentation and report shape metadata. Search/report `accessFiltering` may also be adapted; `tenant_scope` requires an explicit `tenantPermission`. Reruns preserve these adaptations but keep the generated descriptor identity, owning module, and resource types fixed.
00123 
00124 Client `baseUrl` overrides are trusted application/test transport configuration, never request, form, query-string, or tenant-controlled input. Callers supplying an override are responsible for selecting the owning BFF destination; payload data must not choose where an assertion is sent.
00125 
00126 Do not add legacy nested API paths, Hono server imports, raw handlers, manual body parsing, manual `Response` construction, or generic JSON schemas in API modules. `api:check`, type checking, and linting enforce the boundary. Staff authentication and service identity remain Shell/Core capabilities; use [MicroVertical Architecture](docs/architecture/MICROVERTICALS.md) rather than duplicating those contracts here.
00127 
00128 Prepare an existing MicroVertical once before its BFF accepts Shell-user Action calls:
00129 
00130 ```sh
00131 mise exec -- pnpm scaffold:microvertical-action-boundary -- --vertical <vertical>
00132 ```
00133 
00134 For an older generated workspace, inspect and run the repository-owned migration wrapper, then validate the API and workspace contracts:
00135 
00136 ```sh
00137 mise exec -- pnpm migrate:strict-effect -- --help
00138 mise exec -- pnpm migrate:strict-effect -- <supported-arguments>
00139 mise exec -- pnpm api:check
00140 mise exec -- pnpm contract:check
00141 ```
00142 
00143 Do not copy a generator release into prose or add compatibility shims around source that still needs migration.
00144 
00145 ## Protected-entrypoint authorization rollout
00146 
00147 Codesmith-generated entrypoint descriptors carry explicit authorization classification for Actions, reads, pages, public components, APIs, search providers, reports, and Workers. Repository checks reject missing or invalid classification. Each protected surface retains its owning runtime gate; do not infer one universal runtime policy from shared metadata or add an unconfigured allow path. The focused contracts live in [Actions](docs/architecture/ACTIONS.md), [Module Entrypoints](docs/architecture/MODULE_ENTRYPOINTS.md), and [Deployment](docs/architecture/DEPLOYMENT.md).
00148 
00149 Use the source-owned operator evidence commands:
00150 
00151 ```sh
00152 mise exec -- pnpm authorization:inventory:check
00153 mise exec -- pnpm authorization:impact:report -- .codex/reports/authorization/would-deny.json
00154 mise exec -- pnpm authorization:readiness:check -- stage
00155 mise exec -- pnpm deployment-impact:plan -- --authorization-environment stage --outbox-worker-mode host
00156 mise exec -- pnpm test:scripts
00157 ```
00158 
00159 Readiness accepts a fixed environment name and loads source-controlled contexts from `topology/authorization-contexts/` plus fixed report paths. Those files are reproducible rollout evidence, not runtime policy. Production remains blocked until its source-controlled context, required evidence, and governance approval exist; do not weaken that gate in documentation.
00160 
00161 ## Validation
00162 
00163 For quality reports and their explicit blocking/advisory policy, see [Quality audits](docs/quality-audit.md). Run `mise exec -- pnpm quality:check` from this directory to produce a fresh full report and enforce the gate. `quality:audit` alone produces reports without rejecting Knip findings; `quality:audit:gate` applies the blocking checks to that report. Knip findings and report-integrity failures block; duplication, complexity, and semantic similarity findings are advisory. Upstream Effect TSGo, Ultracite, and custom Oxlint enforcement are unchanged.
00164 
00165 Use the explicit local feedback scopes instead of repeatedly running the aggregate gate while editing:
00166 
00167 ```sh
00168 mise exec -- pnpm check:local --scope quality
00169 mise exec -- pnpm check:local --scope scripts
00170 mise exec -- pnpm check:local --scope lint-rules
00171 mise exec -- pnpm check:local --scope unit
00172 mise exec -- pnpm check:local --dry-run
00173 ```
00174 
00175 Scopes run existing package scripts; they do not infer impacted packages or replace the full gate.
00176 No scope means `full`, which runs `pnpm check`; an unknown scope fails rather than silently skipping
00177 validation. Use existing package-filtered tests for more focused application feedback. CI coverage
00178 is unchanged. `--dry-run` prints the selected commands without running them and is not validation.
00179 
00180 Installation bootstraps agent skills but does not format source. Format deliberately with
00181 `mise exec -- pnpm exec oxfmt <edited-files>` or `mise exec -- pnpm format`; CI and the full gate
00182 use `format:check`. Do not disable lifecycle scripts globally as a substitute for this separation.
00183 
00184 Run focused tests first. Before completion, run the required task commands and the repository gate:
00185 
00186 ```sh
00187 mise install
00188 mise exec -- pnpm install
00189 mise exec -- pnpm check
00190 ```
00191 
00192 Run `mise exec -- pnpm build` when build output, routes, public surfaces, Module Federation, deployment artifacts, or runtime bundling changed.
00193 
00194 ## Troubleshooting
00195 
00196 | Symptom                      | First source or check                                                           |
00197 | ---------------------------- | ------------------------------------------------------------------------------- |
00198 | Toolchain mismatch           | `.mise.toml`, `package.json#packageManager`, then `mise install`                |
00199 | Package cohort mismatch      | `pnpm-workspace.yaml`, installed generator cohort, then a frozen install        |
00200 | Old API path                 | `mise exec -- pnpm api:check`                                                   |
00201 | Type, lint, or contract fail | Run the matching primitive script from `package.json` before the aggregate gate |
00202 | Missing public URL           | The app key in `topology/reference-topology.json`                               |
00203 | Asset or CSS 404             | Rebuild and inspect emitted asset paths; do not hardcode URLs                   |
00204 | Federation failure           | Build host and remote, then verify each configured `mf-manifest.json`           |
00205 | Deployment or rollback issue | [Deployment Playbook](docs/architecture/DEPLOYMENT.md)                          |
