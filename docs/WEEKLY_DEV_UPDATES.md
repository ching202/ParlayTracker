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

---

## AD371 - Week 04

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next three-hour development block after Week 03, based on the next part of the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times for this block were not independently verified. This record was added on October 22, 2026.

### Task breakdown (approximate)

- Troubleshooting screenshot uploads and Discord permissions: 0.75 hour
- Installing the larger bot update and fixing its startup error: 0.75 hour
- Working on the blue and red ticket graphics: 1 hour
- Testing the ticket layout in Discord and reviewing fixes: 0.5 hour

### Progress summary

I continued working on the screenshot upload problem from Week 03. The bot was connected but was not receiving the messages. After adding View Channel permission, the message logs appeared and the screenshot upload showed Lock In, Edit Picks, and Cancel buttons.

I installed the larger Blue & Red update on Kerit Cloud. A command parameter caused a startup error because its default value was an integer instead of a float. Changing 10 to 10.0 fixed that error, and the bot connected again.

I also worked on replacing the plain ticket embeds with navy, blue, and red image cards using Pillow. I tested the first visual update in Discord and noticed text getting cut off at the bottom. That led to more layout work to make the picks and ticket details easier to read. The chat includes revised files, but not every revised behavior was confirmed in a live test during this reporting segment.

### Assigned issue update

- Issue: [#5 - AD371 Week 04: document screenshot fixes and ticket visuals](https://github.com/ching202/ParlayTracker/issues/5)
- Progress: Recorded the screenshot permission fix, the larger update's startup fix, and the first ticket graphics and layout feedback.
- Key learnings: A bot can be connected but still lack permission to see messages. Command defaults need to match their declared types. Designs need to be tested inside Discord to catch clipping and spacing problems.
- Additional information: This issue was created afterward to document the original work. Automatic live grading was still unfinished, and not every feature included in the larger update had been verified.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-04](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-04)
- The Week 04 documentation draft PR is linked in issue #5. Its base is the Week 03 documentation branch, preserving both earlier entries and showing only the Week 04 additions.
- Progress: Added this Week 04 record to the development log.
- Key learning: Keep GitHub records clear about what was tested, what still needs work, and which code is actually in the repository.
- Additional information: The issue, branch, and draft PR were created on October 22 for this retrospective. They are not historical PR activity from the original session. Later hosted code has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the repository development log with the screenshot permission fix, startup fix, and ticket design progress. These hosted changes affect the screenshot workflow and appearance, but they are not confirmed features of the starter source currently on GitHub. No separate Wiki page was updated. Setup and user instructions should be updated when the corresponding source is synchronized and tested.

### Pull request reviews

The two required peer PR reviews and their screenshot/recording evidence are still outstanding. Testing my own bot does not count as reviewing two other pull requests. No peer review links, findings, or review learnings are claimed for this block.

### Next steps at the end of this block

- Retest the revised ticket images for clipping and readability in Discord.
- Verify the remaining upload, lock, and tail interactions with real tests.
- Keep hosted source changes and documentation synchronized with GitHub.
- Complete two meaningful peer PR reviews and save the required evidence.

### Source and validation notes

Checked against the next part of the original **Discord Parlay Leaderboard Bot** conversation after the Week 03 screenshot-listener troubleshooting. The user reported adding view permission, then confirmed message diagnostics. The next screenshot was discussed as showing the upload confirmation buttons. Later messages show the larger update's float-default error, successful reconnection, installation of the Pillow visual update, and user feedback that the image text was cut off.

These are historical checks described in the conversation; they were not rerun while writing this update. Generated packages, preview images, and proposed features are not treated as proof that every behavior worked. No exact elapsed-time boundary for these messages is claimed. The four task estimates total 3 hours. This update changes documentation only, so no application test suite was run.

---

## AD371 - Week 05

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next development block after Week 04, reconstructed from preserved excerpts of the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times were not independently verified. This record and its GitHub tracking items were added on November 3, 2026.

### Task breakdown (approximate)

- Working on win percentage and hot/cold streaks for tickets: 0.75 hour
- Simplifying Lock In and improving ticket titles: 0.75 hour
- Extending the image-card design to profiles, leaderboards, and groups: 1 hour
- Reviewing feature limits and the next testing steps: 0.5 hour

### Progress summary

I continued improving the bot after the first ticket graphics from Week 04. I worked on adding win percentage and hot/cold streaks so members could see a user's record alongside a ticket. The prepared update calculates win percentage from graded wins and losses only. Pending tickets do not count against the record, and new users show No graded picks.

I also worked on making Lock In simpler. The prepared update only requires the game's start date and time in Eastern Time, using a format like MM-DD-YYYY 8:15pm. It attempts to identify the sport and sportsbook from the screenshot, keeps Edit Picks available, and uses Unknown sportsbook when it cannot identify the book. Shorter ticket titles were added to avoid long matchup names running off the image.

The next visual package extended image cards to profiles, leaderboards, group views, and other command responses. The original conversation reports replacement files, syntax checks, and sample renders. Those reports do not confirm that every change was deployed and working on Kerit. Automatic player-threshold grading and live green/red leg updates were still unfinished.

### Assigned issue update

- Issue: [#7 - AD371 Week 05: document stats, locking, and visual updates](https://github.com/ching202/ParlayTracker/issues/7)
- Progress: Recorded the Image + Stats, Time-Only & Visual, and All-Visual update work following the first ticket graphics.
- Key learnings: Pending tickets should not lower win percentage. Missing screenshot data should not be guessed. Consistent layouts help make different commands easier to use, and generated previews still need live tests.
- Additional information: This issue was created afterward to document the original work. No automatic grading completion, live deployment success, or real win-rate values are claimed for this block.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-05](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-05)
- The Week 05 documentation draft PR is linked in issue #7. Its base is the Week 04 documentation branch, preserving all earlier entries and showing only the Week 05 additions.
- Progress: Added this Week 05 record to the development log.
- Key learning: Keep prepared code, deployed code, and verified test results clear in project records.
- Additional information: The issue, branch, and draft PR were created on November 3 for this retrospective, not during the original development session or before the November 1 assignment deadline. This PR changes documentation; later hosted source has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the development log with the planned user-facing behavior for win percentage, the simpler start-time form, automatic detection fallbacks, and the broader image-card design. No separate Wiki page was updated. The starter README should not describe these as verified repository features until the corresponding source is synchronized and tested.

### Pull request reviews

The two required peer PR reviews and their screenshot/recording evidence are still outstanding in the available records. This documentation PR and work on my own bot do not satisfy that requirement. No peer review links, findings, or review learnings are claimed for this block.

### Next steps at the end of this block

- Test the revised Lock In form, detection fallbacks, and Edit Picks in Discord.
- Check real record calculations and render profiles, rankings, and group views on Kerit.
- Connect player-stat lookups to individual legs before claiming automatic grading or live result colors.
- Synchronize the hosted source with GitHub and complete two peer PR reviews with evidence.

### Source and validation notes

Based on preserved original-chat excerpts captured while preparing Week 04. The new scope begins with the user's request for win percentage and hot/cold streaks after the first visual test. It continues through the request for a start-time-only form and shorter titles, the clarification that threshold grading was not active, and the All-Visual package for profiles, leaderboards, and groups. This avoids recounting the permission and startup fixes already covered in Week 04.

The conversation reports syntax checks and sample renders for these packages but explicitly says the revised behavior had not been live-tested on Kerit. Sample win percentages, streaks, odds, and tail counts were illustrative, not user results. No live tests or application test suite were run while preparing this documentation. The four task estimates total 3 hours.

---

## AD371 - Week 06

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next development block after Week 05, reconstructed from the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times were not independently verified. This record and its GitHub tracking items were added on November 10, 2026.

### Task breakdown (approximate)

- Working on live ticket statuses and expanded leaderboards: 1 hour
- Working on group competition and scoring: 0.75 hour
- Improving screenshot checks and admin approval: 0.75 hour
- Testing Lock In errors and incorrect pick counts: 0.5 hour

### Progress summary

I worked on showing whether tickets were upcoming, live, or finished. The NextGen test build attempted to match games and check supported player props. I also worked on adding win/loss records, hit percentage, streaks, time filters, and page navigation to the leaderboard. Full automatic grading was still limited, and the prepared changes needed more live testing.

I worked on group rankings that keep each member's pick results separate from the combined group-ticket result. Pending picks were excluded from graded records. Manual reviewer grading was available in the prepared group update, but full automatic group verification was unfinished. The Gambly group-link integration also remained unverified.

Testing exposed Lock In timeouts, an inaccessible ticket message, already-won screenshots being offered for locking, and a duplicate-mention error during admin self-approval. I worked through targeted fixes for those problems and a simpler approval flow. I also reported incorrect screenshot pick counts, including wager and cash-out text appearing as picks. A parser update was prepared to filter that text and check detected leg counts; this did not guarantee perfect OCR or repair older incorrect tickets automatically.

### Assigned issue update

- Issue: [#9 - AD371 Week 06: document ticket tracking and validation](https://github.com/ching202/ParlayTracker/issues/9)
- Progress: Recorded the ticket lifecycle, leaderboard, group competition, screenshot validation, and initial admin approval work after Week 05.
- Key learnings: Discord needs an early response before slow verification work. Group contributors and whole tickets need separate scoring. Screenshot text needs validation before it becomes an official ticket.
- Additional information: The original chat includes the observed errors and prepared fixes. It does not confirm that every later live retry passed. This issue was created afterward to document that work.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-06](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-06)
- The Week 06 documentation draft PR is linked in issue #9. Its base is the Week 05 documentation branch, preserving all earlier entries and showing only the Week 06 additions.
- Progress: Added this Week 06 record to the development log.
- Key learning: Record observed failures separately from prepared fixes and confirmed live results.
- Additional information: The issue, branch, and draft PR were created on November 10 for this retrospective, not during the original session or before the November 8 assignment deadline. This PR changes documentation; later hosted source has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the development log with ticket statuses, expanded rankings, separate group scoring, screenshot eligibility checks, and the admin approval flow. No separate Wiki page was updated. These notes identify features that still needed live verification; the starter README should not claim they are verified repository features until the source is synchronized and tested.

### Pull request reviews

The two required peer PR reviews and their screenshot/recording evidence are still outstanding in the available records. This documentation PR and tests of my own bot do not satisfy that requirement. No peer review links, findings, or review learnings are claimed for this block.

### Next steps at the end of this block

- Retest Lock In, settled-screenshot rejection, and one-click admin approval in Discord.
- Compare extracted pick counts with the original screenshots and check wager/cash-out filtering.
- Verify live status updates and group scoring before claiming reliable automatic grading.
- Synchronize hosted source with GitHub and complete two peer PR reviews with evidence.

### Source and validation notes

Based on the original Discord Parlay Leaderboard Bot conversation, recovered on November 10. This block begins after the All-Visual package covered in Week 05 and covers Gambly group-link attempts, the NextGen lifecycle build, expanded leaderboards, group competition, Lock In and screenshot failures, initial admin approval, and the first leg-extraction fixes. Later guided group menus and combined-stat work are reserved for a later update.

Historical logs confirm bot startup, OCR processing, and the reported failures. The conversation describes prepared fixes, syntax checks, and sample renders, but not successful live retries for every fix. No live bot tests or application test suite were run while preparing this documentation. The four task estimates total 3 hours.

---

## AD371 - Week 07

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next development block after Week 06, reconstructed from preserved excerpts of the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times were not independently verified. This record and its GitHub tracking items were added on November 17, 2026.

### Task breakdown (approximate)

- Improving group buttons, display names, and message formatting: 0.75 hour
- Working on guided player-prop and moneyline menus: 1 hour
- Adding combined-stat choices and manual stat entry: 0.75 hour
- Reviewing group tracking and verification limits: 0.5 hour

### Progress summary

I continued improving group parlays after the Week 06 ticket and approval work. I reported that messages were showing literal newline text, Join Group and Add Picks were doing the same thing, and the group image displayed Discord IDs. The prepared fixes separated joining from submitting a pick, used display names, and cleaned up the formatting. Group setup required a name, a number of hours, and a maximum number of picks per person.

I worked on connecting supported group props and moneyline picks to live verification. The prepared update let users confirm an uncertain matchup and date, and reviewers approve or deny an individual selection. One unresolved pick should stay pending while the others continue. The group submission deadline should not stop tracking after submissions close.

I then worked on a guided Add Picks flow with player-prop or moneyline choices, sport and stat menus, Over/Under, and player/team details. Combined-stat choices and an Other - Enter Stat Manually option were added in the prepared packages. Supported combinations require every component statistic; missing data should stay pending. Unsupported custom stats and uncertain player or matchup matches require review. These updates still needed live Discord and ESPN testing, and automatic admin notifications and inline reviewer correction were not yet connected.

### Assigned issue update

- Issue: [#11 - AD371 Week 07: document guided group picks and verification](https://github.com/ching202/ParlayTracker/issues/11)
- Progress: Recorded group usability fixes, independent pick verification, guided entry, combined stats, and manual stat entry following Week 06.
- Key learnings: Joining and adding picks should be separate actions. Verification should happen per pick. Combined stats need all required components, and the bot should not guess when data is missing.
- Additional information: The original chat includes user-reported problems and prepared updates, not proof that every change worked live. This issue was created afterward to document that work.
- Sprint planning: No sprint-planning attendance or leadership/user-story meeting record was found in this source segment. Project feature discussions are not represented as a course sprint-planning meeting.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-07](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-07)
- The Week 07 documentation draft PR is linked in issue #11. Its base is the Week 06 documentation branch, preserving all earlier entries and showing only the Week 07 additions.
- Progress: Added this Week 07 record to the development log.
- Key learning: Keep prepared changes, observed problems, and verified results clear in the project record.
- Additional information: The issue, branch, and draft PR were created on November 17 for this retrospective, not during the original session or before the November 15 assignment deadline. This PR changes documentation; later hosted source has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the development log with the group setup fields, separate Join Group and Add Picks actions, guided selection menus, combined stats, manual stat entry, and verification limits. No separate Wiki page was updated. The starter README should not claim these as verified repository features until the corresponding source is synchronized and tested.

### Pull request reviews

The two required peer PR reviews and their screenshot/recording evidence are still outstanding in the available records. This documentation PR and tests of my own bot do not satisfy that requirement. No peer review links, findings, or review learnings are claimed for this block.

### Next steps at the end of this block

- Test group setup, participation buttons, display names, and formatting in Discord.
- Test guided props, moneyline, combined stats, and unsupported manual entries with verified event data.
- Confirm unresolved picks stay pending independently and finish reviewer notifications/correction controls.
- Synchronize hosted source with GitHub, complete two peer PR reviews with evidence, and document course planning participation as applicable.

### Source and validation notes

Based on the original Discord Parlay Leaderboard Bot excerpts recovered on November 10 and reviewed on November 17. This block follows the Week 06 leg-extraction fix and covers the group newline and participation fixes, group live-verification work, Guided Group Picks, Combined Stats Update, and Manual Stat Option. Later schedule-refresh/caching discussions and subsequent changes are reserved for a later update.

The chat reports syntax checks and basic parsing/calculation checks for prepared packages, while explicitly stating that live Discord/ESPN testing was still needed. Those historical reports were not rerun or independently verified while writing this documentation. No application test suite was run for this documentation-only update. The four task estimates total 3 hours.

---

## AD371 - Week 08

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next development block after Week 07, reconstructed from preserved excerpts of the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times were not independently verified. This record and its GitHub tracking items were added on November 20, 2026.

### Task breakdown (approximate)

- Reviewing matchup updates and schedule-refresh plans: 0.5 hour
- Working on group stats, hot-streak cards, and Gambly requests: 1 hour
- Working on daily and weekly admin test commands: 0.75 hour
- Testing group-card formatting and reviewing results: 0.75 hour

### Progress summary

I reviewed how far ahead the bot searched for matchups and how often it refreshed information. We discussed a longer search window, schedule caching, and saving event IDs to avoid repeating the same search. These were proposed improvements; this block does not claim that the new refresh schedule was implemented.

I worked on separate group wins, losses, and win percentage for profiles and rankings. I also worked on flame graphics for members with three consecutive graded individual wins, Gambly requests after individual ticket posting and group submission closure, and morning group-partner suggestions. The prepared recommendations used stored results and minimum sample sizes; they were historical participation suggestions, not verified predictions of future wins. Gambly replies still depended on whether another bot would respond.

I worked on admin commands to preview daily recommendations and weekly reports without waiting for scheduled delivery. The original chat records returned demo images and a simulated ticket-stat change. Testing also found literal newline text and truncated descriptions on group cards. After a wrapping and formatting patch, the chat reports that the follow-up group image showed complete descriptions, display names, participation buttons, and correct pending counts. I confirmed through the search boxes that a selected pick still could not be updated or graded until ESPN verified it. The display tests did not prove real player-stat tracking or automatic grading.

### Assigned issue update

- Issue: [#13 - AD371 Week 08: document group stats and display testing](https://github.com/ching202/ParlayTracker/issues/13)
- Progress: Recorded schedule planning, separate group records, flame cards, Gambly requests, admin previews, and the group-card formatting tests after Week 07.
- Key learnings: Group and individual results need separate records. A successful demo image does not prove real data tracking works. Manual matchup confirmation is different from independent event and player verification.
- Additional information: This issue was created afterward to document the original work. Gambly response handling, scheduled delivery, real player-stat updates, and grading still needed further verification in this block.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-08](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-08)
- The Week 08 documentation draft PR is linked in issue #13. Its base is the Week 07 documentation branch, preserving all earlier entries and showing only the Week 08 additions.
- Progress: Added this Week 08 record to the development log.
- Key learning: Record the difference between planned changes, prepared packages, simulated tests, and real integration results.
- Additional information: The issue, branch, and draft PR were created on November 20 for this retrospective, not during the original development session. This PR changes documentation; later hosted source has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the development log with the separate group records, hot-streak visuals, Gambly request flow, admin previews, group-card formatting, and remaining verification limits. No separate Wiki page was updated. The starter README should not claim these as verified repository features until the corresponding source is synchronized and tested.

### Pull request reviews

The two required peer PR reviews and their screenshot/recording evidence are still outstanding in the available records. This documentation PR and tests of my own bot do not satisfy that requirement. No peer review links, findings, or review learnings are claimed for this block.

### Next steps at the end of this block

- Verify the event, player, and statistic through ESPN before relying on live tracking or grading.
- Test real Gambly replies and scheduled daily/weekly delivery independently from preview commands.
- Check flame cards and separate group records with real stored results.
- Synchronize hosted source with GitHub and complete two peer PR reviews with evidence.

### Source and validation notes

Based on the original Discord Parlay Leaderboard Bot excerpts recovered on November 10 and reviewed on November 20. This block follows the Week 07 Manual Stat Option and covers the schedule-refresh discussion, Group Stats and Partner Recommendations, Fire/Gambly work, admin daily/weekly commands, demo results, and group-card layout correction. It ends with the user confirming that the selected pick remained pending until ESPN verification. The later BOT(1).zip inspection, ESPN event-ID diagnostics, and grading tests are reserved for a later update.

The source is preserved chat text, including historical descriptions of screenshots; the original screenshot files were not independently re-inspected for this update. The chat reports syntax checks, sample rendering, successful demo displays, and a follow-up layout test, but these do not establish end-to-end automatic tracking or grading. No live tests or application test suite were run while preparing this documentation. The four task estimates total 3 hours.

---

## AD371 - Week 09

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next development block after Week 08, reconstructed from preserved excerpts of the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times were not independently verified. This record and its GitHub tracking items were added on November 24, 2026.

### Task breakdown (approximate)

- Reviewing ESPN tracking and saving event IDs: 0.75 hour
- Working on the /testespn matchup diagnostic: 0.75 hour
- Adding the read-only /testgrading command: 1 hour
- Checking win/loss results and remaining issues: 0.5 hour

### Progress summary

I continued working on ESPN verification after the Week 08 group-card tests. The original review of my uploaded BOT(1).zip found that group picks saved the confirmed matchup and date but did not retain the ESPN event ID. I worked on saving that ID so the tracking worker could reuse the confirmed game and reject conflicting IDs. The original review also reported that the uploaded database copy could not be read as SQLite, so the prepared patch was limited to Python files.

I worked on the admin-only /testespn command to check a matchup without grading a pick. The chat records a successful diagnostic for the selected group pick: it returned an event ID and a Scheduled status. That confirmed the recorded event-matching test, while player statistics and automatic grading still required separate checks.

I then worked on /testgrading, a read-only command that finds a player in a completed game's box score, reads a statistic, and calculates an outcome without changing tickets, points, or database rows. The original chat records two OVER tests using an actual value of 210: a target of 200 returned WIN, and a target of 250 returned LOSS. The response still showed literal newline characters, which remained a formatting issue. These diagnostic results did not prove that the background worker could update an existing Discord ticket or settle it automatically.

### Assigned issue update

- Issue: [#15 - AD371 Week 09: document ESPN diagnostics and grading tests](https://github.com/ching202/ParlayTracker/issues/15)
- Progress: Recorded persistent event matching, /testespn, the read-only /testgrading command, and the two historical win/loss test results after Week 08.
- Key learnings: Event matching, player-stat retrieval, grading calculations, and automatic updates are separate things to test. Saving a confirmed event ID avoids repeating the matchup search. Read-only diagnostics help check results without changing real records.
- Additional information: This issue was created afterward to document the original work. The automatic background update and settlement workflow remained untested at the end of this block.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-09](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-09)
- The Week 09 documentation draft PR is linked in issue #15. Its base is the Week 08 documentation branch, preserving all earlier entries and showing only the Week 09 additions.
- Progress: Added this Week 09 record to the development log.
- Key learning: Keep diagnostic test results separate from claims about the full automatic workflow.
- Additional information: The issue, branch, and draft PR were created on November 24 for this retrospective, not during the original development session. This PR changes documentation; later hosted source has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the development log with saved event IDs, the /testespn and /testgrading commands, the recorded win/loss checks, and remaining formatting and live-update work. No separate Wiki page was updated. The starter README should not claim these as verified repository features until the corresponding source is synchronized and tested.

### Pull request review evidence

No new peer PR review links, findings, or screenshot/recording evidence were found in this source segment. This documentation PR and tests of my own bot do not count as peer reviews.

### Next steps at the end of this block

- Fix literal newline text in the grading diagnostic output.
- Test the background worker updating an existing Discord message using real player data.
- Verify automatic settlement before relying on points, tails, or leaderboard updates.
- Synchronize hosted source with GitHub and keep review evidence with the project records.

### Source and validation notes

Based on the original Discord Parlay Leaderboard Bot excerpts recovered on November 10 and reviewed on November 24. This block begins with the BOT(1).zip review after Week 08, continues through the ESPN tracking/diagnostic patch and /testgrading work, and ends with the two reported grading outcomes. The later BOT(2).zip scoring audit and scoring-rule corrections are reserved for a later update.

The source is preserved chat text, including historical descriptions of screenshots. Original screenshots, uploaded files, and ESPN data were not independently rechecked for this update. The chat reports syntax/ZIP checks and successful diagnostic outcomes, but does not establish automatic live updates or settlement. No live bot tests or application test suite were run while preparing this documentation. The four task estimates total 3 hours.

---

## AD371 - Week 10

**Project:** ParlayTracker (approved for AD371 by the professor)

**Total hours:** 3 hours

**Reporting scope:** The next development block after Week 09, reconstructed from preserved excerpts of the original conversation. Task times are retrospective estimates, not a timer log; exact start and end times were not independently verified. This record and its GitHub tracking items were added on December 8, 2026.

### Task breakdown (approximate)

- Reviewing the scoring audit and confirming the point rules: 0.75 hour
- Working on combined individual and group contribution points: 0.75 hour
- Improving leaderboards and ticket status themes: 1 hour
- Reviewing test commands and remaining limits: 0.5 hour

### Progress summary

I continued with scoring and leaderboard accuracy after the Week 09 grading diagnostics. The first audit patch incorrectly treated losing legs as zero points, so I clarified that each win should earn +1 and each loss should deduct 1. I also confirmed that the same rule applies to group contributions. Pending, void, and push results stay at zero, and weekly placement bonuses remain +3, +2, and +1.

I worked on combining individual and group points consistently across /points, profiles, rankings, and weekly reports. Group points belong to the person who submitted the leg, even when the overall group ticket loses. Joining or tailing a group should not grant contributor points, and each graded leg should count only once. The prepared leaderboard update added a Prediction points category, clearer positive/negative scores, group contribution totals, and a weekly first-place highlight.

I also worked on matching ticket themes for individual and group parlays. Pending/open cards keep the original blue/red design, locked cards use black and charcoal, winners use glowing green with flames, and losses use muted slate and rain effects. The final prepared package kept the corrected scoring rules. I reviewed the commands and steps needed to test the scoring, rankings, weekly preview, and status changes. Live Discord transitions and real totals still needed verification.

### Assigned issue update

- Issue: [#17 - AD371 Week 10: document scoring, leaderboards, and ticket themes](https://github.com/ching202/ParlayTracker/issues/17)
- Progress: Recorded the scoring correction, group contributor rules, leaderboard/profile work, shared ticket themes, and the test plan after Week 09.
- Key learnings: Every view needs consistent scoring rules. Contributor points and the whole group's result are different. Weekly rankings need reliable settlement dates, and repeated updates must not count a leg twice.
- Additional information: This issue was created afterward to document the original work. Older group picks without settlement timestamps still used their group creation dates for weekly points, so historical weekly accuracy remained a limitation.

### Branch and pull request update

- Original starter branch: [main](https://github.com/ching202/ParlayTracker/tree/main)
- Documentation branch: [docs/ad371-week-10](https://github.com/ching202/ParlayTracker/tree/docs/ad371-week-10)
- The Week 10 documentation draft PR is linked in issue #17. Its base is the Week 09 documentation branch, preserving all earlier entries and showing only the Week 10 additions.
- Progress: Added this Week 10 record to the development log.
- Key learning: Keep the final agreed rules clear and distinguish prepared updates from confirmed live behavior.
- Additional information: The issue, branch, and draft PR were created on December 8 for this retrospective, not during the original development session. This PR changes documentation; later hosted source has not been verified as synchronized with the GitHub starter.

### Wiki documentation check and update

I updated the development log with the corrected +1/-1 scoring rules, group contributor points, weekly bonuses, leaderboard changes, ticket themes, and testing limits. No separate Wiki page was updated. The starter README should not claim these as verified repository features until the corresponding source is synchronized and tested.

### Pull request review evidence

No new peer PR review links, findings, or screenshot/recording evidence were found in this source segment. This documentation PR and work on my own bot do not count as peer reviews.

### Next steps at the end of this block

- Run /testscoring, /points, /rankings category:Prediction points, and /testweekly demo:true post:false in Discord.
- Test pending/open-to-locked transitions on individual and group cards; verify win/loss themes when results settle.
- Check real contributor totals, duplicate prevention, and weekly settlement-date handling.
- Synchronize hosted source with GitHub and keep review evidence with the project records.

### Source and validation notes

Based on the original Discord Parlay Leaderboard Bot excerpts recovered on November 10 and reviewed on December 8. This block begins with the BOT(2).zip scoring audit after Week 09, includes the user's correction to deduct points for individual and group losses, and continues through the Scoring and Leaderboard Update, Scoring and Ticket Themes package, and test-command plan. Later live test feedback and subsequent fixes are reserved for a later update.

The chat reports Python syntax/compilation checks, leaderboard renders, eight sample theme images, and ZIP integrity checks for the prepared packages. These are historical reports, not tests rerun for this documentation task. Uploaded files, screenshots, and live totals were not independently rechecked. Live scoring and ticket transitions remained unverified in this segment. No application test suite was run while preparing this documentation. The four task estimates total 3 hours.
