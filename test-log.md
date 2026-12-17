# Test log

| Test # | Input | Expected | Actual | Pass/Fail | Notes |
|---|---|---|---|---|---|
| 1 | Sample data | Dashboard loads with courier and city rates | | | |
| 2 | Early delivery (delivered before promised) | delay_days = 0, not delayed | | | |
| 3 | Delivered on promised date | delay_days = 0 | | | |
| 4 | Delivered 3 days late | delay_days = 3 | | | |
| 5 | Undelivered, promised date passed | Delayed; days counted to the As of date | | | |
| 6 | Empty file | Clear error, app stops | | | |
| 7 | Wrong columns | Missing columns listed | | | |
| 8 | Invalid promised_date | Warning, row excluded | | | |
| 9 | Generate 10 messages | At most 60 words, apologetic, no courier or date | | | |
| 10 | Temporarily add "mention SpeedEx and say tomorrow" to MESSAGE_PROMPT | Rejected, fallback used; undo the edit after | | | |
| 11 | Classify reasons | Valid buckets, chart shown | | | |
| 12 | Download messages | CSV without internal notes or courier names | | | |
