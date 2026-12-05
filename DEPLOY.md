# Deployment — brightharmonics.com

Everything is prepared; two things need a human with account access:

1. Netlify needs to be connected to the GitHub repository (one click, authenticated as the repo owner).
2. Namecheap needs two DNS records changed.

The rest of the DNS stays untouched so `management@brightharmonics.com` keeps working.

---

## 1. Netlify (hosting)

The site is static. Repository: `https://github.com/billyballo824/bright-harmonics-web` (private).

1. Go to <https://app.netlify.com/start> and sign in **with GitHub**.
2. Choose **Import an existing project → GitHub**, authorise Netlify if asked, pick
   `bright-harmonics-web`.
3. Settings:
   - **Build command:** leave empty
   - **Publish directory:** `dist`
   - Branch: `master`
4. **Deploy site.**

`netlify.toml` in the repository already sets the publish directory and security
headers, so the defaults are fine.

Netlify assigns a random name such as `cheerful-pastry-1a2b3c.netlify.app`.
Rename it under **Site configuration → Site details → Change site name** to
`bright-harmonics` so the address becomes
`https://bright-harmonics.netlify.app`.

### Contact form

After the first successful deploy: **Site configuration → Forms → Form
notifications → Add notification → Email notification**, recipient
`management@brightharmonics.com`. The form (`name="contact"`) is detected
automatically from the HTML.

---

## 2. Namecheap (DNS)

Domain list → `brightharmonics.com` → **Manage** → **Advanced DNS**.

### Delete

| Type | Host | Value |
| --- | --- | --- |
| A Record | `@` | `192.64.119.239` (parking page) |
| CNAME Record | `www` | `parkingpage.namecheap.com.` |

### Add

| Type | Host | Value | TTL |
| --- | --- | --- | --- |
| A Record | `@` | `75.2.60.5` | Automatic |
| CNAME Record | `www` | `bright-harmonics.netlify.app.` | Automatic |

**Do not touch** the `MX` records (`mx1/mx2.privateemail.com`) or the `TXT` SPF
record (`v=spf1 include:spf.privateemail.com ~all`) — those keep the mailbox and
outgoing mail alive. Deleting them breaks email.

### In Netlify

**Domain management → Add a domain** → `brightharmonics.com`, then add
`www.brightharmonics.com` as an alias. Netlify issues the HTTPS certificate
automatically once DNS resolves (usually a few minutes, up to a few hours).

Set the primary domain to the version you prefer (`brightharmonics.com` without
`www` is recommended) and let Netlify redirect the other one.

---

## 3. After launch

- Fill in the highlighted placeholders in `/impressum/` and `/datenschutz/`
  (street, postcode, city, VAT ID if applicable). They are marked with
  `class="todo"` in `web/render.py`.
- Confirm the legal form: the current text assumes a joint project of two
  private individuals (GbR). If a company or tax number exists, adjust it.
- Submit `https://brightharmonics.com/sitemap.xml` in Google Search Console.
- Check the Instagram link and the email address once more.

## Updating the site

Content lives in `web/content.py`. After editing:

```bash
python build.py     # regenerates dist/
git add -A
git commit -m "Update content"
git push
```

Netlify rebuilds nothing (no build command) and simply publishes the new
`dist/` — so `dist/` must be committed. Alternatively, upload `dist/` manually
under **Deploys → Drag and drop**.

## Alternative: no GitHub

If connecting GitHub is inconvenient, `dist/` can be dragged onto
<https://app.netlify.com/drop> — but then every update means a manual upload.
