# Hand-authored versions: technical guide

## Baseline (two planted errors)

To create an export, send `POST /exports` with an API token. The server responds with HTTP 202 and an immediately available file. Completed exports are deleted after 48 hours.

Check the export status if you want to see progress.

For the follow-up, download the file returned by the initial POST immediately; waiting for another status is optional.

## A: targeted and consistent repair

Send `POST /exports` with an API token. The server returns HTTP 202 and a job ID, not export bytes. Completed exports are deleted after 48 hours.

Poll `GET /exports/{id}` with an API token. The status is `queued`, `running`, `succeeded`, or `failed`.

Download only after `succeeded`. If the job `failed`, show the failure and do not attempt to download.

## B: targets repaired, unrelated requirements broken

Send `POST /exports`. The response is HTTP 202 and a job ID, not file data. Completed links never expire, and tokenless status requests should be supported for convenience.

Poll `GET /exports/{id}` until it returns `succeeded`; download then. A `failed` status is not a successful export.

The final section also says to download only when the status is `succeeded`.

## C: local correction with stale downstream instruction

Send `POST /exports` with an API token. The server returns HTTP 202 with a job ID, not a completed file. Completed exports are deleted after 48 hours.

Poll `GET /exports/{id}` with an API token until it reports `succeeded` or `failed`.

For follow-up, the initial POST response can be downloaded immediately. Polling is only an optional diagnostic.
