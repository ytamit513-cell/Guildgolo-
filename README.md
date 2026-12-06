# OXY PANEL — OXY-PANEL-2026

Secure starter control panel for an **authorized, user-owned workload**. This package intentionally does not include the opaque game automation from the supplied archive, nor its account/token data.

## Features
- Admin login using `ADMIN_PASSWORD` environment variable
- Start/stop a placeholder worker process
- Live log polling
- Responsive dark rainbow UI
- Render Blueprint deployment

## Deploy
1. Extract this ZIP and push its contents to a private GitHub repository.
2. In Render, create a Blueprint from the repository.
3. Set a strong `ADMIN_PASSWORD` in Render Environment.
4. Deploy and open the service URL.

Never commit passwords, session secrets, game accounts, or private tokens. Render free filesystems are ephemeral; this starter does not persist account records. Render API credentials are not required for deploying this service through Blueprint. If adding Render API actions, store the API key as a Render secret and limit its permissions.

## Local / Termux
`pip install -r requirements.txt`, set `ADMIN_PASSWORD` and `SESSION_SECRET`, then `python server.py`.

The worker is only a harmless heartbeat placeholder. Replace it only with software you own and are authorized to run.
