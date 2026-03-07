python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
sudo -u postgres psql
drop database if exists db;
drop user if exists root;
create user root with password 'root' superuser;
create database db owner root;
\q


cat .env

direct run
sudo ./venv/bin/python3 main.py
database interaction
PGPASSWORD=root psql -h localhost -U root -d db
