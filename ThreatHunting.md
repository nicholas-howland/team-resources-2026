# Threat Hunting
General threat hunting resources for identifying odd services, ports, and binaries

## Generally 
If you are on the services team then your first priority is to know what users should be allowed on your system and remove non system users by updating their login shells to be something non interactive in case they need to be re-enabled if removed by mistake. Next your energy should be entirely dedicated to getting your service up and running and rooting out configuration specific backdoors, threat hunters will work on the system wide stuff such as ssh configs, systemd-services, and sketchy processes.

## General Playbook Questions
- How should we distribute passwords?

### Services Role Threat hunting
- Change the root password
- Disable root login in the `/etc/ssh/sshd_config` and reload the service `sudo systemctl restart ssh` or `sudo systemctl restart sshd`
- Pull together valid credentials and users from scoring guide
- Look for bogus SSH Keys in authorized_keys file for all users in their respective `.ssh/` directories
- Remove users who are not valid users
- Confirm useradd is not backdoored
- Add a user that we can get back into the machine with
  `useradd ewu-hunter`
- Add the user to the sudo allowed users group.
  `sudoedit /etc/sudoers`
- Copy and paste the public key string to the `ewu-hunter` user's `/home/ewu-hunter/.ssh` directory
- Focus only on what backdoors are specific to your services, like backdoored configs and out of date packages

## Threat Hunter Playbook
When a backdoor is discovered go around to each machine and patch/remove and continue hunting for more back doors.
- Stay focused
	- First area of focus should be the webserver
	- Second the FTP
	- Third the DNS
- Generate a key for use by the ewu-hunter user on a machine that we control to access the servers.
  `ssh-keygen -b 521 -t ecdsa -f /home/$USER/.ssh/ewu-hunter`
- Hand off the public key to all the services team members
- Look for and disable dumb management protocols like telnet
- Review users by comparing the 
- General Areas
  - .bashrc file for persistance
  - Review crontab
  - Review enabled services that are installed and disable unfamiliar ones
  - Review Installed Packages
  - Review the list of users to make sure that no users are being added programatically
  - Review outgoing connections listening ports and their associated binaries to quickly identify sketch binaries

## Network
### Using netstat to log connections and hunt for connections

Here is an okay script to start logging network connections, note that it can have false negatives from the grep statement because it excludes all matches not just full name matches
```bash
# use netstat to look at active connections and log them to a file 
mkdir /home/$(whoami)/logs/
sudo netstat -tunp -c 1 | grep -v "Active Internet connections" | grep -v "Proto Recv-Q Send-Q" >> /home/$(whoami)/logs/netstat.log &
# Grep through the netstat log to remove known good applications which are named service-name and executable-name as stand ins
cat netstat.log | awk '{print $5" "$6}' | grep -v "service-name" | grep -v "executeable-name"
```

Filtering through TCPdump output to find large amounts of traffic going to or probing managment ports


## Where to look for sus applications
Look in opt directory to find applications installed in `/opt` and `/home` directories
Look through output of `apt list --installed` for misnamed or suspicious applications
Check out the systemd services as well for unknown services. Compare services that are running to their baseline configurations for backdoors by either comparing them to known good systems or by looking up packages repositories on github or wherever they were published from.

