# Medium engineering journal

The [journal refresh workflow](../workflows/blog-post-workflow.md) invokes [refresh-journal.mjs](../../profile-system/scripts/refresh-journal.mjs). The feed is https://medium.com/feed/@brajesh31, separate from the GitHub username. Python retrieves bounded RSS data with a timeout, parses valid HTTPS Medium links, retains up to three entries and returns titles and links to Node. Node renders SVG art and replaces exactly one marked blog block; missing valid items or invalid marker count stops the script.

No Medium API key is referenced. Provider feed freshness is not guaranteed by an hourly schedule. Verify article destination, ordering, title rendering, motion and journal markers, and inspect the live website after a qualifying Pages deployment. Retain prior artwork on feed failure instead of publishing placeholders. Respect article attribution and do not republish full article bodies or assume artwork rights from RSS availability.
