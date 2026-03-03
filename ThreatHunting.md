# Threat Hunting
General threat hunting resources for identifying odd services, ports, and binaries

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

