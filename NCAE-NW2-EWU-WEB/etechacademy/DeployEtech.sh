#!/bin/bash

apt update
apt install python3-certbot-nginx firejail -y

read -p "Team num: " TEAM_NUMBER
DOMAIN="team${TEAM_NUMBER}.ncaecybergames.org"

certbot --nginx --server https://ca.ncaecybergames.org/acme/acme/directory -d "$DOMAIN" --non-interactive --agree-tos -m "admin@$DOMAIN"
sudo certbot --nginx --server https://ca.ncaecybergames.org/acme/acme/directory --no-random-sleep-on-renew --deploy-hook "systemctl reload nginx"
serverSET="
server {
    listen 80;
    server_name $DOMAIN;
    location / {
        proxy_pass http://127.0.0.1:5000;
    }
}
server {
    listen 443 ssl;
    server_name $DOMAIN;
    ssl_certificate /etc/letsencrypt/live/$DOMAIN/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/$DOMAIN/privkey.pem;
    location / {
        proxy_pass http://127.0.0.1:5000;
    }
}
"
echo "$serverSET" > /etc/nginx/sites-available/etechacademy
ln -sf /etc/nginx/sites-available/etechacademy /etc/nginx/sites-enabled/
nginx -t && systemctl reload nginx
cp etech.service /etc/systemd/system/etech.service
sudo systemctl daemon-reload
sudo systemctl enable etech.service
sudo systemctl start etech.service
