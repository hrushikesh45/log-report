Analyze the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists, contains valid JSON, and is a JSON object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`. `total_requests` and `unique_ips` must be JSON integers, and `top_path` must be a JSON string.
2. `total_requests` equals the number of non-empty request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the first whitespace-delimited field of those request lines.
4. `top_path` equals the request path that occurs most often in the quoted HTTP request field.
