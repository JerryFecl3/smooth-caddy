# smooth-caddy

## Project Layout

- `smooth_caddy.py`: main local entry script.
- `app/`: application package.
- `tests/`: unittest test suite.
- `~/.smooth-caddy/`: default runtime data directory (outside the repository).
- `.venv/`: local Python virtual environment; ignored by git.

## Environment

Use the repository-local virtual environment:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip install -e .
```

The editable install provides the `smooth-caddy` console command, but the root entry
script is still the preferred local entry point.

## Run

```bash
.venv/bin/python smooth_caddy.py
```

The default data directory is `~/.smooth-caddy/` on Linux and Windows, which stores
the database directly at `~/.smooth-caddy/smooth-caddy.db`. Exports default to
`~/smooth-caddy-export/`, including when `--data-dir` is specified.
The archive JSON dialog allows a custom export path.

## Test

```bash
.venv/bin/python -m compileall -q smooth_caddy.py app tests
.venv/bin/python -m unittest discover -s tests
```

## Notes For Codex

- Keep `smooth_caddy.py` in the repository root as the human-facing main program.
- Keep application modules under `app/`; do not reintroduce `src/`.
- Do not add an extra data directory level such as `~/.smooth-caddy/data/`.
- Use `app/` imports inside tests and implementation.
- Prefer small, focused edits and keep CLI behavior covered by `tests/test_app.py`.
- Treat `README.md` as the default Chinese documentation entry point; keep `README.en.md`
  aligned as its English introduction, with reciprocal language links and matching screenshots.
- Keep only current documentation in `docs/`: `usage.md` owns user procedures and upgrade guidance;
  `development.md` owns source setup, testing, versioning and release procedures;
  `product.md` owns product behavior; `ca-lite-interface.md` owns the
  current Python certificate-module contract and `supertaskrunner.md` owns the task-system
  architecture constraints.
- Do not add draft, archive, completed-plan, or duplicated command-inventory
  documents. Git history preserves superseded material; the current TUI and supported entry parser define available operations.
- Update the owning document in the same change when its contract or architecture
  boundary changes.

## Versioning and compatibility

- Follow `docs/development.md`'s version/release contract: tags `vX.Y.Z`, artifacts `X.Y.Z.<short-commit>`; initial tag `v0.1.0`.
- Main-branch releases automatically increase Z. Increase Y only at the user's explicit request, never merely because data formats change. An explicit version uses a single `Release-Version: X.Y.Z` line in the submitted commit message.
- Main-branch commits trigger tests, native builds and formal GitHub Releases for Linux x64 and Windows x64. Freeze the triggering commit and selected version; publish the remote tag only after both builds and attestations succeed.
- Prefer local Git commits and SSH pushes for authorized remote changes. T3 source control tools and the GitHub plugin are also allowed. Push only when requested. Pushing to main triggers a formal release.
- Data migrations and compatibility layers are permitted. Support starts from the first formal release; back up before migrations and reject writes to newer formats.
- Current database format is 11 (backed-up migration from 2–10). Settings archive / JSON format is 5 (reads 1–5). Legacy batch metadata 1–5 is decoded read-only for one-time settings extraction. New runtime materials are ephemeral, not persistent batches. Persist stable identifiers, never translated labels.
- Public repository, MIT project license; preserve third-party license obligations. Keep private data, backups, caches and generated exports out of Git.
- Verify requested changes. Build only when requested. Release and preview builds require a clean working tree. Use `tools/build_release.py --preview` for untagged previews. Do not create release tags or push unless requested.

## Architecture and interaction

- SSH paths are independent of business upstreams: `ssh_hops` stores one IP per hop in a singleton list; host trust is scoped to the route prefix.

- Nodes have a free HTTPS `upstream_url`, no parent references or mode enum. Relay TLS validates the dedicated relay CA and fixed `relay.smooth-caddy.internal` name; relay mTLS has no per-node leaf allowlist. Keep user mTLS authorization separate.

- Region bind addresses use `ips` lists with one shared port set. Generate explicit tcp4/tcp6 listeners; wildcard overlap checks stay within each address family and node.

- Regions hold TLS source and mTLS defaults only. Site-region Service overrides use null for inheritance. Node regions independently own HTTP/HTTPS/relay ports; HTTP is redirect-only.

- Prefer visible radio candidates for small exclusive choices and checkboxes for booleans; avoid dropdowns when practical.

- Origin HTTPS verification belongs to each Site, defaults off, and is edited alongside its source URL. Migrate the former global value to existing sites without changing behavior.

- Site homepage redirects and allowed directory paths apply only at public HTTPS entry points; relays preserve paths. Source URLs still exclude paths and queries.

- Node-region relay listeners default off (`relay_enabled`); enable explicitly with a port initially set to 8443. Preserve enabled listeners when migrating old data.
