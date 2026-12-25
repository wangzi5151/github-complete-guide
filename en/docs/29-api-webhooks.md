# APIs and Webhooks: Connect `my-site` to the Outside World

> **Layer**: Core main line (required) · Chapter 29 / 30 · Project: `my-site`
>
> **What this solves**: Read and write repository data with the REST API, receive events with Webhooks, and handle auth, rate limits, and signature verification.
>
> **Continues from**: Security is configured. The last chapter turns GitHub from a website into a platform scripts can call.
>
> **Previous**: [Security and Permissions: Deleting the File Is Too Late](28-security-permissions.md)

Many automations do not need an Action: a scheduled check on your own server, an external system notified on release, or bulk labeling. Those use the API or Webhooks.

## REST API: get one request working

The root is `https://api.github.com`. Fetch `my-site`:

```bash
curl -s \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer $GH_TOKEN" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/YOUR_USERNAME/my-site
```

The JSON includes `full_name`, `default_branch`, `html_url`, `visibility`, `stargazers_count`, and more. Notes:

- `Accept` and `X-GitHub-Api-Version` pin the API version so default behavior does not shift under you.
- `Authorization` uses a Bearer token. **Never put `?access_token=` in the URL**; proxies and logs record it.
- Unauthenticated calls allow 60 requests/hour; authenticated calls generally 5,000/hour. Check:

  ```bash
  curl -s -H "Authorization: Bearer $GH_TOKEN" https://api.github.com/rate_limit
  ```

  `resources.core.remaining` is what is left.

### Create an Issue

```bash
curl -s -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer $GH_TOKEN" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/YOUR_USERNAME/my-site/issues \
  -d '{"title":"Check mobile after release","body":"Re-check 375px width after v1.0.0.","labels":["task"]}'
```

Success returns `201 Created` with `number` and `html_url`. Common errors:

- `401 Bad credentials`: wrong/expired token, or missing `Bearer`.
- `403 Resource not accessible by integration`: token lacks permission, often a fine-grained token without Issues write.
- `422 Unprocessable Entity`: missing `title` or malformed field; inspect the `errors` array.
- `404 Not Found`: wrong repo name, or token cannot see a private repo.

### Pagination and filters

List endpoints return 30 items by default; `per_page` (max 100) and `page` paginate, and the `Link` response header carries `next` / `last`. Filter with query parameters:

```
/repos/{owner}/{repo}/issues?state=open&labels=bug&per_page=100
```

Remember `/issues` also returns PRs, because a PR is an Issue in the API. Filter on the `pull_request` field.

## `gh api`: less auth and URL boilerplate

```bash
gh api repos/YOUR_USERNAME/my-site/issues --paginate
gh api repos/YOUR_USERNAME/my-site/issues --method POST -f title="test" -f body="from gh api"
gh api graphql -f query='{ viewer { login } }'
```

`--paginate` follows pages; `-f` sends strings and `-F` sends numbers/booleans. Scripts generally want `gh api`.

## GraphQL: fetch several resources at once

One endpoint: `https://api.github.com/graphql`, POST only. Good when one request needs repo, issues, PRs, and releases:

```graphql
query {
  repository(owner: "YOUR_USERNAME", name: "my-site") {
    name
    issues(first: 5, states: OPEN) {
      nodes { number title labels(first: 3) { nodes { name } } }
    }
    releases(first: 1) { nodes { tagName publishedAt } }
  }
}
```

```bash
gh api graphql -f query='query { repository(owner: "YOUR_USERNAME", name: "my-site") { name } }'
```

GraphQL errors may appear in an `errors` array while HTTP stays 200. Check both.

## Webhooks: GitHub pushes events to you

REST is you asking; a Webhook is GitHub pushing. Repo **Settings → Webhooks → Add webhook**:

- **Payload URL**: your endpoint, e.g. `https://example.com/hooks/github`.
- **Content type**: `application/json`.
- **Secret**: a random string for signature verification.
- **Events**: `Issues`, `Pull request`, `Release`, `Push`, etc.
- **Active**: checked.

Each event is a POST with headers:

```
X-GitHub-Event: issues
X-GitHub-Delivery: 72d3162e-cc78-11e3-81ab-4c9367dc0958
X-Hub-Signature-256: sha256=...
```

Your handler must:

1. **Verify the signature**: HMAC SHA-256 over the **raw request body** with the secret, compared against `X-Hub-Signature-256`. Do not re-serialize parsed JSON; key order changes break the check.
2. **Dispatch by event and action**: `issues` can be `opened` or `closed`; handle only what matters.
3. **Return 2xx quickly**: GitHub expects a response within 10 seconds and retries on timeout. Push slow work to a queue. Retries can repeat deliveries, so be idempotent (dedupe on `X-GitHub-Delivery`).

For local testing, smee.io or ngrok tunnels a public URL to localhost; no server purchase needed.

## Webhook or GitHub App

- **Webhook**: repo-level, sends events, no install authorization. Good for simple notifications and internal automation.
- **GitHub App**: fine-grained permissions, installs across repos, uses installation tokens for API calls. Good for products others install.
- **OAuth App**: acts on behalf of a user, often with broad scopes (classic OAuth with `repo` sees everything). Prefer GitHub Apps or fine-grained PATs today.

Least privilege applies everywhere. For `my-site`, a repo Webhook suffices; for a SaaS integration, prefer an official App.

## Security and rate limits

- Store tokens in environment variables or Secrets, never code or URLs.
- Random Webhook secret; return 400/401 on failed verification without processing.
- Fine-grained token limited to one repo and required permissions for scripts.
- Rate limits: 5,000/hour authenticated, higher for GitHub Apps. Watch `x-ratelimit-remaining`, batch, and wait for reset.
- Do not log full tokens or sensitive request bodies.

## Where beginners get burned

- **`?access_token=` in the URL**: leaks to logs. Use a header.
- **Skipping Webhook signature verification**: anyone can forge a POST. Always verify `X-Hub-Signature-256`.
- **Processing longer than 10 seconds**: GitHub times out and retries, duplicating work. Respond first, process asynchronously.
- **Ignoring retry idempotency**: one event creates two issues. Dedupe by delivery ID.
- **Classic PATs for convenience**: broad scope; one leak affects every repo. Use fine-grained.
- **Treating error responses as success**: GraphQL 200 can carry `errors`; REST still needs status and body checks.

## Two common questions

**Webhook retries and duplicate processing?** Usually the handler takes over 10 seconds or returns non-2xx. Store `X-GitHub-Delivery` for dedupe, return 202 quickly, then process asynchronously. Retries reuse the delivery ID; make handling idempotent.

**REST returns 403 but the token looks right?** Read the response body and `X-RateLimit-Remaining`: could be rate limiting or a fine-grained token missing repo permission. Check the message instead of guessing.

**GraphQL shows errors with HTTP 200?** GraphQL puts business errors in the `errors` array while HTTP stays 200. Scripts must check `errors`, not only status. `gh api graphql` behaves the same.

## One last piece of advice

Two rules for API calls: treat tokens as passwords, and handle failure. Networks drop, rate limits hit, Webhooks retry. Set timeouts, check status codes, wait on `Retry-After`, and dedupe on `X-GitHub-Delivery`. Get the request working with `gh api` first, then port it to production code; that removes most auth and encoding mistakes.

In daily work, inspect response headers with `curl -i` or `gh api --include` to see rate limits, pagination, and errors. Run requests by hand before scripting them. GitHub sends deprecation hints in headers; log them for troubleshooting.

Send the API version header instead of relying on defaults so deprecation warnings arrive early. Rotate Webhook secrets periodically; support both secrets briefly before removing the old one.

For pagination prefer `--paginate` or follow the `Link` header instead of guessing page counts.

## Two things to remember

1. REST calls `https://api.github.com` with `Authorization: Bearer` and `X-GitHub-Api-Version`; authenticated limit is 5,000/hour; `gh api` removes boilerplate.
2. Webhooks: verify `X-Hub-Signature-256`, return 2xx fast, process asynchronously and idempotently; never log tokens or secrets.

## Next stop

The main line ends here. Tie together Issues, PRs, CI, Pages, Releases, and security in the capstone:

[Open Source Capstone: Ship a Maintainable RepoPulse →](Y2-open-source-capstone.md)

**Exercise**: [Exercise 33: GitHub API integration](../exercises/exercise-33-github-api-integration.md) (Ready now; Exercise 39 is the final capstone.)
