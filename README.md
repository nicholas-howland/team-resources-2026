# 2026 team resources

This repository contains links to resources as well as resources themselves to be used for the NCAE Cyber Games by Eastern Washington University Team 1 in the year of 2026

## Tools

| Repository / Link                                        | Description                                                                  |
| -------------------------------------------------------- | ---------------------------------------------------------------------------- |
| https://github.com/DominicBreuker/pspy                   | Used to hunt for malicious binaries                                          |
| https://github.com/Aegrah/PANIX                          | Privilege escallation scripts which can be used to identify areas of potential compromise |
| https://pentestmonkey.net/tools/audit/unix-privesc-check | Privilege escalation checker from pentest monkey                             |
| https://github.com/CyberDie22/linux-hardening                 | System hardening utility by CyberDie22 robustly written in Rust              |
| https://gitlab.com/c2-games/blueteam-resources/          | Blue team resources including automation scripts from other teams who competed in previous years |
## Scripts

### Panex.sh
Some automated detection of panix attacks. Some customization may be required during game day, some of the searches are keyword based and not heuristic based. Good script to scrap for parts as needed.

### ARP-Spoof-Detector.py
This script will attempt to detect if there is an arp spoofing attack occuring by using the existing ARP table to determine sus ARP advertisements.

## Recovery of the Root Password via GRUB
- Reboot the system and press 'e' at the GRUB menu to edit the boot parameters.
- On the line that starts with linux replace `ro quiet` with `rw init=/bin/bash`.
- This will allow for a passwordless login to the root user in order to reset passwords or make system changes.
- Once the root prompt is reached use `mount -o remount,rw /` to mount the root file system
- Change the password of the root or a sudo user with `passwd`
- Force reboot with `reboot -f`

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

## Linux Network Configuration

### Netplan Method
/etc/netplan/01-network-manager-all.yaml
```yaml
netowrk:
  version: 2
    renderer: NetworkManager
    ethernets:
		ens18:
			addrsses:
				- <local-ip-address>/24
			gateway4: <gateway-ip>
```
### /etc/network/interfaces Method
Listed here for information only, when possible use netplan. This is a legacy configuration method that may cause issues on systems that use netplan. After changing the configuration use `ifdown` then `ifup` to effect the change.
```
# dhcp network config
auto <interface-name>
iface <interface-name> inet dhcp

# static network config
auto <interface-name>
iface <interface-name> inet static
    address <ip-address>
    netmask <subnet-mask>
    network <base-network-address>
    broadcast <broadcast-address>
    gateway <gateway-ip>
```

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


- To enable port forwarding enable the Bridge Ports and NAT in GUI
- Port mapping is the option that is needed to map an external port to an intenal resource and is easier to do in the GUI



