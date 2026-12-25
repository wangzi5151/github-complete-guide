# GitHub REST/GraphQL API in Practice

> **Layer**: Advanced branch (optional) · read after the related main-line chapter
>
> **How to read**: lookup material — jump by heading when you need it; no need to read end to end.

## REST API Advanced Usage

### Pagination Handling

```javascript
async function getAllIssues(owner, repo) {
  const issues = [];
  let page = 1;
  
  while (true) {
    const response = await fetch(
      `https://api.github.com/repos/${owner}/${repo}/issues?page=${page}&per_page=100`,
      {
        headers: {
          Authorization: `token ${process.env.GITHUB_TOKEN}`,
          Accept: 'application/vnd.github.v3+json',
        },
      }
    );
    
    const data = await response.json();
    if (data.length === 0) break;
    
    issues.push(...data);
    page++;
  }
  
  return issues;
}
```

### Rate Limit Handling

```javascript
async function makeRequest(url) {
  const response = await fetch(url, {
    headers: {
      Authorization: `token ${process.env.GITHUB_TOKEN}`,
    },
  });
  
  // Check rate limit
  const remaining = response.headers.get('x-ratelimit-remaining');
  const reset = response.headers.get('x-ratelimit-reset');
  
  if (remaining === '0') {
    const resetTime = new Date(reset * 1000);
    const waitTime = resetTime - new Date();
    console.log(`Rate limit exceeded. Waiting ${waitTime}ms...`);
    await new Promise(resolve => setTimeout(resolve, waitTime));
    return makeRequest(url);
  }
  
  return response.json();
}
```

### Batch Operations

```javascript
// Batch add labels
async function addLabels(owner, repo, issueNumber, labels) {
  return fetch(
    `https://api.github.com/repos/${owner}/${repo}/issues/${issueNumber}/labels`,
    {
      method: 'POST',
      headers: {
        Authorization: `token ${process.env.GITHUB_TOKEN}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ labels }),
    }
  );
}

// Batch close issues
async function closeIssues(owner, repo, issueNumbers) {
  const promises = issueNumbers.map(number =>
    fetch(
      `https://api.github.com/repos/${owner}/${repo}/issues/${number}`,
      {
        method: 'PATCH',
        headers: {
          Authorization: `token ${process.env.GITHUB_TOKEN}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ state: 'closed' }),
      }
    )
  );
  
  return Promise.all(promises);
}
```

## GraphQL API

### Basic Queries

```graphql
query {
  repository(owner: "your-org", name: "your-repo") {
    issues(first: 10, states: OPEN) {
      edges {
        node {
          title
          url
          createdAt
          author {
            login
          }
          labels(first: 5) {
            edges {
              node {
                name
              }
            }
          }
        }
      }
    }
  }
}
```

### Mutations

```graphql
mutation {
  addComment(input: {
    subjectId: "I_xxx",
    body: "Thank you for the report!"
  }) {
    commentEdge {
      node {
        body
        createdAt
      }
    }
  }
}
```

### Using JavaScript

```javascript
async function graphqlQuery(query, variables = {}) {
  const response = await fetch('https://api.github.com/graphql', {
    method: 'POST',
    headers: {
      Authorization: `bearer ${process.env.GITHUB_TOKEN}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ query, variables }),
  });
  
  return response.json();
}

// Example usage
const query = `
  query ($owner: String!, $name: String!) {
    repository(owner: $owner, name: $name) {
      stargazerCount
      forkCount
      description
    }
  }
`;

const result = await graphqlQuery(query, {
  owner: 'your-org',
  name: 'your-repo',
});

console.log(result.data.repository);
```

## GitHub CLI API

```bash
# REST API
gh api repos/your-org/your-repo/issues --paginate

# GraphQL API
gh api graphql -f query='
  query {
    viewer {
      login
      repositories(first: 10) {
        nodes {
          name
        }
      }
    }
  }
'

# Create issue
gh api repos/your-org/your-repo/issues \
  --method POST \
  -f title="Bug report" \
  -f body="Description of the bug" \
  -f labels='["bug","urgent"]'
```

## Webhooks

### Creating Webhooks

```javascript
const crypto = require('crypto');

// Verify webhook signature
function verifyWebhook(payload, signature, secret) {
  const hmac = crypto.createHmac('sha256', secret);
  const digest = hmac.update(payload).digest('hex');
  return crypto.timingSafeEqual(
    Buffer.from(signature),
    Buffer.from(`sha256=${digest}`)
  );
}

// Handle webhook
app.post('/webhook', (req, res) => {
  const signature = req.headers['x-hub-signature-256'];
  
  if (!verifyWebhook(JSON.stringify(req.body), signature, process.env.WEBHOOK_SECRET)) {
    return res.status(401).send('Invalid signature');
  }
  
  const event = req.headers['x-github-event'];
  const payload = req.body;
  
  switch (event) {
    case 'push':
      handlePush(payload);
      break;
    case 'pull_request':
      handlePullRequest(payload);
      break;
    case 'issues':
      handleIssues(payload);
      break;
  }
  
  res.status(200).send('OK');
});
```

### GitHub Action Receiving Webhooks

```yaml
# .github/workflows/webhook.yml
name: Webhook Handler

on:
  repository_dispatch:
    types: [custom-event]

jobs:
  handle:
    runs-on: ubuntu-latest
    steps:
    - name: Handle webhook
      run: |
        echo "Event type: ${{ github.event.client_payload.event_type }}"
        echo "Data: ${{ github.event.client_payload.data }}"
```

## Best Practices

1. **Use GraphQL**: Reduce API calls
2. **Handle Rate Limits**: Implement retry and waiting mechanisms
3. **Verify Webhooks**: Ensure requests come from GitHub
4. **Use GitHub CLI**: Simplify API calls
5. **Cache Responses**: Reduce unnecessary API calls

## Related Resources

- [REST API Documentation](https://docs.github.com/en/rest)
- [GraphQL API Documentation](https://docs.github.com/en/graphql)
- [Webhooks Documentation](https://docs.github.com/en/webhooks)

---

**Previous: [Feature Flags](W20-feature-flags.md) | Next: [Open Source Project Commercialization](W22-open-source-business.md)**

---

<!-- side-nav -->
**Previous**: [Feature Flags](W20-feature-flags.md) · **Next**: [Open Source Project Commercialization](W22-open-source-business.md) · [Back to main README](../README.md)
