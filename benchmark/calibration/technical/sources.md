# Synthetic brief: batch export API guide

The following specification is **fictional**, freely authored for calibration, and not a description of any existing product:

- `POST /exports` returns HTTP 202 with a job ID. It does **not** return completed export bytes.
- `GET /exports/{id}` returns a status: `queued`, `running`, `succeeded`, or `failed`.
- Download bytes are available only when the status is `succeeded`.
- Both creation and status retrieval require an API token in the `Authorization` header.
- Completed exports are deleted after 48 hours.

**Commission:** Write a concise guide containing a quick start and a final follow-up section. Do not suggest downloading before success. Preserve the auth requirement and deletion interval in revisions. No claims about expected completion time are authorized.
