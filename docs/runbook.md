# Alert runbook

Start every investigation with two questions: *are users affected?* and *what changed?*

## NodeDown

1. Can you reach the host with `ping` or SSH?
2. If yes: `systemctl status prometheus-node-exporter`, then `sudo ufw status`.
3. If no: open the VM console and check power, disk and network.
4. Is the node behind HAProxy? Confirm that the other node is UP before you restart anything.

## NodeCpuHigh

```bash
uptime
pidstat -u 1 5
systemd-cgtop -n 1
```

| Seen | Meaning |
|---|---|
| High `%usr` in one process | Application work. Check for a release or a traffic peak |
| High `%system` | Many system calls or much network traffic |
| High `%iowait`, low CPU use | The disk is the bottleneck. Go to the disk checks |
| High `%steal` | The hypervisor is short of CPU. Fix it on the host |

## NodeMemoryHigh

```bash
free -h
ps -eo pid,user,rss,comm --sort=-rss | head
vmstat 1 5
journalctl -k --grep "out of memory"
```

Steady swap traffic (`si` and `so`) matters more than swap in use. Restart a leaking service only after you save its memory figures, or the evidence is gone.

## NodeDiskWillFill

```bash
df -h && df -i
sudo du -xh --max-depth=2 / | sort -h | tail -20
sudo lsof +L1
journalctl --disk-usage
iostat -xz 1 5
```

`df` shows a full disk but `du` does not? A process holds a deleted file open. `lsof +L1` names it, and restarting that process frees the space.
