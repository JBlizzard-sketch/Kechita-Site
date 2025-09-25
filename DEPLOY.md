# Deployment Checklist (Netlify + GitHub via Termux)

## Checklist
- [x] All pages validated (tests passed)
- [x] Tailwind CSS via CDN is loading
- [x] Remote Unsplash images resolve
- [x] Netlify form present and working
- [x] sitemap.xml and robots.txt included
- [x] Privacy page present

## Termux-ready Git Commands
```bash
# Inside Termux
pkg install git -y
git init
git config --global user.email "you@example.com"
git config --global user.name "Your Name"

git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git add .
git commit -m "Initial deploy"
git push -u origin master
```

## Netlify Deployment
1. Log into Netlify and click **New Site from Git**.
2. Connect your GitHub account and select the repo.
3. Build settings:
   - Build command: (leave blank, static site)
   - Publish directory: `/` (root)
4. Deploy site. Confirm form submissions in Netlify dashboard.

---
