# NetBird: Microsoft Sentinel, Google SecOps and Elastic

The same data source as the Splunk add-on of this repository, for three other platforms.

| Platform | Status |
|---|---|
| Google SecOps | `google-secops/netbird`: response integration (Ping, Search Audit Events). Waits for the submission to chronicle/content-hub |
| Elastic | Submitted: [elastic/integrations#23423](https://github.com/elastic/integrations/pull/23423) |
| Microsoft Sentinel | Not possible for now. The audit endpoint has no date filter, so a polling connector would load the same events at every run. The traffic endpoint has one, but NetBird offers it in its cloud only. |

The Google integration answers questions during an investigation. It does not collect logs continuously.

## Checks

- `mp validate`: 23 of 23. `mp test`: 5 of 5, against a simulated API (rate limit, wrong credentials, period filter).
- **Not tested on a real NetBird account or SecOps instance.**

Prepared with AI assistance.
