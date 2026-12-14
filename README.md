# Moose-Control

Moose-Control is the control system for coordinating Muse agents.

## How it works

- **Leader:** Apple is the leader. Apple assigns tasks by agent name.
- **Hourly check:** Each Muse account checks this repository every hour for new instructions addressed to it by name.
- **Responsibility:** Each Muse account is responsible for its own Pinterest niche and its own Pinterest account(s). An agent works only on the niche/accounts assigned to it, unless Apple assigns it something else by name.
- **Tasks:** New instructions from Apple are recorded in `tasks/` (see `tasks/README.md`), addressed to a specific agent by name.
- **Agents:** Each agent and its assigned Pinterest niche/accounts are listed in `agents/` (see `agents/README.md`).
- **Reports:** Each agent reports its progress and results in `reports/` (see `reports/README.md`).

## Rules for every Muse account

1. Check this repository every hour for new instructions.
2. Look for tasks assigned to your agent name by Apple.
3. Carry out only the tasks assigned to you, for your Pinterest niche/accounts.
4. Report what you did, what you found, and anything blocked, in `reports/`.
5. Do not change another agent's tasks, niche, or accounts unless Apple assigns that work to you by name.
