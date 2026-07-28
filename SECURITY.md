# Security Policy

## Supported versions

Security fixes are applied to the latest revision on the default branch.

## Reporting a vulnerability

Please use the repository host's private security-advisory feature. Do not open
a public issue for a report that includes a Canvas API token, local file path,
working database, private image, or proof that could expose another user.

Include:

- the affected skill and revision;
- a minimal reproduction using a disposable document;
- impact and required local permissions;
- redacted logs or screenshots;
- a suggested mitigation, if known.

Do not include the contents of `server.json`. The local helper reads its bearer
token only to authenticate to the loopback Canvas API; reports should redact
that token completely.

## Scope

Issues involving unexpected file access, token exposure, cross-document edits,
unsafe deletion, script-workspace injection, or a bypass of the local-only API
boundary are in scope. General tldraw product vulnerabilities should be reported
to the tldraw maintainers through their official security channel.
