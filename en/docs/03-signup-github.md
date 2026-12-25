# Creating a GitHub Account: Pick a Username You Can Live With

> **Layer**: Core main line (required) · Chapter 03 / 30 · Project: `my-site`
>
> **What this solves**: Register, verify your email, turn on two-factor authentication, and connect your local Git identity to the account.
>
> **Continues from**: Git is installed. Now you need an account before `my-site` can have a remote home.
>
> **Previous**: [Installing Git: One Chapter for All Three Systems](02-install-git.md)

Open [github.com/signup](https://github.com/signup). The form asks for little: email, password, username. The trouble comes afterwards — many people close the page and get stuck in Chapter 04 or 14 when SSH or push asks for verification.

## Choosing a username

Your username appears in every repository URL as `github.com/<username>` and is often the first thing people see. It cannot be reclaimed once taken, and changing it later breaks old links. Think before typing:

- **No Chinese characters or spaces**: letters, digits, and hyphens only, up to 39 characters. Put a Chinese display name in the profile Name field instead.
- **No sensitive data**: no birth date, phone number, or student ID.
- **Use something stable**: `zhang-san` is easier to remember than `zhangsan_1988`. If you want anonymity, pick a neutral English ID, not `abc123` that you will forget in three months.

If GitHub says "Username is not available", try a variation. If it says "Too many attempts", wait a bit or switch networks rather than hammering the button.

## Verify email and pick a plan

GitHub sends a verification email. Check spam if it does not arrive; otherwise click "Resend verification email" in settings. Some features stay limited until the address is verified, including password recovery, so do not postpone this.

Then choose a plan. For individual learning, choose **Free**:

- unlimited public repositories;
- unlimited private repositories;
- 2,000 Actions minutes per month and 500 MB Packages storage for private repos on the free plan;
- Actions minutes on public repositories are not billed (subject to fair-use and concurrency limits).

Students can apply for the [GitHub Student Developer Pack](https://education.github.com/) with a school email or proof of enrollment. It includes Copilot, a domain, and cloud credits. Approval takes a few days and does not block the main line.

## Two-factor authentication: turn it on now

GitHub has progressively required 2FA for accounts that contribute code. Do not wait until you are blocked in the middle of a push. Path:

**Avatar → Settings → Password and authentication → Two-factor authentication**

Use a TOTP app (1Password, Bitwarden, Google Authenticator, Microsoft Authenticator). Scan the QR code, enter the six-digit code, and save the **recovery codes** offline — printed, in a password manager, or an encrypted note. **Do not store them only on the same phone.** If the phone disappears, those codes are your only way back in.

On a Mac you can also register a security key or passkey. Even then, keep TOTP as a fallback; do not bind your only factor to one device.

## Profile: give the Chapter 14 repository an owner

Spend three minutes after signing up:

1. **Settings → Public profile**: add a Name (Chinese is fine), a one-line Bio, and an avatar. When `my-site` goes public in Chapter 14, visitors can see who owns it.
2. **Settings → Emails**: verify the address and enable "Keep my email addresses private". That gives you `ID+username@users.noreply.github.com`, which Chapter 05 uses for `user.email` so your real address stays out of public commits.
3. **Settings → Notifications**: while learning, choose "Participating, @mentions and assigned" for email notifications and turn off the rest. Otherwise every watched open source repo floods your inbox.

Also look at the avatar menu: Your profile, Your repositories, Your stars, Settings, Sign out. You will use it often.

## Account identity vs. Git identity

These are two different things. Your GitHub account is your **online identity**; `user.name` and `user.email` in local Git are the **author line written into commits**. They are not linked automatically. If the email is wrong, GitHub shows an unattributed commit with no avatar and it does not count toward your contribution graph. Chapter 05 configures both values.

Pushing to GitHub uses an SSH key or an HTTPS token, not your account password. Chapter 04 sets up SSH; Chapter 14 verifies the connection on your first push.

## Where beginners get burned

- **Picking a throwaway username and renaming later**: old repo URLs redirect, but existing clones keep the old remote and need `git remote set-url`.
- **Enabling 2FA without saving recovery codes**: losing the phone means waiting on GitHub Support.
- **Committing with your real email to public repos**: spam follows. Use the GitHub noreply address.
- **Checking "Remember me" on a shared computer**: revoke that session under Settings → Sessions when you finish.
- **Clicking "Please verify your email" links from unknown mail**: resend from GitHub settings; do not trust buttons in random email.

## New phone, username changes, and account recovery

**New phone**: with TOTP enabled, migrate the authenticator or bind the new device before deleting the old one. Keep recovery codes nearby. GitHub allows multiple TOTP devices, so add the new one first.

**Changing username**: Settings → Account → Change username. Old repository URLs 301-redirect, but existing clones keep the old remote and need `git remote set-url`. Update any hardcoded username in READMEs or CI too. Pick carefully while learning; avoid frequent renames.

**Locked out**: check the email still receives mail and reset the password. If 2FA is lost, use a recovery code, then regenerate in Settings → Password and authentication. With neither, GitHub Support manual verification takes a while.

**Deleting the account**: Settings → Account → Delete account. Transfer or delete repositories first; confirm no active Actions Secrets or Pages sites remain. GitHub asks for username and email confirmation.

## Enterprise accounts and SSO

If your company uses GitHub Enterprise Cloud, your account may belong to an organization and sign in through SSO. When the SSO session expires, `git push` suddenly asks for authentication again; that is not a broken key. Sign in to SSO in the browser and, if needed, click "Configure SSO" next to the SSH key to authorize the organization. Keep personal and work accounts separate so company code does not live under a personal name and personal repos survive job changes.

## Two things to remember

1. Your username is a long-lived address; verify email and enable 2FA on day one.
2. GitHub identity and local `user.name` / `user.email` are separate; Chapter 05 sets the second.

## Next chapter

[Chapter 04: Generate an SSH key so pushes do not ask for a password →](04-ssh-keys.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (With an account you can create an empty practice repo to explore the UI; the main repo comes in Chapter 14.)
