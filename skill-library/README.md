# Skill index

491 Claude skills from 46 public packs, with what each does and where it comes from. The skills themselves stay in their own repositories; the most useful ones are copied in `skills/` where the licence allows it.

`hooks/skill-router.py` is a small local Claude Code hook that matches each request to this kind of index and names the skills that fit. It expects a tab-separated index at `~/.claude/skill-library/INDEX.tsv` with pack, name, path and description.
