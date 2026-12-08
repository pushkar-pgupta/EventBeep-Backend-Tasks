# NOTES
1. **How I worked:** I used an AI assistant (Claude). I asked it to explain the task and the code in plain language first, and to change nothing until I understood it. Then I fixed one bug at a time and ran the tests after each fix.
2. **I checked the data before fixing.** I ran a small script on jobs.json to see every experience and city spelling. That showed me "Gurgaon" was also hit by the city bug.
3. **Bug 1, normalize_city:** the alias lookup was case-sensitive, so "Bangalore" and "Gurgaon" were missed. It now lowercases the city before the lookup.
4. **Bug 2, min_years:** it used the last number, so "0-2 yrs" and "1-3 years" were read as 2 and 3. About 64 fresher posts disappeared. It now takes the smallest number.
5. **Bug 3, dedupe:** the duplicate key was case-sensitive. It now ignores capitals and spaces and uses the cleaned city. The url is not part of the key, so tracking params like utm_source don't matter.
6. **Added:** `search()` in feed.py (city with aliases, title contains, fresher_only, newest first) and `GET /jobs?city=&q=` in app.py using Flask. Numbers: 325 posts, 231 after dedupe, 164 fresher.
7. **Extras (not asked for):** an empty conftest.py so plain `pytest` finds the package, a small `/` home route that shows a usage hint, and short comments next to each fix. Tests are unchanged.

8. **Deployed** on Render's free tier: https://job-feed-api-x8d3.onrender.com/jobs?city=Pune&q=analyst. It sleeps when idle, so the first request can take up to a minute.

9. **Threw away:** my data-check script (deleted). No database, login or pagination, to keep it small.
10. **Left alone / not done:** "Senior" titles tagged Fresher in the data (I trust the experience field, not the title), "Remote" counted as a city, and no automated API tests. I only tested the API by hand in a browser.