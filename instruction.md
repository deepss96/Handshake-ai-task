There is an Apache-style access log located at `/app/access.log`. Analyze the traffic and summarize what you find in a JSON file at `/app/report.json`.

Success criteria:
1. The report contains a key `total_requests` with the total number of requests.
2. The report contains a key `unique_ips` with the total number of unique client IP addresses.
3. The report contains a key `top_path` with the most popular requested page path.
