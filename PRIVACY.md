# Privacy Policy: Product Marketing Skills

Last updated: 21 December 2026

Product Marketing Skills is a set of Claude and AI-agent plugins made of skill instructions and
slash commands, published by Stefanos Karakasis ("the author"). This policy covers every plugin in
this repository except `pmm-positioning`, which has a more detailed policy in
[pmm-positioning/PRIVACY.md](https://github.com/stefanoskarakasis/Product-Marketing-Skills/blob/main/pmm-positioning/PRIVACY.md).

## What the author collects

Nothing. The plugins run inside your own Claude or other AI-agent session. They have no servers, no
analytics, no telemetry and no accounts, and the author never receives your prompts, files, company
information or outputs.

## What the plugins read and write

- Files and text you give your agent during a session, such as research notes, call transcripts,
  decks and any brain files you choose to point it at. They are processed by your agent under the
  terms and privacy policy of your plan.
- Output the skills create (for example a battlecard, a brief or a messaging playbook) is saved only
  where you or your session save it. The brain lives in your own project, at `/foundation/brain.md`.
  It can hold customer details, so do not commit it to a public repository.
- Many skills end a session by adding one line to `/context/skill-sessions.md` in your own project,
  noting what the session taught. Some do this without asking. The file stays with your files. You
  can read, edit or delete it.

## Third-party connectors

Each plugin that ships an `.mcp.json` lists optional connector servers run by other companies, such
as Gmail, Slack, Google Calendar, HubSpot, Notion, Google Drive and Gong. The full list is in
`connectors.json`. Each connector is off until you connect it and sign in yourself. When you connect
one, data moves between your agent and that vendor under the vendor's own terms and privacy policy.
The author does not receive that data and does not operate those servers.

Some of these servers can act in your accounts, not only read from them. Depending on the service,
that includes sending email, posting messages, changing or deleting calendar events, creating or
updating CRM records, publishing pages, and deleting or sharing files. The skills are written to
ask before any such action, but that is an instruction, not a lock. Only the vendor's permissions and
your connector settings limit what a server can do. Only the competitive-intelligence plugin adds a
guard, in Claude Code, that asks before a connector sends or posts a message.

## Your choices

You can decline or disconnect any connector at any time, uninstall a plugin, and delete anything the
skills saved on your side.

## Changes and contact

If this policy changes, the new version is published in this file with an updated date.
Questions: open an issue at https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues
or write to the author through https://stefanoskarakasis.substack.com.
