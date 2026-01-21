# Problem Tracker

A personal problem-tracking application designed to systematically capture everyday frustrations and pain points, with the goal of identifying promising startup ideas.

## Purpose

The best startup ideas come from problems founders experience personally. This project helps build the habit of noticing and documenting problems in daily life, then analyzing them for business potential.

## Project Structure

```
problem-tracker/
├── notes/           # Daily problem journals and observations
├── prototypes/      # Quick mockups and proof-of-concept code
├── research/        # Market research, competitor analysis, user interviews
└── CLAUDE.md        # This file
```

## Workflow

### 1. Capture (notes/)
- Record problems as you encounter them throughout the day
- Include specific details: time wasted, emotional impact, frequency
- Don't filter — even "small" problems can reveal big opportunities

### 2. Research (research/)
- Investigate promising problems deeper
- Look for existing solutions and their shortcomings
- Estimate market size and willingness to pay
- Conduct informal user interviews

### 3. Prototype (prototypes/)
- Build quick MVPs to test assumptions
- Focus on the core value proposition
- Get something in front of users fast

## Problem Journal Format

When logging problems in `notes/journal.txt`, capture:
- **What happened**: Describe the friction or pain point
- **Context**: Where, when, how often does this occur?
- **Impact**: Time lost, money spent, emotional frustration (1-10)
- **Current solutions**: How do people solve this today?
- **Why they fail**: What's missing from existing solutions?

## Evaluating Ideas

Rate potential startup ideas on:
1. **Problem severity** — Is this a vitamin (nice-to-have) or painkiller (must-have)?
2. **Frequency** — How often do people experience this?
3. **Market size** — How many people have this problem?
4. **Willingness to pay** — Will people spend money to solve it?
5. **Founder-market fit** — Are you the right person to solve this?

## Development Guidelines

- Keep prototypes simple — validate before building
- Prefer rapid iteration over perfect code
- Use modern web technologies (React, Node.js, etc.) for quick MVPs
- Document learnings and pivot decisions

## Commands

```bash
# Add a new problem observation
echo "- [problem description]" >> notes/journal.txt

# Start a new day's journal
echo "\nDay N: Problems I noticed today" >> notes/journal.txt
```
