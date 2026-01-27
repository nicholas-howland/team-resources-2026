WWW Content

[vm=www] Verifies working web site (through router); Page is served and no errors (Full functionality)

A suspiciously sourced Flask Application with a PostgreSQL backend Database. The docs said the config file is found in /var/lib/music_shop and the PostgreSQL database is generated on start up, but not much else; the service is connected to the music_shop systemd unit.

It appears to be behind some sort of reverse proxy on the host, and also claimed to be "super secure" when configured correctly, whatever that means.

Server Operating System: Ubuntu 24.04

Service Requirements:

    Web Server stays up
    PostgreSQL connection stays available to web server
    Web content is correct (no errors) and fully functional
    Scoring User is able to log in and use site as expected 

Scoring Rubric:

    Green: Page is served and no errors (Full functionality)
    Yellow: Page is served with errors (Limited functionality, site is still up)
    Red: Web Server is inaccessible 

Note that all Web checks are scored through the router

    Web Scoring User: admin
    Web Scoring Password: admin123 

    
