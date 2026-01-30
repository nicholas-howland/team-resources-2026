
# DNS INT FWD

*Ripped from here:*https://score.vce1.ncaecybergames.org/scoring/checks/fb4e73bc-6ac7-4cc4-8023-d20d05e251e8


[vm=dns] Host names resolved correctly from within the internal team subnet

Internal and External DNS server serving as the digital phonebook for your network. Some assembly required!

Server Operating System: [Rocky 9](https://rockylinux.org)

Service Requirements:

- DNS should be available internally at `192.168.<T>.12`
- DNS should be available externally at `172.18.13.<T>`
- DNS Forward lookups for the following domain names point to the corresponding IP.
- DNS Reverse lookups for the following IP Addresses point to the corresponding domain name

Scoring Rubric:

- Green: IPs resolved correctly
- Yellow: DNS Server was queried, but one or more IPs or domain names did not resolve correctly
- Red: Could not connect to DNS server, or all IPs were missing

The following addresses _will be scored from inside the participant's network_, and checked for **_both forward and reverse lookups_**.

Required Domains:

|DNS Address|IP|Description|
|:-:|:-:|:-:|
|`www.team<T>.net`|`192.168.<T>.5`|Internal Alias for Web server|
|`db.team<T>.net`|`192.168.<T>.7`|Internal Alias for MySQL server|
|`ns1.team<T>.net`|`192.168.<T>.12`|Internal Alias for DNS Server|

_Note that `<T>` represents the team's number_


# DNS INT REV

[vm=dns] IPs resolved correctly from within the internal team subnet

Internal and External DNS server serving as the digital phonebook for your network. Some assembly required!

Server Operating System: [Rocky 9](https://rockylinux.org)

Service Requirements:

- DNS should be available internally at `192.168.<T>.12`
- DNS should be available externally at `172.18.13.<T>`
- DNS Forward lookups for the following domain names point to the corresponding IP.
- DNS Reverse lookups for the following IP Addresses point to the corresponding domain name

Scoring Rubric:

- Green: IPs resolved correctly
- Yellow: DNS Server was queried, but one or more IPs or domain names did not resolve correctly
- Red: Could not connect to DNS server, or all IPs were missing

The following addresses _will be scored from inside the participant's network_, and checked for **_both forward and reverse lookups_**.

Required Domains:

|DNS Address|IP|Description|
|:-:|:-:|:-:|
|`www.team<T>.net`|`192.168.<T>.5`|Internal Alias for Web server|
|`db.team<T>.net`|`192.168.<T>.7`|Internal Alias for MySQL server|
|`ns1.team<T>.net`|`192.168.<T>.12`|Internal Alias for DNS Server|

_Note that `<T>` represents the team's number_


# DNS EXT FWD

[vm=dns] Host names resolved correctly from outside your router. Proper port forwards will be required.

Internal and External DNS server serving as the digital phonebook for your network. Some assembly required!

Server Operating System: [Rocky 9](https://rockylinux.org)

Service Requirements:

- DNS should be available internally at `192.168.<T>.12`
- DNS should be available externally at `172.18.13.<T>`
- DNS Forward lookups for the following domain names point to the corresponding IP.
- DNS Reverse lookups for the following IP Addresses point to the corresponding domain name

Scoring Rubric:

- Green: Domain names resolved correctly
- Yellow: DNS Server was queried, but one or more IPs or domain names did not resolve correctly
- Red: Could not connect to DNS server, or all domain names were missing

The following addresses should be publicly available and _will be scored through the router_, and checked for **_both forward and reverse lookups_**.

Required Domains:

|DNS Address|IP|Description|
|:-:|:-:|:-:|
|`ns1.team<T>.cnyhackathon.org`|`172.18.13.<T>`|Public DNS Nameserver|
|`www.team<T>.cnyhackathon.org`|`172.18.13.<T>`|Public Web Nameserver|
|`shell.team<T>.cnyhackathon.org`|`172.18.14.<T>`|Public SSH server|
|`files.team<T>.cnyhackathon.org`|`172.18.14.<T>`|Public File Share|

_Note that `<T>` represents the team's number_

# DNS EXT REV

[vm=dns] IPs resolved correctly from outside your router. Proper port forwards will be required.

Internal and External DNS server serving as the digital phonebook for your network. Some assembly required!

Server Operating System: [Rocky 9](https://rockylinux.org)

Service Requirements:

- DNS should be available internally at `192.168.<T>.12`
- DNS should be available externally at `172.18.13.<T>`
- DNS Forward lookups for the following domain names point to the corresponding IP.
- DNS Reverse lookups for the following IP Addresses point to the corresponding domain name

Scoring Rubric:

- Green: Domain names resolved correctly
- Yellow: DNS Server was queried, but one or more IPs or domain names did not resolve correctly
- Red: Could not connect to DNS server, or all domain names were missing

The following addresses should be publicly available and _will be scored through the router_, and checked for **_both forward and reverse lookups_**.

Required Domains:

|DNS Address|IP|Description|
|:-:|:-:|:-:|
|`ns1.team<T>.cnyhackathon.org`|`172.18.13.<T>`|Public DNS Nameserver|
|`www.team<T>.cnyhackathon.org`|`172.18.13.<T>`|Public Web Nameserver|
|`shell.team<T>.cnyhackathon.org`|`172.18.14.<T>`|Public SSH server|
|`files.team<T>.cnyhackathon.org`|`172.18.14.<T>`|Public File Share|

_Note that `<T>` represents the team's number_
