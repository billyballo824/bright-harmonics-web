# Deployment — brightharmonics.com

Hosting: **GitHub Pages** (free, HTTPS, no cookies, no build minutes).
Repository: `https://github.com/billyballo824/bright-harmonics-web`.
Deployment is automatic: every push to `master` publishes `dist/` via
`.github/workflows/pages.yml`.

---

## 1. One-time setup

### Make the repository public

GitHub Pages on a free plan requires a public repository.

```bash
gh repo edit billyballo824/bright-harmonics-web --visibility public --accept-visibility-change-consequences
```

(or: repository → Settings → General → Danger Zone → Change visibility)

### Enable Pages

Repository → **Settings → Pages → Build and deployment**:

- **Source:** `GitHub Actions`

That's all — the workflow in `.github/workflows/pages.yml` takes over. The first
run starts on the next push (or via **Actions → Deploy site → Run workflow**).

All links in the site are absolute (`/galerie/`), so the temporary project URL
`https://billyballo824.github.io/bright-harmonics-web/` will look broken. The
site becomes fully usable the moment the custom domain resolves — that is the
next step.

### Form key (Web3Forms)

1. Go to <https://web3forms.com>, enter `management@brightharmonics.com`,
   submit, and confirm the email you receive.
2. Copy the **Access Key**.
3. Paste it into `web/content.py`:

   ```python
   WEB3FORMS_KEY = "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
   ```

4. `python build.py --fast`, then commit and push.

Without a key the form shows a friendly error and points visitors to the email
address and phone number, so nothing is lost while the key is missing.

---

## 2. Domain (Namecheap)

Domain list → `brightharmonics.com` → **Manage** → **Advanced DNS**.

### Delete

| Type | Host | Value |
| --- | --- | --- |
| A Record | `@` | `192.64.119.239` (parking page) |
| CNAME Record | `www` | `parkingpage.namecheap.com.` |

### Add — GitHub Pages

| Type | Host | Value | TTL |
| --- | --- | --- | --- |
| A Record | `@` | `185.199.108.153` | Automatic |
| A Record | `@` | `185.199.109.153` | Automatic |
| A Record | `@` | `185.199.110.153` | Automatic |
| A Record | `@` | `185.199.111.153` | Automatic |
| CNAME Record | `www` | `billyballo824.github.io.` | Automatic |

**Do not touch** the `MX` records (`mx1/mx2.privateemail.com`) or the `TXT` SPF
record (`v=spf1 include:spf.privateemail.com ~all`). Those keep
`management@brightharmonics.com` alive. Deleting them breaks email.

### Tell GitHub about the domain

Repository → **Settings → Pages → Custom domain** → `brightharmonics.com` →
**Save**. The `dist/CNAME` file already contains the domain, so this is just the
UI confirmation.

Wait for the DNS check to pass (minutes to a few hours), then tick
**Enforce HTTPS**. GitHub issues the certificate automatically.

---

## 3. After launch

- Submit `https://brightharmonics.com/sitemap.xml` in Google Search Console.
- Check the Instagram link, email and phone number once more.
- The Impressum is filled in (Stammannstraße 32, 22303 Hamburg, tax number
  43/054/06029). If a VAT ID or a company form is added later, extend the page.

## Updating the site

Content lives in `web/content.py`. After editing:

```bash
python build.py          # rebuilds dist/ (photos, video, audio, HTML)
git add -A
git commit -m "Update content"
git push                 # GitHub Actions deploys in ~1 minute
```

`dist/` must be committed — GitHub Pages publishes the repository as-is.

## Notes

- GitHub Pages cannot set custom response headers. `dist/_headers` is kept only
  as documentation; caching is controlled by GitHub (roughly 10 minutes for
  HTML, longer for assets). If per-file caching ever matters, a CDN in front of
  the domain is the only lever.
- No server-side code runs, so the form, the `mailto:` links and the media
  players are the only interactive parts.
