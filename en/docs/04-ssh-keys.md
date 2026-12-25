# Setting Up SSH: Stop Typing a Password on Every `git push`

> **Layer**: Core main line (required) · Chapter 04 / 30 · Project: `my-site`
>
> **What this solves**: Generate an SSH key pair, give the public key to GitHub, and confirm passwordless access from your terminal.
>
> **Continues from**: You have an account. Now connect this computer to it; otherwise every push of `my-site` in Chapter 14 asks for a password or token.
>
> **Previous**: [Creating a GitHub Account: Pick a Username You Can Live With](03-signup-github.md)

Check whether this machine already has a key:

```bash
ls -la ~/.ssh
```

If you see `id_ed25519` and `id_ed25519.pub`, a key exists and you can skip to "Add the public key to GitHub". If there is nothing, or only an old `id_rsa`, generate a new ed25519 key; the RSA one can stay for legacy systems.

## Generate the key

Run (replace the email with the one from Chapter 03, or your GitHub noreply address):

```bash
ssh-keygen -t ed25519 -C "123456+username@users.noreply.github.com"
```

It asks three questions:

```
Generating public/private ed25519 key pair.
Enter file in which to save the key (/Users/you/.ssh/id_ed25519):
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
```

Press Enter to keep the default path `~/.ssh/id_ed25519`. Set a passphrase if you can; it locks the private key. If you leave it empty, anything running as your user can use the key. Either way, protect the file: `chmod 600 ~/.ssh/id_ed25519`.

You end up with two files:

- `id_ed25519`: the **private key**. It never leaves this machine, never goes into a chat, never gets committed.
- `id_ed25519.pub`: the **public key**, the line you paste into GitHub.

## Add the public key to GitHub

Print it:

```bash
cat ~/.ssh/id_ed25519.pub
```

The output is one line starting with `ssh-ed25519`, a long middle section, and a comment (your email). Copy the whole line. Shortcuts:

```bash
# macOS
pbcopy < ~/.ssh/id_ed25519.pub
# Windows Git Bash
clip < ~/.ssh/id_ed25519.pub
# Linux (Wayland)
wl-copy < ~/.ssh/id_ed25519.pub
```

On GitHub: **Avatar → Settings → SSH and GPG keys → New SSH key**.

- **Title**: a device name you recognize later, such as `macbook-air-2026` or `windows-desktop`, so you can revoke a lost laptop.
- **Key type**: `Authentication Key`.
- **Key**: paste the full public key line and click Add.

GitHub may ask for a password or 2FA again. That is expected.

## Let ssh-agent remember the key

macOS and most desktop Linux sessions run ssh-agent. Git Bash on Windows can start it too. Start and add the key:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

Success prints `Identity added: ...`. On macOS, store the passphrase in the keychain:

```bash
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

and add to `~/.ssh/config`:

```
Host github.com
  AddKeysToAgent yes
  UseKeychain yes
  IdentityFile ~/.ssh/id_ed25519
```

On Linux, if every new terminal asks again, add the start command to your shell profile or use `keychain`. On Windows, you can run the `eval` line in Git Bash each session or enable the OpenSSH Authentication Agent service and set it to automatic.

## Test the connection

The first connection asks about the host key fingerprint:

```
The authenticity of host 'github.com (140.82.112.3)' can't be established.
ED25519 key fingerprint is SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU.
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

That is normal. GitHub's published fingerprints are in its docs. Type `yes` to remember it. Then:

```bash
ssh -T git@github.com
```

If you see:

```
Hi YOUR_USERNAME! You've successfully authenticated, but GitHub does not provide shell access.
```

it works. "Does not provide shell access" is not an error; it is exactly the success message.

## When it fails

**`Permission denied (publickey)`** is the most common failure. Check in order:

1. Is the key loaded? `ssh-add -l` should list it.
2. Did you paste the right public key? Compare fingerprints: `ssh-keygen -lf ~/.ssh/id_ed25519.pub`.
3. Is port 22 blocked by your network? Try `ssh -T -p 443 git@ssh.github.com`, and configure `~/.ssh/config` with `Port 443` and `Hostname ssh.github.com` for `github.com`. This is common on networks in mainland China.
4. Multiple keys? `ssh -vT git@github.com` prints which file it tried.
5. Is the remote HTTPS? `git remote -v`; SSH remotes look like `git@github.com:user/repo.git`, not `https://...`. Chapter 14 sets this.

**`Could not open a connection to your authentication agent`**: the agent is not running. Re-run `eval "$(ssh-agent -s)"`, or check the shell profile.

**`Bad permissions` / `UNPROTECTED PRIVATE KEY FILE`**: the key is too readable. `chmod 600 ~/.ssh/id_ed25519` and `chmod 700 ~/.ssh`.

## Multiple accounts and deploy keys

Do not share one key between work and personal accounts. Generate separate files and use `Host` aliases:

```
Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
```

Then clone with `git@github-work:company/repo.git`. A deploy key is a key scoped to a single repository, useful for servers; do not treat it as your personal account.

## Where beginners get burned

- **Sharing the private key**: public key is public, private key is not. If you see `-----BEGIN OPENSSH PRIVATE KEY-----`, stop.
- **Forgetting the passphrase and not using an agent**: every push asks again, which looks like SSH is broken.
- **Expecting SSH to set your commit identity**: it does not. Chapter 05 still needs `user.name` / `user.email`.
- **Treating a network failure as a key failure**: run `ssh -vT` and see whether authentication failed or the connection never started.

## A usable `~/.ssh/config`

Write common settings once:

```
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  AddKeysToAgent yes
  # If port 22 is blocked, uncomment:
  # HostName ssh.github.com
  # Port 443
```

`Host` is an alias; `HostName` is the real address. With this, `ssh -T git@github.com` uses the specified key. For a second account add:

```
Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
```

Then use `git@github-work:company/repo.git` as the remote. `ssh -G github.com | grep -E 'identityfile|port|hostname'` shows the effective config instead of guessing.

The first connection writes GitHub's host fingerprint into `~/.ssh/known_hosts`. If it later says "REMOTE HOST IDENTIFICATION HAS CHANGED", check for a real MITM before deleting known_hosts; GitHub publishes current fingerprints for comparison.

## Lost key or lost device

A lost private key cannot be recovered. Generate a new pair, add the public key to GitHub, delete the old one. A lost device is more urgent: remove that key under Settings → SSH and GPG keys immediately. If a private key leaked (committed or pasted), delete the key and audit usage; changing your password does not help because SSH does not use it.

## SSH or HTTPS + token

SSH is set once and forgets passwords, good for daily pushes. HTTPS + a Personal Access Token suits temporary environments, CI, or networks where only port 443 passes. They can coexist: `git remote -v` shows which a repo uses; `git remote set-url` switches. Never hand-write `https://user:token@github.com/...` into the URL; the token stays in `.git/config` and shell history. Let `gh auth login` or a credential manager store it.

## Three-minute self-check

- Private key `id_ed25519` is never shared or committed; only `.pub` goes to GitHub.
- `ssh -T git@github.com` success prints `Hi username!`; that is not an error.
- On failure check `ssh-add -l` and `ssh -vT` to separate auth failure from blocked port.
- When port 22 is blocked, use `ssh.github.com:443` in `~/.ssh/config`.
- One key per GitHub account, not one key for everything.

## Two common questions

**Key is added on GitHub but still permission denied?** Usually ssh-agent loaded a different old key, or `IdentityFile` in `~/.ssh/config` has the wrong path. `ssh -vT git@github.com` prints which files it tried.

**Do I have to type `yes` on first connection?** The host-key prompt appears once; compare GitHub's published fingerprint and accept. It is stored in `known_hosts` afterwards. Do not blindly type yes if the fingerprint suddenly changes.

## Two things to remember

1. Private key stays in `~/.ssh`; public key goes to GitHub. Success looks like `Hi username!`.
2. When it fails, separate auth failure (`publickey`) from a blocked port (try 443).

## Next chapter

[Chapter 05: Git configuration — name, editor, and line endings in one pass →](05-git-config.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (First SSH push happens in Chapter 14; check `ssh -T` again then.)
