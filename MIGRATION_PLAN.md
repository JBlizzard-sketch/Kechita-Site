# Migration Plan: Dynamic Backend

Current site: static (HTML + TailwindCSS).

## Phase 1 (Now)
- Static deploy on Netlify
- Netlify Forms for loan applications

## Phase 2 (Near-term)
- Add Netlify Functions or Supabase for dynamic loan handling
- Store applications in Supabase/Postgres
- Use serverless functions for SMS/email notifications

## Phase 3 (Future)
- Full dashboard for users (loan status, repayments)
- Authentication (Supabase Auth)
- Admin panel for loan approvals

## Tools Suggested
- Supabase (free tier)
- Render (backend APIs)
- Netlify Functions (glue code)
