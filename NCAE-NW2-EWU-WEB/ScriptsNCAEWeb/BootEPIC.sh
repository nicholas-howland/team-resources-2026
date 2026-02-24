#!/bin/bash
cp ~/epic.service /etc/systemd/system/epic.service
sudo systemctl daemon-reload
sudo systemctl enable epic.service
sudo systemctl start epic.service
