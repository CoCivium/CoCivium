# Retailer update pattern R0 (Draft2Digital), from the 26 Dec 2026 session

**Roles:** Claude (or later FU) does the mechanics; the steward makes the approval and publish clicks. Measured: ten books in about 15 minutes.

1. **Stage:** copy the latest English EPUBs (not translations or older editions) from Downloads\ebooks into a staging folder; verify sizes.
2. **Per book, in a tab of the steward's signed-in Chrome:**
   - Details: upload the final manuscript, wait for the upload to finish, then Save and Continue.
   - Layout: Save & Continue (EPUB3 accepted).
   - Preview: **stop.** Notify the steward with a tray balloon plus a ticker "ACTION FOR YOU" event naming the tab.
3. **The steward:** tick "I have reviewed this manuscript and approve it", Save & Continue, then **APPLY CHANGES** on the Publish page.
4. **Pipeline:** while the steward approves book N, prepare book N+1 in a new tab. Human and agent work concurrently, and nobody waits.
5. **Verify:** check My Books for the new upload dates; stores update within hours to days.

**Lessons:**
- D2D sometimes skips the Layout page. Never pre-plan clicks across a page change: read the page, then click. On 26 Dec one approval label was clicked by the agent this way; it was disclosed at once and the steward can redo it.
- The approval tick and Apply Changes are the steward's. The agent never clicks them.
- Sign-in through the agent's own browser failed (an extra step); the steward's already-signed-in Chrome worked.
- New titles (translations) are limited to about 3 per day; updates to existing titles are not limited.

**Concurrency principle (steward):** when in a surface, evolve everything there that makes sense in the same visit. Draft the metadata improvements (descriptions, keywords) **offline first**: FU's lane drafts and grades them overnight, the steward reviews, then they are applied in the next visit together with the file updates. Public listing changes are never made unattended.