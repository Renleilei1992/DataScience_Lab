# Architecture

Learner workspace: labs/ (Python, SQL, notebooks), datasets/ (licensed data), tests/ (validation).
Maintainer workspace: web/ (React, TypeScript, Vite), docs/ (durable project context).
Initially Python runs locally. Later, validated JSON outputs can be copied into web/public/results/ and published. The static site does not execute arbitrary Python, access a private database or provide authentication.

## UI direction
Light academic editorial style: white and pale blue surfaces, blue accents, serif headings and simple vector illustrations. Prioritize the next actionable lab and one interactive experiment. Keep future content clearly labeled and avoid fake progress or unnecessary controls. Frontend remains maintainer-owned.

## Data contract
Each published result must include schema_version (1), lab_id, dataset, provenance (demo or learner), and metrics or rows. Validate shape and numeric values before publishing. Only public or synthetic data. No result means display an explicit pending state.

## Cloudflare Workers deployment
Connect this GitHub repository in Workers & Pages, select main as production branch, set root directory to web, build command npm run build, deploy command npx wrangler deploy. Dependency installation must run first (npm install until a lockfile is generated). Static assets are configured in web/wrangler.jsonc. Owner confirmed initial website accessible at https://datascience-lab.ly-studio.workers.dev/. Automatic deployment of subsequent commits remains to be verified.
