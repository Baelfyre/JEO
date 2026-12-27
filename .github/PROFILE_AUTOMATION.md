# Profile PIO Automation

The GitHub profile uses one deliberately small public-presentation contract per project:

```text
profile-pio.json
```

The profile updater reads only that file from each allowlisted repository. It does not infer public status from private trackers, repository README files, release indexes, branches, validation records, implementation prompts, or internal phase data.

## PIO contract

Every project PIO must contain exactly:

```json
{
  "schema_version": "1.0",
  "project": "Project Name",
  "featured": true,
  "summary": "Public-safe project summary.",
  "status": "Current public-safe state.",
  "next": "Current public-safe next direction.",
  "url": null
}
```

`url` may be `null` for a private project or an HTTPS public link.

The PIO is presentation authority only. Canonical project contracts, implementation state, governance, validation evidence, and continuity records remain authoritative inside their own repositories.

## Current project sources

The profile currently reads `profile-pio.json` from:

- `Baelfyre/Sinag`
- `Baelfyre/Orderly`
- `Baelfyre/CritiQual`
- `Baelfyre/SchemaForge`
- `Baelfyre/Kaos`
- `Baelfyre/TITO_PAR`
- `Baelfyre/Kaos-Compliance-Registry`
- `Baelfyre/HiveMind_1.0`

Sinag, Kaos, and Kaos Compliance Registry are public. The other PIO repositories are private. The UI/UX registry is a reviewed public catalog entry without a PIO.

## Profile presentation

Project entries have a category for the Markdown lists. A profile-local
`presentation` may set a public display name, link, short summary, status, or next direction.
Keep these fields brief and verify them against public evidence before updating
them. They do not change the source PIO or project authority. Review them when
a project is renamed or a release changes.

`accepted_source_names` allows an explicitly listed source identity during a
rename. Unlisted identities are rejected. The source repository and PIO remain
the authority for all fields without a presentation value.

`curated_projects` contains explicitly reviewed public entries for reference
catalogs without a PIO. Its source links must point to public evidence. These
entries are maintained manually and are never fetched by the updater.

## Generated README blocks

The updater owns two README regions:

```text
<!-- FEATURED_PROJECTS:START -->
<!-- FEATURED_PROJECTS:END -->
```

and:

```text
<!-- PROJECT_STATUS:START -->
<!-- PROJECT_STATUS:END -->
```

The two blocks serve different editorial roles and use the same categorized presentation:

- Featured Projects renders a short description and optional link for each project.
- Current Project Status groups status and next direction by category in a collapsible Markdown section.

Featured Projects must appear before the Tech Stack section so the profile demonstrates systems work before listing tools.

## Profile-local disclosure ceiling

A profile project entry may also define a `disclosure_override` for `summary`, `status`, or `next`. This is a profile-specific maximum-disclosure rule, not a replacement project authority.

The updater applies the override to both stored fallback data and freshly fetched PIO data before either is persisted into the public profile repository or rendered into the README. This allows the profile owner to publish less than the project PIO without mutating a governed project repository or bypassing a project-side change hold.

A disclosure override:

- may only replace `summary`, `status`, or `next`;
- must contain non-empty text;
- must already be reflected in the checked-in public fallback;
- may reduce disclosure but must not be used to add richer private detail;
- does not change canonical project state, implementation authority, or project governance.

Private Academic Research remains in its dedicated manual section rather than the generated implementation-project table. Only high-level identity and explicitly public-safe progress identifiers should be shown there while academic work remains in progress. Unpublished research questions, detailed methodology, datasets, evaluation design, candidate capstone directions, and internal development evidence are intentionally excluded.

## Private repository access

The Actions secret is:

```text
PORTFOLIO_READ_TOKEN
```

For the PIO architecture, that token should have read-only Contents access only to the private repositories whose PIOs the profile must read.

GitHub fine-grained repository permissions are repository-scoped rather than file-scoped, so the credential cannot technically be limited to one file. The updater itself is stricter: it only requests the allowlisted `profile-pio.json` path.

Do not grant write access and do not grant access to unrelated repositories.

Authentication behavior is fail-safe but not silent:

- If the token is not configured, private sources use the last validated public-safe fallback stored in `profile-status.json`.
- If a token is configured and GitHub returns HTTP 401, 403, or 404 for an allowlisted private PIO source, the workflow fails. GitHub may use 404 to hide a private repository that the token cannot access.
- Other temporary source failures keep the validated fallback and emit a warning.

## Refresh behavior

`.github/workflows/update-profile.yml` runs:

- manually through `workflow_dispatch`;
- every six hours;
- on `repository_dispatch` with event type `project-status-changed`;
- when profile automation files change.

A project may optionally request an immediate refresh with:

```json
{
  "event_type": "project-status-changed"
}
```

The dispatch event carries no profile content and grants no authority. It only triggers a fresh read of the allowlisted PIO sources.

## Maintenance rule

A project's `profile-pio.json` must be reconciled whenever a canonical change materially affects:

- public project summary;
- current public status;
- next public direction;
- Featured Project visibility;
- public project URL.

Ordinary implementation changes that do not alter those public fields do not require meaningless PIO churn.

## Public-safety boundary

The profile generator must not publish or consume as presentation authority:

- raw private tracker records;
- security findings or vulnerability details;
- validation logs or evidence digests;
- private branch names or commit/tree SHAs;
- local filesystem paths;
- implementation prompts;
- provider configuration;
- secrets, tokens, or credentials;
- arbitrary private repository metadata;
- unpublished capstone or research questions, detailed methodology, datasets, evaluation design, candidate directions, or internal development evidence.

Adding a project requires an explicit `profile-status.json` allowlist entry and a valid project-side `profile-pio.json`.
