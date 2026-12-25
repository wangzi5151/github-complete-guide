# Stage Guide: Accounts and Account Security

> **Layer**: Reference (lookup) · stage overview, not part of the numbered main line
>
> **How to read**: use this as a post-signup checklist; operations are in [Chapter 03](03-signup-github.md) and [Chapter 04](04-ssh-keys.md).

Signing up is where people often stop and run: unverified email, no 2FA, throwaway username, real email in commits. None fails immediately, but all surface at the first push, password recovery, or contribution graph.

## Ten-minute post-signup checklist

- [ ] Email verified (Settings → Emails shows Verified).
- [ ] Username stable, memorable, free of private data.
- [ ] 2FA enabled (TOTP or passkey) and recovery codes stored offline.
- [ ] Avatar and Bio filled in so repository authorship is not blank.
- [ ] "Keep my email addresses private" enabled; note the `ID+username@users.noreply.github.com` address.
- [ ] Notifications limited to mentions/assigned so open source watches do not flood you.

## Account identity is not Git identity

Your GitHub account is online identity; `user.name` / `user.email` in local Git are the author written into commits. They do not link automatically. Wrong email creates avatar-less commits that do not count toward contributions. Fix in [Chapter 05](05-git-config.md).

## Security baseline

- No tokens or private keys in chat, issues, or screenshots.
- On shared computers, revoke the session under Settings → Sessions.
- Private key stays in `~/.ssh`; only the public key goes to GitHub. See [Chapter 04](04-ssh-keys.md).
- Full security setup (Secret Scanning, PAT scopes) is in [Chapter 28](28-security-permissions.md).

---

<!-- stage-nav -->
**Previous**: [Stage Guide: Installing Git and Initial Setup](00-git-installation-guide.md) · **Next**: [Stage Guide: Git Command Map](00-git-basics-guide.md) · [Back to main README](../README.md)
