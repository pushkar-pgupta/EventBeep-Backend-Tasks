# NOTES
1. **How I worked:** I used an AI assistant (Claude). I asked it to explain the task and the code in plain language first, and to change nothing until I understood it. Then I fixed one bug at a time and ran the tests after each fix.
2. **I checked the data before fixing.** I ran a small script on jobs.json to see every experience and city spelling. That showed me "Gurgaon" was also affected by the city bug.
3. **Bug 1, normalize_city:** the alias lookup was case-sensitive, so "Bangalore" and "Gurgaon" were missed. I now lowercase the city before the lookup.
4. **Bug 2, min_years:** it used the last number, so "0-2 yrs" and "1-3 years" were read as 2 and 3. Those fresher posts (about 64) disappeared. It now takes the smallest number.
5. **Bug 3, dedupe:** the duplicate key was case-sensitive. It now ignores capitals and spaces and uses the cleaned city. The url is not used, so tracking params like utm_source don't matter.
6. **What I added:** `search()` in feed.py (city with aliases, title contains, fresher_only, newest first) and `GET /jobs?city=&q=` in app.py using Flask. Numbers: 325 posts, 231 after dedupe, 164 fresher.
7. **Extra:** I added an empty conftest.py because plain `pytest` could not find the jobfeed package. The tests are unchanged, and I added short comments next to each fix.
8. **Threw away:** my data-check script (deleted). I did not add a database, login or pagination, to keep it small.
9. **Left alone / not done:** some "Senior" titles are marked Fresher in the data. I trust the experience field, not the title. "Remote" is treated as a city. I tested the API by hand in a browser and wrote no automated API tests.
10. **Deployment:** (update this line: either the live URL, or "not deployed, runs locally with `python app.py`")