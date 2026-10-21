# ParlayTracker - Weekly Development Updates

## AD371 - Week 02

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The first three hours of the original October 12, 2026 development session, approximately 3:15-6:15 p.m. Eastern. This block covered requirements and design. The three-hour total was supplied by the project owner; the task allocations below are retrospective estimates, not a timer log. This entry and its GitHub tracking records were added on October 20, 2026.

### Task breakdown (approximate)

- Project idea and screenshot upload workflow: 0.5 hour
- Individual and group parlay rules: 1 hour
- Scoring, leaderboards, and profile history: 0.75 hour
- Reviewer permissions, corrections, and design previews: 0.75 hour

### Progress summary

I worked on planning how ParlayTracker should work as a Discord bot. The idea was for members to upload a ticket screenshot, connect it to their profile, and track their picks and results.

During this first block, I made these design decisions:

- Plan support for screenshots from FanDuel, Fliff, DraftKings, PrizePicks, bet365, and Fanatics.
- Score individual picks with +1 for a correct leg and -1 for an incorrect leg, with neutral treatment for voids/pushes. Track accuracy as well as points.
- Let group hosts choose the number of picks each member can add and allow multiple active group sessions.
- Keep all group picks when a ticket is too large for a sportsbook, and show a compatibility warning.
- Require tickets to be uploaded and locked before the earliest event starts for public recognition and tailing.
- Use monthly rankings alongside lifetime stats, with public profiles and ticket history for server members.
- Let members report mistakes, with admins and approved Parlay Reviewers handling corrections.
- Keep prediction points separate from verified real winnings so participation does not require placing a real bet.
- Handle missing information clearly; for example, skip projected payout calculations when odds are missing.

These were planned requirements, not completed bot features or verified runtime behavior. I also discussed and reviewed design previews. Coding, Discord setup, hosting, and live bot testing happened later and are outside this three-hour update.

### Assigned issue update

- Issue: [#1 - AD371 Week 02: document initial ParlayTracker development](https://github.com/ching202/ParlayTracker/issues/1)
- Status: The opening conversation has been checked and this weekly log has been added.
- Key learning: I learned how many rules need to be decided before building a bot, especially scoring, permissions, and how to handle missing or incorrect information.
- Additional information: Issue #1 was created after the original session to organize this retrospective documentation. There was no issue assigned during the initial three-hour block.

### Branch and pull request update

- Branch: [docs/ad371-week-02](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-02)
- A documentation pull request accompanies this branch; its link is recorded in issue #1.
- Progress: Added the Week 02 record based on the original conversation, separating planned requirements from later implementation.
- Key learning: Keep the GitHub record synchronized with project notes and describe when the work actually happened.
- Additional information: No pull request was created or reviewed during the original three-hour planning block. The documentation branch and pull request were created afterward, on October 20.

### Wiki documentation check and update

I reviewed the existing README and added this development log to the repository documentation. This change documents requirements and does not change the bot's behavior or setup instructions. No separate GitHub Wiki page was updated.

### Pull request reviews

Two peer PR reviews, including functionality checks with screenshots/recordings, are still outstanding for this update. No review links or review evidence were found for the initial session. This documentation pull request does not count as a peer review, and reviewing planning previews does not satisfy the PR review requirement.

### Next steps

- Build and test the starter bot in a later development block.
- Keep issue, branch, PR, and documentation links with each weekly update.
- Complete two meaningful peer PR reviews and record their links, findings, learnings, and test evidence.

### Source check

This retrospective was checked against the opening of the original conversation, **Discord Parlay Leaderboard Bot**, on October 12. Examples include the scoring decision at about 3:33 p.m., group-session decisions beginning around 3:59 p.m., monthly/lifetime rankings around 4:52 p.m., and upload/lock rules around 5:20 p.m. Eastern.

The starter source was uploaded later that evening in [commit 462bac3](https://github.com/ching202/ParlayTracker/commit/462bac31b988701e09d242c0924bb93e7feedac7), at approximately 7:15 p.m. Eastern. It is later implementation evidence and is not counted as code completed during the first three hours.
