#!/bin/bash
apt update
apt install python3-certbot-nginx -y
read -p "Team num: " TEAM_NUMBER
DOMAIN="team${TEAM_NUMBER}.ncaecybergames.org"

certbot --nginx --server https://ca.ncaecybergames.org/acme/acme/directory -d "$DOMAIN" --non-interactive --agree-tos -m "admin@$DOMAIN"
sudo certbot --nginx --server https://ca.ncaecybergames.org/acme/acme/directory --no-random-sleep-on-renew --deploy-hook "systemctl reload nginx"
#echo "0 0,12 * * * root /usr/bin/certbot renew --quiet" | sudo tee -a /etc/crontab > /dev/null
#if cron or systemd timer isn't set from no random sleep on renew
serverSET="
server {
    listen 80;
    server_name $DOMAIN;

    location / {
        proxy_pass http://127.0.0.1:8080;
    }
}

server {
    listen 443 ssl;
    server_name $DOMAIN;

    ssl_certificate /etc/letsencrypt/live/$DOMAIN/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/$DOMAIN/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:8080;
    }
}
"

echo "$serverSET" > /etc/nginx/sites-available/epic-escape


ln -sf /etc/nginx/sites-available/epic-escape /etc/nginx/sites-enabled/

nginx -t && systemctl reload nginx


