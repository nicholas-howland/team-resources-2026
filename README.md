# 2026 team resources

This repository contains links to resources as well as resources to be used for the NCAE Cyber Games

## Tools

| Repository / Link                                        | Description                                                                  |
| -------------------------------------------------------- | ---------------------------------------------------------------------------- |
| https://github.com/DominicBreuker/pspy                   | Used to hunt for malicious binaries                                          |
| https://github.com/Aegrah/PANIX                          | Privilege escallation scripts which can be used to identify areas of potential compromise |
| https://pentestmonkey.net/tools/audit/unix-privesc-check | Privilege escalation checker from pentest monkey                             |
|                                                          |                                                                              |

## Scripts
General Purpose internal script descriptions go here


## Configuration Locations
SMB Config

`/etc/samba/smb.conf`

SSH Config

`/etc/ssh/sshd_config`

Host Keys/Server-Side Data

`/etc/ssh`

User-Specific Config

`~/.ssh/config`

User Known Hosts/Keys

`~/.ssh`

Mount Points

`/etc/fstab`

smb Password Database

`/var/lib/samba/private/passdb.tdb`

smb Configured Users

`/etc/samba/smbpasswd`

## MikroTik Configuration Information
Print Interface Details

`ip address print`

Add an IP address to an interface

`ip address add interface <interface> address <address>/<subnet>`

Add a default route ( need to confirm )

`ip route add gateway <interface>`

Add a NAT port forward ( need to confirm )

`/ip firewall nat add chain=dstnat dst-port=<external-port> action=dst-nat protocol=tcp to-addresses=<internal-ip> to-ports=<internal-port>`

Add a Firewall Rule

`/ip firewall filter add chain=forward protocol=tcp dst-port=<external-port> action=<accept|drop|reject>`





