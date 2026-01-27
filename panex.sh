#!/usr/bin/env bash
# panix_hunt.sh - Defensive hunt script for PANIX-style Linux persistence artifacts
# Run: sudo bash panix_hunt.sh | tee panix_hunt_$(date +%F).log

set -euo pipefail

RED=$'\033[31m'; YEL=$'\033[33m'; GRN=$'\033[32m'; BLU=$'\033[34m'; CLR=$'\033[0m'

say()  { echo "${BLU}[*]${CLR} $*"; }
good() { echo "${GRN}[+]${CLR} $*"; }
warn() { echo "${YEL}[!]${CLR} $*"; }
bad()  { echo "${RED}[X]${CLR} $*"; }

need_root() {
  if [[ ${EUID:-$(id -u)} -ne 0 ]]; then
    bad "Please run as root (sudo) for complete visibility."
    exit 1
  fi
}

cmd_exists() { command -v "$1" >/dev/null 2>&1; }

section() {
  echo
  echo "============================================================"
  echo "$1"
  echo "============================================================"
}

mtime_recent() {
  # print files modified in last N days
  local days="$1"; shift
  find "$@" -xdev -type f -mtime "-$days" -printf '%TY-%Tm-%Td %TT %p\n' 2>/dev/null | sort
}

grep_markers() {
  # lightweight marker search in likely locations (not full disk scan)
  local root="$1"
  local patterns=("PANIX" "Persistence Against" "Aegrah/PANIX" "rgrosec" "Ruben Groenewoud")
  for p in "${patterns[@]}"; do
    grep -R --line-number --binary-files=without-match --exclude-dir=.git "$p" "$root" 2>/dev/null | head -n 50 || true
  done
}

need_root

section "Host context"
say "Hostname: $(hostname)"
say "Kernel:   $(uname -a)"
say "Uptime:   $(uptime -p 2>/dev/null || true)"
say "Date:     $(date -Is)"
echo

section "Quick marker check (lightweight)"
warn "This only searches common config/script locations (not the whole filesystem)."
for d in /etc /usr/local /opt /var; do
  [[ -d "$d" ]] || continue
  say "Searching for PANIX-related markers under $d ..."
  out="$(grep_markers "$d")" || true
  if [[ -n "${out}" ]]; then
    bad "Found marker hits under $d (showing up to 50 lines):"
    echo "$out"
  else
    good "No marker hits under $d"
  fi
done

section "UID=0 / backdoor user checks"
uids0="$(awk -F: '($3==0){print $1 ":" $3 ":" $7 ":" $6}' /etc/passwd | sort)"
echo "$uids0"
count0="$(echo "$uids0" | wc -l | tr -d ' ')"
if [[ "$count0" -gt 1 ]]; then
  bad "More than one UID=0 account exists. Investigate immediately."
else
  good "Only one UID=0 account found (expected on most systems)."
fi

section "Authorized SSH keys (per-user) + recent changes"
while IFS=: read -r user _ uid gid home shell; do
  [[ -d "$home" ]] || continue
  ak="$home/.ssh/authorized_keys"
  if [[ -f "$ak" ]]; then
    say "User $user ($home): authorized_keys present"
    ls -l --time-style=long-iso "$ak"
    # Print fingerprints if ssh-keygen exists
    if cmd_exists ssh-keygen; then
      echo "  Fingerprints:"
      ssh-keygen -lf "$ak" 2>/dev/null | sed 's/^/    /' || true
    else
      warn "  ssh-keygen not found; can't print fingerprints."
    fi
    # Flag very recent modifications
    if find "$ak" -mtime -7 >/dev/null 2>&1; then
      warn "  authorized_keys modified within the last 7 days."
    fi
  fi
done < /etc/passwd

section "Cron & at jobs (scheduled task/job persistence)"
say "/etc/crontab + /etc/cron.* (showing contents + mtimes)"
for f in /etc/crontab /etc/cron.d /etc/cron.daily /etc/cron.hourly /etc/cron.weekly /etc/cron.monthly; do
  [[ -e "$f" ]] || continue
  echo
  say "Listing $f"
  ls -la --time-style=long-iso "$f" 2>/dev/null || true
  if [[ -f "$f" ]]; then
    sed -n '1,200p' "$f"
  else
    find "$f" -maxdepth 1 -type f -print -exec sed -n '1,120p' {} \; 2>/dev/null | head -n 400 || true
  fi
done

say "Per-user crontabs"
if cmd_exists crontab; then
  while IFS=: read -r user _ uid _ _ _ _; do
    [[ "$uid" =~ ^[0-9]+$ ]] || continue
    if crontab -u "$user" -l >/dev/null 2>&1; then
      warn "Crontab exists for user: $user"
      crontab -u "$user" -l | sed 's/^/  /'
    fi
  done < /etc/passwd
else
  warn "crontab command not found."
fi

say "at jobs"
if cmd_exists atq; then
  atq || true
else
  warn "atq not found."
fi

section "systemd persistence (services/timers/generators)"
if cmd_exists systemctl; then
  say "Enabled services (non-static)"
  systemctl list-unit-files --type=service --state=enabled --no-pager || true

  echo
  say "Enabled timers"
  systemctl list-unit-files --type=timer --state=enabled --no-pager || true

  echo
  say "Recently modified unit files (last 30 days) in /etc/systemd/system"
  if [[ -d /etc/systemd/system ]]; then
    recent_units="$(mtime_recent 30 /etc/systemd/system)" # ADJUST TIMESTAMP
    if [[ -n "$recent_units" ]]; then
      warn "Recent unit file modifications detected:"
      echo "$recent_units"
    else
      good "No recent unit file modifications in /etc/systemd/system (last 30 days)."
    fi
  fi

  echo
  say "systemd generators (common persistence vector)"
  for gdir in /etc/systemd/system-generators /run/systemd/system-generators /usr/lib/systemd/system-generators /lib/systemd/system-generators; do
    [[ -d "$gdir" ]] || continue
    ls -la --time-style=long-iso "$gdir"
    gen_recent="$(mtime_recent 30 "$gdir")"
    if [[ -n "$gen_recent" ]]; then
      warn "Recently modified generator-related files in $gdir:"
      echo "$gen_recent"
    fi
  done
else
  warn "systemctl not found; skipping systemd checks."
fi

section "SysV/rc.local persistence"
for f in /etc/rc.local /etc/init.d; do
  [[ -e "$f" ]] || continue
  say "Inspecting $f"
  ls -la --time-style=long-iso "$f" 2>/dev/null || true
  if [[ -f "$f" ]]; then
    sed -n '1,200p' "$f"
  fi
done

section "LD_PRELOAD / loader hijacks"
for f in /etc/ld.so.preload /etc/environment /etc/profile /etc/bash.bashrc; do
  [[ -f "$f" ]] || continue
  say "Checking $f"
  ls -l --time-style=long-iso "$f"
  if grep -nE 'LD_PRELOAD|LD_LIBRARY_PATH|/etc/ld\.so\.preload' "$f" >/dev/null 2>&1; then
    bad "Suspicious loader-related entries in $f:"
    grep -nE 'LD_PRELOAD|LD_LIBRARY_PATH|/etc/ld\.so\.preload' "$f" || true
  fi
done
if [[ -f /etc/ld.so.preload ]]; then
  if [[ -s /etc/ld.so.preload ]]; then
    bad "/etc/ld.so.preload is non-empty (high-signal persistence mechanism). Contents:"
    cat /etc/ld.so.preload
  else
    warn "/etc/ld.so.preload exists but is empty."
  fi
fi

section "NetworkManager dispatcher scripts"
if [[ -d /etc/NetworkManager/dispatcher.d ]]; then
  ls -la --time-style=long-iso /etc/NetworkManager/dispatcher.d
  recent_nm="$(mtime_recent 30 /etc/NetworkManager/dispatcher.d)"
  if [[ -n "$recent_nm" ]]; then
    warn "Recently modified dispatcher scripts (last 30 days):"
    echo "$recent_nm"
  else
    good "No recent dispatcher script modifications (last 30 days)."
  fi
fi

section "MOTD / profile.d tampering"
for d in /etc/profile.d; do
  [[ -d "$d" ]] || continue
  ls -la --time-style=long-iso "$d"
  recent_pd="$(mtime_recent 30 "$d")"
  if [[ -n "$recent_pd" ]]; then
    warn "Recently modified /etc/profile.d scripts (last 30 days):"
    echo "$recent_pd"
  fi
done
for f in /etc/motd /etc/update-motd.d/*; do
  [[ -e "$f" ]] || continue
  say "Inspecting $f"
  ls -la --time-style=long-iso "$f" 2>/dev/null || true
done

section "File capabilities (capabilities backdoor)"
if cmd_exists getcap; then
  warn "Enumerating file capabilities in common binary paths (can take a bit, but not whole-disk)."
  for p in /bin /sbin /usr/bin /usr/sbin /usr/local/bin /usr/local/sbin /opt; do
    [[ -d "$p" ]] || continue
    caps="$(getcap -r "$p" 2>/dev/null || true)"
    if [[ -n "$caps" ]]; then
      warn "Capabilities found under $p:"
      echo "$caps"
    fi
  done
else
  warn "getcap not found; skipping capability checks."
fi

section "Kernel modules / rootkit hints (e.g., LKM, Diamorphine)"
say "Loaded modules (lsmod)"
if cmd_exists lsmod; then
  lsmod | head -n 50
else
  warn "lsmod not found."
fi
# Common Diamorphine module names are often "diamorphine" (not guaranteed)
if cmd_exists lsmod && lsmod | grep -qi 'diamorphine'; then
  bad "A module matching 'diamorphine' is loaded. Investigate immediately."
fi
# Look for non-standard module directories
kver="$(uname -r)"
for extra in "/lib/modules/$kver/extra" "/lib/modules/$kver/updates"; do
  if [[ -d "$extra" ]]; then
    warn "Non-standard module directory exists: $extra"
    find "$extra" -type f -maxdepth 2 -print 2>/dev/null || true
  fi
done

section "GRUB / boot persistence (high signal if changed unexpectedly)"
for f in /etc/default/grub /boot/grub*/grub.cfg; do
  [[ -f "$f" ]] || continue
  say "Checking $f"
  ls -l --time-style=long-iso "$f"
done

section "Initramfs recency (initramfs persistence often requires rebuild)"
for f in /boot/initrd* /boot/initramfs*; do
  [[ -e "$f" ]] || continue
  say "Initramfs image: $f"
  ls -l --time-style=long-iso "$f"
done

section "Docker persistence (malicious container / restart policies)"
if cmd_exists docker; then
  say "Docker containers"
  docker ps -a --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Command}}' || true
  echo
  say "Docker containers with restart policy"
  docker inspect $(docker ps -aq) 2>/dev/null \
    | awk '/"Name":/||/"Image":/||/"RestartPolicy":/||/"Name": "always"||/"Name": "unless-stopped"/' \
    | head -n 200 || true
else
  good "docker not found (or not installed)."
fi

section "Recently installed packages (dpkg/rpm logs if present)"
if [[ -f /var/log/dpkg.log ]]; then
  warn "Recent dpkg installs (last ~200 lines)"
  tail -n 200 /var/log/dpkg.log | grep -E ' install | upgrade ' || true
fi
if [[ -f /var/log/yum.log ]]; then
  warn "Recent yum activity (last ~200 lines)"
  tail -n 200 /var/log/yum.log || true
fi
if [[ -f /var/log/dnf.log ]]; then
  warn "Recent dnf activity (last ~200 lines)"
  tail -n 200 /var/log/dnf.log || true
fi

section "Summary guidance"
cat <<'EOF'
Interpretation tips:
- HIGH signal: non-empty /etc/ld.so.preload, unexpected new UID=0 user, unknown systemd generator, new enabled service/timer,
  new NetworkManager dispatcher script, new cron/at jobs, unexpected authorized_keys changes.
- If you find something: capture file contents + hashes, check ownership/mtime, and correlate with auth logs (sshd, sudo) and process history.

This script is a triage/hunt aid; it does not prove compromise by itself.
EOF

good "Done."
