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


---

## AD371 - Week 03

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** Hours 4-6 of the original October 12, 2026 session, continuing after Week 02 (approximately 6:15-9:15 p.m. Eastern). The task breakdown is a retrospective estimate, not a timer log. This record was added on October 20, 2026.

### Task breakdown (approximate)

- Continuing group, leaderboard, ticket, and reviewer design previews: 0.5 hour
- Setting up Discord and uploading the starter project to GitHub: 0.75 hour
- Configuring Kerit Cloud and testing the first ticket commands: 1 hour
- Starting screenshot reading (OCR) and troubleshooting automatic uploads: 0.75 hour

### Progress summary

I moved from planning into getting the starter bot running. I reviewed more design previews, set up the Discord bot, and uploaded the Python project to GitHub. I then worked through hosting it on Kerit Cloud.

The hosting setup needed the startup filename changed from app.py to bot.py. I also configured the bot's private environment settings. The bot connected to Discord, created a test ticket with /parlay, and posted the locked ticket with /lock. I confirmed that it would not let me tail my own ticket.

After the basic commands worked, I started adding OCR.space so the bot could read screenshots. I wanted normal screenshot uploads to show Lock In, Edit Picks, and Cancel buttons underneath the image. Those automatic uploads needed troubleshooting. This update records the start of that work and does not claim the complete automatic workflow, advanced scoring, group system, or Gambly integration was finished.

### Assigned issue update

- Issue: [#3 - AD371 Week 03: document starter setup and first tests](https://github.com/ching202/ParlayTracker/issues/3)
- Progress: Recorded the transition from design previews to the starter deployment, initial Discord tests, and OCR work.
- Key learnings: The code, startup filename, dependencies, and environment settings all need to match. Console logs help identify what is failing. Reading screenshot text and handling ordinary Discord upload events are separate things to test.
- Additional information: This issue was created afterward to document the original work. No issue was assigned during the original block. No tokens or API key values are included in this log.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Original source upload: [commit 462bac3](https://github.com/ching202/ParlayTracker/commit/462bac31b988701e09d242c0924bb93e7feedac7)
- Documentation branch: [docs/ad371-week-03](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-03)
- The Week 03 documentation draft PR is linked in issue #3. It is based on the Week 02 documentation branch so the existing entry is preserved and the new review shows only Week 03.
- Progress: Appended the next three-hour record to this log.
- Key learning: Keep source changes, deployed files, documentation, and test evidence connected through GitHub records.
- Additional information: The original starter files were uploaded directly to main. The Week 03 issue, documentation branch, and draft PR were created on October 20; they are not historical PR activity from October 12. The later hosted OCR changes have not been verified as committed to this repository.

### Wiki documentation check and update

I checked the starter README and added this Week 03 entry to the repository development log. The README's starter limitations still matter: its source uses manual pick entry and a tail-count leaderboard. The OCR work discussed here was a later hosted update, so it is not represented as a completed feature of the GitHub starter. No separate Wiki page was updated. This documentation change does not modify the application.

### Pull request reviews

The two required peer PR reviews and their screenshots/recordings are still outstanding. Testing my own bot commands does not count as reviewing two other pull requests. No peer review links or findings are claimed for this reporting block.

### Next steps at the end of this block

- Continue diagnosing automatic screenshot detection and confirm the upload buttons work in Discord.
- Clean up extracted screenshot text and preserve a way for users to correct it.
- Test another member's tailing flow and the remaining commands.
- Keep later code changes and test evidence synchronized with GitHub.

### Source and validation notes

Checked against the original **Discord Parlay Leaderboard Bot** conversation and the starter repository. The chat includes design previews around 6:33-6:39 p.m., Discord/GitHub setup afterward, the startup filename fix around 7:59 p.m., environment setup around 8:08-8:16 p.m., the first locked ticket and self-tailing check around 8:25 p.m., and OCR work beginning around 8:28 p.m. Eastern. The source upload commit is dated approximately 7:15 p.m.

The original chat reports the live connection, draft creation, public lock, and blocked self-tail. Those historical checks were not rerun while writing this update. The original advanced interface previews used demonstration data; they are not proof that the corresponding Discord features were implemented. The four task estimates total 3 hours. This update changes documentation only, so no application test suite was run.
