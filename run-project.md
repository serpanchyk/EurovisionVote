# Run And Deploy EuroVote 2026 Party

This project runs as one FastAPI server that serves:

- the SPA frontend
- the REST API
- the WebSocket endpoint

The app now uses one shared global voting session. Users only enter a display name and everyone sees the same live voting board, connected users, and real-time results.

## 1. Requirements

Install:

- `Python 3.12+`
- `uv`
- `Node.js`
- `npm`

## 2. Open the project folder

```bash
cd "/home/serpanok/Documents/4th semester/EurovisionVote"
```

## 3. Install frontend dependencies

This installs ESLint and the Sass compiler used to build SCSS into browser-ready CSS.

```bash
npm install
```

## 4. Install Python dependencies

```bash
uv sync
```

## 5. Build frontend styles

The project uses Sass with SCSS syntax. Edit source styles in:

```text
frontend/src/styles/main.scss
frontend/src/styles/_variables.scss
frontend/src/styles/_mixins.scss
frontend/src/styles/_components.scss
```

Compile SCSS into the CSS file loaded by `index.html`:

```bash
npm run build:css
```

During active styling work, you can keep Sass watching for changes in a separate terminal:

```bash
npm run watch:css
```

## 6. Start the app locally

```bash
uv run uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

Open:

```text
http://127.0.0.1:8000
```

For local development, the usual terminal setup is:

Terminal 1:

```bash
npm run watch:css
```

Terminal 2:

```bash
uv run uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```

Then open `http://127.0.0.1:8000`.

## 7. Use the app

1. Open the website.
2. Enter a display name.
3. Join the shared live session.
4. Vote from the main page.
5. Watch connected users and live results update automatically.

## 8. Lint check

```bash
npm run lint
```

## 9. AWS deployment

Recommended low-cost setup:

- `Amazon Lightsail` small Linux instance for predictable pricing
- or a small `EC2` instance if you prefer standard AWS networking controls

Architecture:

- one public Linux VM
- FastAPI serves frontend + API + WebSocket
- `uvicorn` runs on `127.0.0.1:8000`
- `nginx` listens on port `80` and proxies to FastAPI
- `systemd` keeps the app running after reboot
- no RDS
- no load balancer
- no API Gateway

## 10. Deploy on AWS Linux server

The steps below are written for `Amazon Linux 2023`, which is the most direct fit for AWS EC2. They also work conceptually for Lightsail, but package commands there are usually Ubuntu-based instead.

### 10.1 Copy the project

Copy the repository to the server, for example to:

```text
/srv/eurovote
```

### 10.2 Create an AWS instance

Recommended choices:

- `EC2 t3.micro` or `t2.micro` if your account still has free-tier eligibility
- `Lightsail` smallest Linux plan if you want fixed monthly pricing

Minimum inbound rules:

- TCP `22` for SSH
- TCP `80` for HTTP
- TCP `443` for HTTPS if you add TLS later

### 10.3 Install packages on Amazon Linux 2023

```bash
sudo dnf update -y
sudo dnf install -y python3 python3-pip nginx git nodejs npm
```

Install `uv` and confirm it is available:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
sudo install -m 755 "$HOME/.local/bin/uv" /usr/local/bin/uv
uv --version
```

### 10.4 Create a dedicated app user and project directory

```bash
sudo useradd --system --create-home --home-dir /srv/eurovote eurovote
sudo mkdir -p /srv/eurovote
sudo chown -R "$USER":eurovote /srv/eurovote
```

Copy the project into `/srv/eurovote`, then fix ownership for the runtime user:

```bash
sudo chown -R eurovote:eurovote /srv/eurovote
```

### 10.5 Install app dependencies

```bash
cd /srv/eurovote
npm install
npm run build:css
sudo -u eurovote /usr/local/bin/uv sync
```

The service itself does not depend on a home-directory `uv` path. It runs the project-local virtual environment at `/srv/eurovote/.venv`.

### 10.6 Create the systemd service

Copy [deployment/eurovote.service](/home/serpanok/Documents/4th semester/EurovisionVote/deployment/eurovote.service) to:

```text
/etc/systemd/system/eurovote.service
```

Then run:

```bash
sudo systemctl daemon-reload
sudo systemctl enable eurovote
sudo systemctl start eurovote
sudo systemctl status eurovote
```

### 10.7 Configure nginx

Copy [deployment/nginx-eurovote.conf](/home/serpanok/Documents/4th semester/EurovisionVote/deployment/nginx-eurovote.conf) to:

```text
/etc/nginx/conf.d/eurovote.conf
```

Then test and reload nginx:

```bash
sudo nginx -t
sudo systemctl reload nginx
```

Do not expose port `8000` publicly when using `nginx`.

## 11. Public URL

After deployment, users open the same public server URL:

```text
http://SERVER_PUBLIC_IP
```

or your domain name if one is attached.

## 12. Update the app after changes

```bash
cd /srv/eurovote
git pull
npm install
npm run build:css
sudo -u eurovote /usr/local/bin/uv sync
sudo systemctl restart eurovote
```

## 13. Logs and troubleshooting

Check app logs:

```bash
sudo journalctl -u eurovote -n 100 --no-pager
```

Follow live logs:

```bash
sudo journalctl -u eurovote -f
```

Check nginx:

```bash
sudo systemctl status nginx
sudo nginx -t
```

If users cannot connect:

1. Confirm the app service is running:

```bash
sudo systemctl status eurovote
```

2. Confirm nginx is running:

```bash
sudo systemctl status nginx
```

3. Confirm the instance firewall or AWS security group allows port `80`.
4. Confirm users open the server public IP or domain, not `localhost`.

## 14. Data note

Session and user data are stored locally on the server in:

```text
backend/app/data/eurovote.db
```

That means the shared session survives process restarts on the same instance, but the data is still single-server local state.
