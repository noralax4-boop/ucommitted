# Website hosting best practices for UCommitted

A checklist for keeping ucommitted.shop fast, safe and easy to find. Items marked ✅ are already done.

## Speed

- ✅ **Keep images out of the HTML.** Images live in `assets/` as separate files. Never paste images into the page as base64 text, because that makes the page download everything before it can show anything.
- ✅ **Let browsers cache images.** Files in `assets/` are cached for a year (`vercel.json`). Each file is named after its contents, so a changed image gets a new name and visitors never see a stale copy.
- ✅ **Load what's on screen first.** The logo and hero sticker are preloaded. Images further down the page and in other tabs load only when needed (`loading="lazy"`).
- ✅ **Use modern image formats.** Use WebP (or AVIF) instead of PNG or JPEG.
- **Size images for the screen.** A sticker shown 300px wide doesn't need a 2000px photo. About twice the display size is enough for sharp phone screens.
- **Compress before uploading.** Run new photos through a tool like squoosh.app at about 80% quality.
- **Keep videos short and small.** Under 1 MB when you can. Host long videos on YouTube or Instagram and link to them.
- **Test speed regularly.** Run pagespeed.web.dev on ucommitted.shop after big changes. Aim for 90+ on mobile.

## Hosting and deploys

- ✅ **Use a CDN host.** Vercel serves the site from servers near each visitor, with HTTPS included.
- **Connect GitHub to Vercel.** Then every push to `main` deploys automatically, and every other branch gets a private preview link to check first.
- **Preview before production.** Check changes on a preview link, then ship to the real site.
- **Know how to undo.** In the Vercel dashboard, Deployments → pick an older deployment → "Promote to Production" (or `vercel rollback`) restores it in seconds.
- **Keep secrets out of the repo.** Files like `.env.local` hold access tokens. They are in `.gitignore` and `.vercelignore` so they are never committed or uploaded.

## Domain

- ✅ **Custom domain with HTTPS.** ucommitted.shop points to Vercel and has a certificate.
- **Add `www` too.** Add the `www` CNAME record at Namecheap so both addresses work.
- **Turn on auto-renew.** If the domain lapses, someone else can buy it. Keep the registrar account's email current and turn on two-factor login.
- **Protect your accounts.** Turn on two-factor authentication for Vercel, GitHub, Namecheap and Instagram.

## Being found (SEO) and sharing

- ✅ **Title and description.** Search engines show these in results.
- ✅ **Share previews.** Open Graph tags give links a title, description and image when shared in texts and on social media.
- ✅ **Favicon.** The tab icon and the iPhone home-screen icon.
- **Register with Google Search Console.** Verify ucommitted.shop at search.google.com/search-console to see how people find you and catch problems.
- **Use descriptive alt text** on every product photo, such as "Syracuse Otto bedazzled sticker", for accessibility and image search.
- **Link from Instagram.** Put ucommitted.shop in your Instagram bio.

## Legal (added December 2026)

- ✅ **Privacy Policy** (`/privacy`) and **Terms of Sale** (`/terms`, covering shipping, returns, refunds and the 30-day shipping rule) are linked in the footer and the cart. Review them, and update them if anything about how you take orders or payment changes.
- ✅ **Not-affiliated notice** in the footer and terms.
- ✅ **Choking-hazard notice** on the Sizes page, in the cart and in the terms. Put the same warning on package labels: "WARNING: CHOKING HAZARD. Small parts. Not for children under 3. Not a toy."
- **College logos need a license.** Most products copy official university logos and mascots. A disclaimer does not make that allowed. Talk to an IP lawyer, and look at CLC (clc.com) or individual schools' crafter licenses, or switch to original designs.
- **Payments:** Zelle to a personal number has no buyer protection. Move to Square, Stripe or Shopify when you can.
- **Business basics:** register a DBA or LLC, get a sales tax permit for your state, and keep a separate business bank account.

## Reliability and trust

- ✅ **Security headers** are set in `vercel.json`. They stop other sites from framing yours, tell browsers to always use HTTPS, and block any script except the site's own (Content-Security-Policy).
- **After editing the page's script, run `python3 scripts/update-csp.py` before deploying.** The security policy only allows the exact current script; if you skip this, the site's buttons stop working.
- **Turn on Vercel Web Analytics** (Project → Analytics) to see visitors without cookie banners.
- **Check the site on a real phone** after each change. Most visitors will be on mobile.
