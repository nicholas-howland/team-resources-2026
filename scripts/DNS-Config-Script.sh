#!/bin/bash
# https://github.com/Halting24/NCAE-TEAM-3/blob/main/DNS%20SCRIPTS
read -p "Team Number: " team
read -p "Host Name: " name
read -p "Ip: " ip
read -p "How many times have you run this: " serial

cp -rp /var/named /root/bind_backup.d
cp -rp /etc/named.conf /root/named.conf.bak

if [ ! -d /var/named/zones ]; then
        mkdir /var/named/zones
fi

cp /var/named/named.empty /var/named/zones/forward.ncaecybergames.org
cp /var/named/named.empty /var/named/zones/reverse.ncaecybergames.org
cp /var/named/named.empty /var/named/zones/forward.team.net
cp /var/named/named.empty /var/named/zones/reverse.team.net

cat << done > /etc/named.conf
options {
        directory "/var/named/zones";
}

zone "team23team.ncaecybergames.org" IN {
        type master;
        file "/var/named/zones/forward.ncaecybergames.org";
};

zone "18.172.in-addr.arpa" IN {
        type master;
        file "/var/named/zones/reverse.ncaecybergames.org";
};

zone "team23team.net" IN {
        type master;
        file "/var/named/zones/forward.team.net";
};

zone "23team.168.192.in-addr.arpa" IN {
        type master;
        file "/var/named/zones/reverse.team.net";
};
done

cat << done > /var/named/zones/forward.ncaecybergames.org
\3TTL    86400
@       IN      SOA     team23team.ncaecybergames.org root (
                              23serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      23name
23name   IN      A       23ip
ns1     IN      A       172.18.13.23team
www     IN      A       172.18.13.23team
files   IN      A       172.18.14.23team
shell   IN      A       172.18.14.23team
done

cat << done > /var/named/zones/reverse.ncaecybergames.org
\3TTL    86400
@       IN      SOA     team3team.ncaecybergames.org. root.team3team.ncaecybergames.org. (
                              3serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      3name.
23team.13        IN      PTR     ns1.team23team.ncaecybergames.org.
23team.13        IN      PTR     www.team23team.ncaecybergames.org.
23team.14        IN      PTR     files.team23team.ncaecybergames.org.
23team.14        IN      PTR     shell.team23team.ncaecybergames.org.
done

cat << done > /var/named/zones/forward.team.net
\23TTL    86400
@       IN      SOA     team23team.net root (
                              3serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      23name
23name   IN      A       3ip
ns1     IN      A       192.168.23team.12
www     IN      A       192.168.23team.5
db1     IN      A       192.168.23team.7
done

cat << done > /var/named/zones/reverse.team.net
\3TTL    86400
@       IN      SOA     team3team.net. root.team3team.net. (
                              3serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      3name.
12      IN      PTR     ns1.team3team.net.
7       IN      PTR     db1.team3team.net.
5       IN      PTR     www.team3team.net.
done

chown -R named:named /var/named
systemctl restart named
systemctl status named#!/bin/bash

read -p "Team Number: " team
read -p "Host Name: " name
read -p "Ip: " ip
read -p "How many times have you run this: " serial

cp -rp /var/named /root/bind_backup.d
cp -rp /etc/named.conf /root/named.conf.bak

if [ ! -d /var/named/zones ]; then
        mkdir /var/named/zones
fi

cp /var/named/named.empty /var/named/zones/forward.ncaecybergames.org
cp /var/named/named.empty /var/named/zones/reverse.ncaecybergames.org
cp /var/named/named.empty /var/named/zones/forward.team.net
cp /var/named/named.empty /var/named/zones/reverse.team.net

cat << done > /etc/named.conf
options {
        directory "/var/named/zones";
}

zone "team23team.ncaecybergames.org" IN {
        type master;
        file "/var/named/zones/forward.ncaecybergames.org";
};

zone "18.172.in-addr.arpa" IN {
        type master;
        file "/var/named/zones/reverse.ncaecybergames.org";
};

zone "team23team.net" IN {
        type master;
        file "/var/named/zones/forward.team.net";
};

zone "23team.168.192.in-addr.arpa" IN {
        type master;
        file "/var/named/zones/reverse.team.net";
};
done

cat << done > /var/named/zones/forward.ncaecybergames.org
\3TTL    86400
@       IN      SOA     team23team.ncaecybergames.org root (
                              23serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      23name
23name   IN      A       23ip
ns1     IN      A       172.18.13.23team
www     IN      A       172.18.13.23team
files   IN      A       172.18.14.23team
shell   IN      A       172.18.14.23team
done

cat << done > /var/named/zones/reverse.ncaecybergames.org
\3TTL    86400
@       IN      SOA     team3team.ncaecybergames.org. root.team3team.ncaecybergames.org. (
                              3serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      3name.
23team.13        IN      PTR     ns1.team23team.ncaecybergames.org.
23team.13        IN      PTR     www.team23team.ncaecybergames.org.
23team.14        IN      PTR     files.team23team.ncaecybergames.org.
23team.14        IN      PTR     shell.team23team.ncaecybergames.org.
done

cat << done > /var/named/zones/forward.team.net
\23TTL    86400
@       IN      SOA     team23team.net root (
                              3serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      23name
23name   IN      A       3ip
ns1     IN      A       192.168.23team.12
www     IN      A       192.168.23team.5
db1     IN      A       192.168.23team.7
done

cat << done > /var/named/zones/reverse.team.net
\3TTL    86400
@       IN      SOA     team3team.net. root.team3team.net. (
                              3serial         ; Serial
                         604800         ; Refresh
                          86400         ; Retry
                        2419200         ; Expire
                          86400 )       ; Negative Cache TTL
;
@       IN      NS      3name.
12      IN      PTR     ns1.team3team.net.
7       IN      PTR     db1.team3team.net.
5       IN      PTR     www.team3team.net.
done

chown -R named:named /var/named
systemctl restart named
systemctl status named
