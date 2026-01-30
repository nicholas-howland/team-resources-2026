# Postgres Access
[vm=db] SQL scoring user is able to connect, authenticate, read and write data

tion:

Data storage server used to power the web application.

The database is initialized from our web application, as long as the `bill_kaplan` user has access to the database `db`.

The data is synced to the QA department via an automated task that reads PostgreSQL directly.

The QA Department occasionally writes data back to the database as well.

**Server Operating System**: [Ubuntu 24.04](https://ubuntu.com)

Service Requirements:

- The PostgreSQL Scoring user is able to log into PostgreSQL
- The PostgreSQL Scoring user can Read data
- The PostgreSQL Scoring user can Write data

Scoring Rubric:

- Green: PostgreSQL scoring user is able to connect, authenticate, read and write data
- Yellow: PostgreSQL is accessible, but the scoring user is unable to authenticate or read/write data
- Red: PostgreSQL is inaccessible

**The PostgreSQL services are scored from the internal team network, using the internal IP address of `192.168.<T>.7`.**

- PostgreSQL scoring user: `bill_kaplan`
- PostgreSQL scoring password: `b1ackjack!`
- PostgreSQL Scoring user can login, read and write to the database `db`
- PostgreSQL Scoring user can login, read and write to the table `users`
