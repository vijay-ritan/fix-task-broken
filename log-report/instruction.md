An Apache-style access log is at `/app/access.log`. Read it and write a JSON summary
to `/app/report.json` with exactly these keys:

- `total_requests` — integer, total number of log lines
- `unique_ips` — integer, number of distinct client IP addresses
- `top_path` — string, the URL path that appears most often in requests

Success criteria:
1. `/app/report.json` exists and is valid JSON with keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the exact count of requests in the log.
3. `unique_ips` equals the exact number of distinct client IPs in the log.
4. `top_path` equals the single most-requested URL path in the log.
