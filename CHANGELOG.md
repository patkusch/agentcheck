# Changelog

All notable changes to this project are listed here, newest first.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- First version. It runs [leash](https://github.com/patkusch/leash) (agent permissions), [skillgate](https://github.com/patkusch/skillgate) (agent skills) and [mandata](https://github.com/patkusch/mandata) (instruction files) on a repo and prints one page: what to fix first, what to check, what each tool saw, and what the page cannot tell you.
- It runs whichever of the three are installed and says which were not, with the command to install them. If no tool could run, it exits with 2 rather than looking clean.
- Advice that repeats word for word is given once and then pointed back to.
- The mandata line counts agent settings files as well as instruction files (hooks and tool servers that point at missing files are checked since mandata's 2026-12-08 update).
- `--json`, `--all` (show the small notes), `--only` and `--skip` (choose tools), and `--fail-on fix|check|never` (choose when the exit code is 1).

### Fixed
- `--only leash --skip leash` printed a page saying no tool could run. It now says the two options cancel out.
- `--only ""` ran every tool instead of none. A list with no tool in it is now refused.
- agentcheck could run code from the project it was checking: a folder called `leash`, `skillgate` or `mandata` in the project was started in place of the real tool. The project's folder is no longer searched.
- If one of the three tools broke and another ran clean, agentcheck exited with 0. It now exits with 2. A tool that is not installed or was skipped still does not fail the run.
- When a tool breaks, the first line of the page names it and says the page is not complete.
- If a tool's answer had an unexpected shape, agentcheck crashed, or read it as "0 skills". It now says that tool broke and still shows the others.

