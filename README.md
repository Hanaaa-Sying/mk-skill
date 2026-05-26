# mkskill

> A Claude Code skill that turns repetitive workflows into reusable skills — automatically.

When you catch yourself doing the same thing over and over in Claude Code, `mkskill` helps you package it into a proper, shareable skill in seconds.

---

## What it does

When invoked, `mkskill` will:

1. Ask you to name the skill (or suggest one if you don't have one)
2. Ask whether it's **project-specific** or **global** — and save it to the right place
3. Guide you through writing a well-structured `SKILL.md`

**Project-level** → `.claude/skills/<name>/SKILL.md` (lives with your repo)  
**Global** → `C:\Users\<you>\.claude\skills\<name>\SKILL.md` (available everywhere)

---

## Trigger phrases

Claude will invoke `mkskill` when you say things like:

- *"Turn this into a skill"*
- *"I want to save this workflow as a skill"*
- *"Create a skill for..."*
- *"Help me make a reusable skill"*

---

## What a generated SKILL.md looks like

```markdown
---
name: your-skill-name
description: When should Claude use this skill — the more specific, the better
---

# your-skill-name

## What to use / install
...

## How to use it
...

## CRITICAL rules / gotchas
...

## Decision logic (optional)
...
```

### Key fields

| Field | Purpose |
|---|---|
| `name` | Unique identifier, lowercase English, used to invoke the skill |
| `description` | **Trigger condition** — when should Claude activate this skill? The more specific, the fewer false triggers |

---

## Installation

### Option 1 — Clone directly into your global skills folder

**macOS / Linux:**
```bash
git clone https://github.com/Hanaaa-Sying/mk-skill.git ~/.claude/skills/mkskill
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/Hanaaa-Sying/mk-skill.git "$env:USERPROFILE\.claude\skills\mkskill"
```

### Option 2 — Manual

1. Download `SKILL.md` from this repo
2. Place it at `~/.claude/skills/mkskill/SKILL.md`
3. Restart Claude Code

---

## Tips for writing good skills

- **`description` is a trigger condition**, not a feature description. Write it as: *"Use when the user wants to..."*
- Mark hard rules with `CRITICAL`, `NEVER`, or `IMPORTANT` so Claude treats them as non-negotiable
- Keep the body focused — what to use, how to use it, what to avoid
- Add a "Decision logic" section when the skill involves judgment calls

---

## Contributing

Have a skill worth sharing? Feel free to open a PR or issue — always happy to improve the template or add examples.

---

## License

MIT
